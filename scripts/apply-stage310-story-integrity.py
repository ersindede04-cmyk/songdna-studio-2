#!/usr/bin/env python3
"""Launcher for the compressed, versioned Stage310 overlay."""
from pathlib import Path
import base64, gzip
p = Path(__file__).with_name('apply-stage310-story-integrity.py.gz.b64')
code = gzip.decompress(base64.b64decode(p.read_text(encoding='ascii'))).decode('utf-8')
exec(compile(code, str(p), 'exec'))
