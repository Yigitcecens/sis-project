#!/usr/bin/env python3
"""Build a clean, reproducible submission ZIP without local settings or caches."""
import argparse
import datetime
import hashlib
import os
from pathlib import Path
import stat
import time
import zipfile


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.source.resolve()
    output = args.output.resolve()
    if root == output or root in output.parents:
        parser.error("The output ZIP must be outside the project source folder.")
    excluded = {".git", "build", "out", "outputs", "work", "__pycache__", ".sis-lock"}
    paths = []
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if any(part in excluded for part in rel.parts):
            continue
        if path.name == ".DS_Store" or path.suffix in {".log", ".pyc", ".zip"}:
            continue
        if path.name.startswith(".env") and path.name != ".env.example":
            continue
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink in submission: {rel}")
        if path.is_file():
            paths.append((rel.as_posix(), path))
    required = {"README.md", "INSTALL.md", "MANUAL.md", "Dockerfile", ".env.example",
                ".github/workflows/ci.yml", "docs/presentation.pdf", "docs/SLIDE_NOTES.md",
                "docs/DEMO.md", "docs/QA.md", "sis"}
    names = {name for name, _ in paths}
    if not required <= names:
        raise ValueError(f"Missing required files: {sorted(required - names)}")
    if any("compose" in Path(name).name.lower() for name in names):
        raise ValueError("Docker Compose files are not permitted.")
    epoch = int(os.environ.get("SOURCE_DATE_EPOCH", str(int(time.time()))))
    stamp = datetime.datetime.fromtimestamp(epoch, datetime.timezone.utc).timetuple()[:6]
    if not 1980 <= stamp[0] <= 2107:
        raise ValueError("ZIP timestamp is outside the supported date range.")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, path in sorted(paths):
            info = zipfile.ZipInfo("sis-project/" + name, stamp)
            info.create_system = 3
            executable = name == "sis" or (name.startswith("scripts/") and
                                           path.suffix in {".sh", ".py"})
            info.external_attr = (stat.S_IFREG | (0o755 if executable else 0o644)) << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())
    with zipfile.ZipFile(output) as archive:
        if archive.testzip() is not None or len(archive.infolist()) != len(paths):
            raise ValueError("ZIP integrity check failed.")
        for name, path in paths:
            if archive.read("sis-project/" + name) != path.read_bytes():
                raise ValueError(f"ZIP content mismatch: {name}")
    print(f"Submission files: {len(paths)}")
    print(f"ZIP: {output.name}")
    print(f"SHA256: {hashlib.sha256(output.read_bytes()).hexdigest()}")


if __name__ == "__main__":
    main()
