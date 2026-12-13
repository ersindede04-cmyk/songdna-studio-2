#!/usr/bin/env python3
"""Build the browser-safe Stage293 lexicon runtime from its JSON source collections."""
from __future__ import annotations

import json
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
library_dir = root / "tools/lyric-language-libraries"
selector_path = library_dir / "selector.js"
schema_path = library_dir / "schema.json"
collections = {
    "folk": library_dir / "anadolu-halk-ozanlik.json",
    "tsm": library_dir / "turk-sanat-muzigi-gufte.json",
    "arabesk": library_dir / "turk-arabesk-duygu.json",
}
output = root / "stage293-lyric-language-libraries.js"

schema = json.loads(schema_path.read_text(encoding="utf-8"))
required = set(schema.get("required", []))
allowed_provenance = {"source-attested", "general-language", "curated-guidance"}
data = {}
for key, path in collections.items():
    library = json.loads(path.read_text(encoding="utf-8"))
    seen = set()
    for record in library.get("records", []):
        missing = required - set(record)
        if missing:
            raise SystemExit(f"{path.name}: {record.get('id')} missing fields: {sorted(missing)}")
        if record["id"] in seen:
            raise SystemExit(f"{path.name}: duplicate record id: {record['id']}")
        seen.add(record["id"])
        if record["provenance"] not in allowed_provenance:
            raise SystemExit(f"{path.name}: invalid provenance: {record['provenance']}")
    if not library.get("records"):
        raise SystemExit(f"{path.name}: no lexical records found")
    data[key] = library

source = selector_path.read_text(encoding="utf-8")
source = source.replace('"use strict";', '(function (root) {\n"use strict";', 1)
source, count = re.subn(
    r"const LIBRARIES = \{[\s\S]*?\n\};",
    "const LIBRARIES = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";",
    source,
    count=1,
)
if count != 1:
    raise SystemExit("Could not replace the Node library loader in selector.js")
source, count = re.subn(
    r"module\.exports = \{ LIBRARIES, detectGenre, detectThemes, retrieveLexicalPacket \};",
    "root.MelodyDNALexicalLibraries = { LIBRARIES, detectGenre, detectThemes, retrieveLexicalPacket };\n})(globalThis);",
    source,
    count=1,
)
if count != 1 or "require(" in source or "module.exports" in source:
    raise SystemExit("Browser runtime still contains a CommonJS dependency")
output.write_text(source, encoding="utf-8")
print(f"PASS: generated {output.name} from {sum(len(x['records']) for x in data.values())} curated records.")
