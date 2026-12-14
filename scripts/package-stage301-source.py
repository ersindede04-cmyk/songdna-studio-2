#!/usr/bin/env python3
"""Create a deterministic, complete Stage301 source archive.

Only directory components named as generated/cache directories are excluded.
In particular, files such as android-wrapper/app/build.gradle.kts are source
files and must remain in the archive.
"""
from __future__ import annotations

import hashlib
import pathlib
import stat
import sys
import zipfile

EXCLUDED_DIRS = {
    ".git",
    ".gradle",
    ".idea",
    "__pycache__",
    ".pytest_cache",
    "node_modules",
    "build",
}
REQUIRED_FILES = (
    "BUILD_MANIFEST.json",
    "BUILD_PACKAGE_MANIFEST_STAGE301.json",
    "android-wrapper/settings.gradle.kts",
    "android-wrapper/build.gradle.kts",
    "android-wrapper/app/build.gradle.kts",
    "android-wrapper/app/src/main/AndroidManifest.xml",
)


def package_source(project_root: pathlib.Path, output_zip: pathlib.Path) -> str:
    root = project_root.resolve()
    output = output_zip.resolve()
    if not root.is_dir():
        raise SystemExit(f"Project root does not exist: {root}")
    if output == root or root in output.parents:
        raise SystemExit("Output ZIP must be outside the source project directory.")

    missing = [name for name in REQUIRED_FILES if not (root / name).is_file()]
    if missing:
        raise SystemExit("Missing required Stage301 source files: " + ", ".join(missing))

    output.parent.mkdir(parents=True, exist_ok=True)
    if output.exists():
        output.unlink()

    files = []
    for path in root.rglob("*"):
        relative = path.relative_to(root)
        if any(part in EXCLUDED_DIRS for part in relative.parts):
            continue
        if path.is_symlink() or not path.is_file():
            continue
        files.append((relative, path))

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for relative, path in sorted(files, key=lambda pair: pair[0].as_posix()):
            name = relative.as_posix()
            info = zipfile.ZipInfo(name, date_time=(2020, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            mode = stat.S_IMODE(path.stat().st_mode)
            info.external_attr = (stat.S_IFREG | mode) << 16
            archive.writestr(info, path.read_bytes(), compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)

    with zipfile.ZipFile(output, "r") as archive:
        bad = archive.testzip()
        if bad:
            raise SystemExit("Source ZIP CRC failure: " + bad)
        names = set(archive.namelist())
        missing = sorted(set(REQUIRED_FILES) - names)
        if missing:
            raise SystemExit("Packaged source ZIP is incomplete: " + ", ".join(missing))
        for name in names:
            item = pathlib.PurePosixPath(name)
            if item.is_absolute() or ".." in item.parts:
                raise SystemExit("Unsafe path in generated source ZIP: " + name)

    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(f"PASS: complete Stage301 source ZIP ({len(files)} files)")
    print(f"SHA-256: {digest}")
    return digest


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("Usage: package-stage301-source.py PROJECT_ROOT OUTPUT_ZIP")
    package_source(pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]))
