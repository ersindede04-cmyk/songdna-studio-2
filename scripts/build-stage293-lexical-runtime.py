#!/usr/bin/env python3
"""Build the browser-safe Stage293 runtime from all Turkish genre lexicons."""
from __future__ import annotations
import json
import pathlib
import re
import sys

root = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
directory = root / "tools/lyric-language-libraries"
selector_path = directory / "selector.js"
output = root / "stage293-lyric-language-libraries.js"
files = [
    "anadolu-halk-ozanlik.json",
    "turk-sanat-muzigi-gufte.json",
    "turk-arabesk-duygu.json",
    "turk-yasayan-gunluk-dil.json",
    "turk-halk-muzigi-soz-varligi.json",
    "turk-halk-karacaoglan-profili.json",
    "turk-halk-alevi-bektasi-deyis.json",
    "turk-halk-mahzuni-toplumsal-dil.json",
    "turk-halk-modern-turku-dili.json",
    "turk-halk-yoresel-agiz-sozvarligi.json",
    "turk-halk-hatayi-soz-varligi.json",
    "turk-halk-pir-sultan-abdal-sozvarligi.json",
    "turk-halk-asik-veysel-soz-varligi.json",
    "turk-halk-abdullah-papur-soz-varligi.json",
    "turk-halk-ozan-arif-soz-varligi.json",
    "turk-arabesk-duygu-ek-kutuphanesi.json",
    "turk-sanat-muzigi-gufte-ek-kutuphanesi.json",
    "turk-modern-pop-sozluk.json",
    "turk-modern-hiphop-rap-sozluk.json",
    "turk-modern-trap-sozluk.json",
    "turk-duygusal-trap-melodic-rap-sozluk.json",
    "turk-modern-rock-sozluk.json",
    "turk-dance-pop-sozluk.json",
    "turk-house-sozluk.json",
    "turk-afro-house-sozluk.json",
    "turk-elektronik-muzik-sozluk.json",
]

data = {}
total = 0
for filename in files:
    path = directory / filename
    library = json.loads(path.read_text(encoding="utf-8"))
    records = library.get("records", [])
    if not records:
        raise SystemExit(f"{filename}: no records")
    seen = set()
    for record in records:
        for field in ("id", "expression", "meaning", "usageGuidance"):
            if not record.get(field):
                raise SystemExit(f"{filename}: {record.get('id')} missing {field}")
        if record["id"] in seen:
            raise SystemExit(f"{filename}: duplicate id {record['id']}")
        seen.add(record["id"])
        if not (record.get("themes") or record.get("emotion")):
            raise SystemExit(f"{filename}: {record['id']} missing theme/emotion labels")
    data[filename] = library
    total += len(records)

source = selector_path.read_text(encoding="utf-8")
pattern = re.compile(r"const RAW_LIBRARIES = \{[\s\S]*?\};")
source, count = pattern.subn(
    lambda _: "const RAW_LIBRARIES = " + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";",
    source,
    count=1,
)
if count != 1:
    raise SystemExit("Could not replace the Node library loader in selector.js")
source = source.replace('"use strict";', '(function (root) {\n"use strict";', 1)
source = source.replace(
    'if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };',
    'root.MelodyDNALexicalLibraries = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };\n})(globalThis);',
)
if "require(" in source or "module.exports" in source or "__RAW_LIBRARIES__" in source:
    raise SystemExit("Generated browser runtime still contains a Node-only dependency")
output.write_text(source, encoding="utf-8")
print(f"PASS: generated runtime with {total} records across {len(files)} collections.")
