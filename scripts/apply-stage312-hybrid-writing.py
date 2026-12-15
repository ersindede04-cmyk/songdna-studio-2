#!/usr/bin/env python3
"""Apply the verified Stage312 hybrid-writing patch to a clean Stage311 source tree."""
from pathlib import Path
import base64
import gzip
import subprocess
import sys

root = Path(sys.argv[1]).resolve()
here = Path(__file__).resolve().parent
parts = [here / f"stage312-overlay.part{i}.b64" for i in range(1, 5)]
encoded = "".join(p.read_text(encoding="ascii").strip() for p in parts)
patch = gzip.decompress(base64.b64decode(encoded))
result = subprocess.run(
    ["patch", "-p1", "--forward", "--batch"],
    cwd=root,
    input=patch,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
)
if result.returncode:
    print(result.stdout.decode("utf-8", "replace"))
    raise SystemExit(result.returncode)
print(result.stdout.decode("utf-8", "replace"))
print("Stage312 hybrid-writing overlay applied.")
