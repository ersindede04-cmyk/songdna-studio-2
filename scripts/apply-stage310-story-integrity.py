#!/usr/bin/env python3
"""Launcher for the compressed, versioned Stage310 overlay."""
from pathlib import Path
import base64, gzip
here = Path(__file__).resolve().parent
encoded = ''.join((here / ('apply-stage310-overlay.part%d.b64' % i)).read_text(encoding='ascii').strip() for i in (1, 2))
code = gzip.decompress(base64.b64decode(encoded)).decode('utf-8')
exec(compile(code, str(here / 'apply-stage310-story-integrity.py.gz'), 'exec'))
