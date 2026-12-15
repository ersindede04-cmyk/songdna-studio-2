#!/usr/bin/env python3
"""Launcher for the compressed, versioned Stage309 source overlay."""
from pathlib import Path
import gzip
p = Path(__file__).with_suffix(Path(__file__).suffix + '.gz')
code = gzip.decompress(p.read_bytes()).decode('utf-8')
exec(compile(code, str(p), 'exec'))
