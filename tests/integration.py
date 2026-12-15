#!/usr/bin/env python3
"""Real CLI -> PostgreSQL tests. Uses reserved random IDs; cleans only its own rows.
Usage: python3 tests/integration.py ./build/sis (or ./sis for Docker)
"""
import os
import secrets
import subprocess
import sys
import unittest
from pathlib import Path

BINARY = str(Path(sys.argv.pop(1) if len(sys.argv) > 1 else "build/sis").resolve())
RUN = secrets.token_hex(5)
BASE = 1_800_000_000 + secrets.randbelow(100_000_000)


def cli(*args, code=0):
    result = subprocess.run([BINARY, *map(str, args)], text=True, capture_output=True, timeout=20)
    if result.returncode != code:
        raise AssertionError(f"{args}: expected exit {code}, got {result.returncode}\n{result.stdout}\n{result.stderr}")
    return result


def record(student_id, email=None, name="Ali", surname="Yilmaz"):
    return ["--id", str(student_id), "--name", name, "--surname", surname,
            "--dept", "CSE", "--email", email or f"{RUN}-{student_id}@example.test"]


class Integration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cli("migrate")

    @classmethod
    def tearDownClass(cls):
        for student_id in range(BASE, BASE + 30):
            result = subprocess.run([BINARY, "delete", "--id", str(student_id)], capture_output=True, timeout=20)
            if result.returncode not in (0, 3):
                raise AssertionError(f"Cleanup failed for test ID {student_id}")

    def rows(self):
        return {int(row.split("\t")[0]): row.split("\t")
                for row in cli("list").stdout.splitlines()[1:]}

    def test_01_migration_is_idempotent(self):
        cli("migrate")
        cli("migrate")

    def test_02_create_and_list(self):
        cli("add", *record(BASE))
        self.assertEqual(self.rows()[BASE][1:4], ["Ali", "Yilmaz", "CSE"])

    def test_03_update_preserves_other_fields(self):
        student_id = BASE + 1
        cli("add", *record(student_id))
        cli("update", "--id", student_id, "--email", f"updated-{RUN}@example.test")
        self.assertEqual(self.rows()[student_id][1:4], ["Ali", "Yilmaz", "CSE"])
        self.assertEqual(self.rows()[student_id][4], f"updated-{RUN}@example.test")

    def test_04_delete(self):
        student_id = BASE + 2
        cli("add", *record(student_id))
        cli("delete", "--id", student_id)
        self.assertNotIn(student_id, self.rows())

    def test_05_duplicate_id_rejected(self):
        student_id = BASE + 3
        cli("add", *record(student_id))
        cli("add", *record(student_id, name="Changed"), code=4)
        self.assertEqual(self.rows()[student_id][1], "Ali")

    def test_06_duplicate_email_case_insensitive(self):
        email = f"unique-{RUN}@example.test"
        cli("add", *record(BASE + 4, email=email))
        cli("add", *record(BASE + 5, email=email.upper()), code=4)
        self.assertNotIn(BASE + 5, self.rows())

    def test_07_failed_update_rolls_back(self):
        email = f"collision-{RUN}@example.test"
        cli("add", *record(BASE + 6, email=email))
        cli("add", *record(BASE + 7))
        before = self.rows()[BASE + 7]
        cli("update", "--id", BASE + 7, "--name", "Changed", "--email", email, code=4)
        self.assertEqual(self.rows()[BASE + 7], before)

    def test_08_transaction_rolls_back_both_inserts(self):
        cli("rollback-demo", *record(BASE + 8))
        self.assertNotIn(BASE + 8, self.rows())

    def test_09_missing_update(self):
        cli("update", "--id", BASE + 9, "--name", "Absent", code=3)

    def test_10_missing_delete(self):
        cli("delete", "--id", BASE + 10, code=3)

    def test_11_invalid_input_does_not_write(self):
        cli("add", *record(BASE + 11, email="bad"), code=2)
        self.assertNotIn(BASE + 11, self.rows())

    def test_12_sql_payload_stored_literally(self):
        surname = "O'Connor'); DROP TABLE students; --"
        cli("add", *record(BASE + 12, surname=surname))
        self.assertEqual(self.rows()[BASE + 12][2], surname)

    def test_13_unicode_roundtrip(self):
        cli("add", *record(BASE + 13, name="Ayşe", surname="Çeçen"))
        self.assertEqual(self.rows()[BASE + 13][1:3], ["Ayşe", "Çeçen"])

    def test_14_logs_do_not_contain_personal_values(self):
        student_id = BASE + 14
        result = cli("add", *record(student_id, name="PRIVATE-NAME"))
        self.assertIn("event=add_success", result.stderr)
        self.assertNotIn("PRIVATE-NAME", result.stderr)
        self.assertNotIn("example.test", result.stderr)

    def test_15_database_unavailable_is_meaningful(self):
        if os.environ.get("SIS_DOCKER_TEST") == "1":
            self.skipTest("Docker exec uses container environment; tested by native CI job")
        env = dict(os.environ, PGHOST="127.0.0.1", PGPORT="1", PGCONNECT_TIMEOUT="1")
        result = subprocess.run([BINARY, "list"], env=env, text=True, capture_output=True, timeout=10)
        self.assertEqual(result.returncode, 5)
        self.assertIn("Cannot connect", result.stderr)

    def test_16_rollback_demo_existing_id_is_error(self):
        cli("add", *record(BASE + 15))
        before = self.rows()[BASE + 15]
        cli("rollback-demo", *record(BASE + 15), code=4)
        self.assertEqual(self.rows()[BASE + 15], before)

    def test_17_database_check(self):
        self.assertIn("Database connection: OK", cli("--db-check").stdout)

    def test_18_concurrent_partial_updates_preserve_fields(self):
        student_id = BASE + 16
        cli("add", *record(student_id))
        processes = [subprocess.Popen([BINARY, "update", "--id", str(student_id), flag, value],
                                     text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
                     for flag, value in [("--name", "Concurrent"), ("--dept", "MATH")]]
        for process in processes:
            stdout, stderr = process.communicate(timeout=20)
            self.assertEqual(process.returncode, 0, stdout + stderr)
        self.assertEqual(self.rows()[student_id][1], "Concurrent")
        self.assertEqual(self.rows()[student_id][3], "MATH")


if __name__ == "__main__":
    unittest.main(verbosity=2)
