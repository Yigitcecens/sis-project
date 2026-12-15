#include "sis/database.hpp"
namespace sis {
namespace {
Student read(const pqxx::row& r) {
    return {r["id"].as<int>(), r["name"].as<std::string>(), r["surname"].as<std::string>(),
            r["department"].as<std::string>(), r["email"].as<std::string>()};
}
void insert(pqxx::work& tx, const Student& s) {
    tx.exec_params("INSERT INTO students(id,name,surname,department,email) VALUES($1,$2,$3,$4,$5)",
                   s.id, s.name, s.surname, s.department, s.email);
}
}
// libpq reads PGHOST, PGPORT, PGDATABASE, PGUSER, PGPASSWORD, PGCONNECT_TIMEOUT.
Database::Database() : connection_("") {}
void Database::check() {
    pqxx::read_transaction tx(connection_);
    const auto result = tx.exec("SELECT 1");
    if (result.size() != 1 || result[0][0].as<int>() != 1)
        throw std::runtime_error("Unexpected database response.");
    tx.commit();
}
void Database::migrate() {
    pqxx::work tx(connection_);
    tx.exec("SELECT pg_advisory_xact_lock(198753001)");
    tx.exec(R"(CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY CHECK (id > 0),
        name TEXT NOT NULL CHECK (octet_length(name) BETWEEN 1 AND 100 AND btrim(name) <> ''),
        surname TEXT NOT NULL CHECK (octet_length(surname) BETWEEN 1 AND 100 AND btrim(surname) <> ''),
        department TEXT NOT NULL CHECK (octet_length(department) BETWEEN 1 AND 100 AND btrim(department) <> ''),
        email TEXT NOT NULL CHECK (octet_length(email) BETWEEN 3 AND 254),
        created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
        updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
    ))");
    tx.exec("CREATE UNIQUE INDEX IF NOT EXISTS students_email_unique ON students(lower(email))");
    tx.commit();
}
void Database::add(const Student& s) {
    validate_student(s);
    pqxx::work tx(connection_);
    insert(tx, s);
    tx.commit();
}
std::vector<Student> Database::list() {
    pqxx::read_transaction tx(connection_);
    auto rows = tx.exec("SELECT id,name,surname,department,email FROM students ORDER BY id");
    std::vector<Student> result;
    for (const auto& row : rows) result.push_back(read(row));
    tx.commit();
    return result;
}
void Database::update(int id, const Patch& p) {
    validate_patch(p);
    pqxx::work tx(connection_);
    auto rows = tx.exec_params("SELECT id,name,surname,department,email FROM students WHERE id=$1 FOR UPDATE", id);
    if (rows.empty()) throw NotFound("Student not found.");
    auto s = read(rows[0]);
    if (p.name) s.name = *p.name;
    if (p.surname) s.surname = *p.surname;
    if (p.department) s.department = *p.department;
    if (p.email) s.email = *p.email;
    validate_student(s);
    tx.exec_params("UPDATE students SET name=$2,surname=$3,department=$4,email=$5,updated_at=now() WHERE id=$1",
                   id, s.name, s.surname, s.department, s.email);
    tx.commit();
}
void Database::remove(int id) {
    pqxx::work tx(connection_);
    auto result = tx.exec_params("DELETE FROM students WHERE id=$1", id);
    if (result.affected_rows() == 0) throw NotFound("Student not found.");
    tx.commit();
}
void Database::rollback_demo(const Student& s) {
    validate_student(s);
    bool inserted = false;
    try {
        pqxx::work tx(connection_);
        insert(tx, s);
        inserted = true;
        insert(tx, s); // Intentional duplicate key: neither INSERT may survive.
        tx.commit();
    } catch (const pqxx::unique_violation&) {
        // The transaction has left scope and its destructor has rolled it back.
        if (!inserted) throw;
        return;
    }
    throw std::runtime_error("Expected duplicate-key rollback did not occur.");
}
}
