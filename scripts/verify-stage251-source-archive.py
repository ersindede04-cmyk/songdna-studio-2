#!/usr/bin/env python3
"""Read-only integrity and safety audit for MelodiDNA Stage251 source ZIPs.

Never extracts files. Checks SHA-256, ZIP paths, duplicates, symlinks,
encrypted entries, size limits, compression ratios, and member CRCs.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pathlib
import re
import stat
import sys
import zipfile

MAX_FILES = 50_000
MAX_UNCOMPRESSED_BYTES = 1_500_000_000
MAX_MEMBER_BYTES = 300_000_000
MAX_COMPRESSION_RATIO = 250


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def unsafe_member_reason(info: zipfile.ZipInfo) -> str | None:
    name = info.filename
    if not name or "\x00" in name:
        return "empty or NUL-containing member name"
    if "\\" in name:
        return "backslash path separator is not accepted"
    if name.startswith("/") or name.startswith("//"):
        return "absolute member path"
    if re.match(r"^[A-Za-z]:", name):
        return "Windows drive-qualified member path"
    parts = pathlib.PurePosixPath(name).parts
    if any(part == ".." for part in parts):
        return "parent traversal"
    mode = (info.external_attr >> 16) & 0xFFFF
    if stat.S_ISLNK(mode):
        return "symbolic link member"
    if info.flag_bits & 0x1:
        return "encrypted member is not accepted"
    if info.file_size > MAX_MEMBER_BYTES:
        return "member exceeds uncompressed size limit"
    if info.file_size and info.compress_size == 0:
        return "non-empty member has zero compressed size"
    if info.compress_size and info.file_size / info.compress_size > MAX_COMPRESSION_RATIO:
        return "member compression ratio exceeds safety limit"
    return None


def audit(path: pathlib.Path, expected_sha256: str | None = None) -> dict:
    if not path.is_file():
        raise ValueError(f"archive not found: {path}")
    actual_sha = sha256_file(path)
    if expected_sha256 and actual_sha.lower() != expected_sha256.lower():
        raise ValueError(f"SHA-256 mismatch: expected {expected_sha256}, got {actual_sha}")
    with zipfile.ZipFile(path, "r") as archive:
        infos = archive.infolist()
        if not infos:
            raise ValueError("archive contains no members")
        if len(infos) > MAX_FILES:
            raise ValueError(f"archive has too many members: {len(infos)}")
        seen: set[str] = set()
        total_size = 0
        for info in infos:
            reason = unsafe_member_reason(info)
            if reason:
                raise ValueError(f"unsafe member {info.filename!r}: {reason}")
            normalized = pathlib.PurePosixPath(info.filename).as_posix().rstrip("/")
            if normalized in seen:
                raise ValueError(f"duplicate member path: {normalized}")
            seen.add(normalized)
            total_size += info.file_size
            if total_size > MAX_UNCOMPRESSED_BYTES:
                raise ValueError("archive exceeds total uncompressed size limit")
        bad_member = archive.testzip()
        if bad_member is not None:
            raise ValueError(f"CRC failure in member: {bad_member}")
    return {
        "status": "PASS",
        "archive": path.name,
        "size_bytes": path.stat().st_size,
        "sha256": actual_sha,
        "member_count": len(infos),
        "uncompressed_bytes": total_size,
        "crc": "PASS",
        "extraction_performed": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=pathlib.Path)
    parser.add_argument("--expected-sha256")
    args = parser.parse_args()
    try:
        result = audit(args.archive, args.expected_sha256)
    except (OSError, ValueError, zipfile.BadZipFile, RuntimeError) as exc:
        print(json.dumps({"status": "FAIL", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
