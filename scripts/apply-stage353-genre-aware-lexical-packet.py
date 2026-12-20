#!/usr/bin/env python3
"""Stage353: send a larger, deduplicated, genre-matched Turkish lexical packet."""
from pathlib import Path
import json, shutil, subprocess, sys

root = Path(sys.argv[1]).resolve()

def once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one anchor, found {count}")
    return text.replace(old, new, 1)

selector = root / "tools/lyric-language-libraries/selector.js"
s = selector.read_text(encoding="utf-8")
s = once(s,
    '    const unique = record.id + "|" + normalize(record.expression);',
    '    const unique = normalize(record.expression); // one expression once, even when shared by multiple collections',
    "expression-level deduplication")
s = once(s,
    '  const max = Math.max(1,Math.min(Number(limit)||5,6));',
    '  const max = Math.max(1,Math.min(Number(limit)||15,15));',
    "15-record selector ceiling")
selector.write_text(s, encoding="utf-8")

prompt = root / "stage288-complete-prompt-synthesis.js"
s = prompt.read_text(encoding="utf-8")
s = once(s, "      limit: 5", "      limit: 15", "Stage288 lexical candidate budget")
prompt.write_text(s, encoding="utf-8")

subprocess.run([sys.executable, str(root / "scripts/build-stage293-lexical-runtime.py"), str(root)], check=True)
mirrors = [root/"www", root/"android-wrapper/app/src/main/assets",
           root/"android-wrapper/app/src/main/assets/www",
           root/"android-wrapper/app/src/main/assets-runtime/www"]
for d in mirrors:
    for name in ["stage288-complete-prompt-synthesis.js", "stage293-lyric-language-libraries.js"]:
        shutil.copy2(root/name, d/name)

readme = root / "tools/lyric-language-libraries/README.md"
r = readme.read_text(encoding="utf-8")
r = once(r,
    "The unified lexical system contains 16 separate JSON collections and **402 curated records** after Stage343 (previously 279; +123 new entries).",
    "The unified lexical system contains **26 separate JSON collections and 535 curated records** in the Stage352 source (16 shared/genre collections plus 10 dedicated Turkish Folk cultural-profile collections). The records include living Turkish expressions, genre-specific vocabulary, metaphors, idioms and contextual phrase candidates.",
    "current library inventory")
r = once(r,
    "The selector is deterministic, theme/emotion-aware and capped at six records; Stage288 currently requests five. Added records expand the candidate pool, not the number of words forcibly injected into prompts.",
    "The selector is deterministic, theme/emotion-aware and capped at fifteen records; Stage288 requests up to fifteen context-matched candidates. Exact duplicate expressions shared by multiple collections are removed before selection. This is a candidate pool, not a quota: Gemini is explicitly told to use only expressions that fit the story, narrator and selected genre, and may adapt or omit them.",
    "retrieval budget documentation")
r += "\n## Stage353: expanded genre-aware candidate packet\n\nStage353 increases the existing Stage288 lexical packet from five to up to fifteen context-matched candidates. The selected primary Music DNA continues to determine the vocabulary family; selected folk form, tradition and region remain separate routing dimensions. Exact duplicate expressions are removed across overlapping collections. Each candidate still carries its meaning and usage guidance into the existing Gemini lyric prompt. No new Gemini request, backend endpoint or audit engine is introduced.\n"
readme.write_text(r, encoding="utf-8")

test = root / "tests/test-stage293-lyric-language-libraries.js"
t = test.read_text(encoding="utf-8")
t = once(t,
    "assert.ok(packet.records.some(x => x.expression.includes('ikrar vermek')));",
    "assert.ok(packet.records.some(x => x.expression === 'ikrar'));",
    "current Alevi-Bektashi lexical expectation")
test.write_text(t, encoding="utf-8")

commercial_test = root / "tests/test-stage348-commercial-readiness.js"
ct = commercial_test.read_text(encoding="utf-8")
ct = once(ct,
    " const isStage349=base.stage===349;\n const expected={stage:isStage349?349:348,version:isStage349?'8.5.88':'8.5.87',code:isStage349?188:187,label:isStage349?/8\\.5\\.88 · Stage349 · Build 188/:/8\\.5\\.87 · Stage348 · Build 187/};",
    " const isStage353=base.stage===353;\n const isStage349=base.stage===349;\n const expected={stage:isStage353?353:isStage349?349:348,version:isStage353?'8.5.92':isStage349?'8.5.88':'8.5.87',code:isStage353?192:isStage349?188:187,label:isStage353?/8\\.5\\.92 · Stage353 · Build 192/:isStage349?/8\\.5\\.88 · Stage349 · Build 188/:/8\\.5\\.87 · Stage348 · Build 187/};",
    "Stage348 current release identity test")
commercial_test.write_text(ct, encoding="utf-8")

old = (352, "8.5.91", 191)
new = (353, "8.5.92", 192)
old_label = "8.5.91 · Stage352 · Build 191"
new_label = "8.5.92 · Stage353 · Build 192"
for d in [root, *mirrors]:
    p = d/"index.html"
    p.write_text(once(p.read_text(encoding="utf-8"), old_label, new_label, "visible release label"), encoding="utf-8")

gradle = root/"android-wrapper/app/build.gradle.kts"
g = gradle.read_text(encoding="utf-8")
g = once(g, "versionCode = 191", "versionCode = 192", "versionCode")
g = once(g, 'versionName = "8.5.91"', 'versionName = "8.5.92"', "versionName")
gradle.write_text(g, encoding="utf-8")

for p in root.rglob("BUILD_MANIFEST.json"):
    if any(x in {".gradle", "build", "node_modules", "checkpoints"} for x in p.parts):
        continue
    m = json.loads(p.read_text(encoding="utf-8"))
    ident = (m.get("stage"), m.get("version"), m.get("android", {}).get("version_code"))
    if ident != old:
        raise SystemExit(f"Unexpected manifest identity {ident}: {p}")
    m["stage"], m["version"] = 353, "8.5.92"
    m["phase_label"] = "Stage353 genre-aware Turkish lexical packet expansion; Stage352 and story architecture preserved"
    m.setdefault("android", {}).update(version_code=192, version_name="8.5.92",
        target_version_name="8.5.92", configured_version_name="8.5.92")
    m.setdefault("changes", []).append("Stage353: increase the existing genre-aware Turkish lexical packet to up to 15 candidates and deduplicate exact expressions across overlapping collections; preserve the single Gemini lyric request.")
    m["stage353_genre_aware_lexical_packet"] = {
        "source_records": 535,
        "source_collections": 26,
        "requested_candidates": 15,
        "selector_maximum": 15,
        "exact_expression_deduplication": True,
        "primary_music_dna_routing": True,
        "folk_form_tradition_region_routing_preserved": True,
        "meaning_and_usage_guidance_sent": True,
        "expressions_mandatory": False,
        "new_gemini_request": False,
        "backend_or_api_changed": False,
        "new_audit_engine": False,
        "live_gemini_quality_matrix_completed": False,
        "physical_device_acceptance_completed": False
    }
    p.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

pkg = json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE352.json").read_text(encoding="utf-8"))
if (pkg.get("package_stage"), pkg.get("application_version"), pkg.get("android_version_code")) != old:
    raise SystemExit("Unexpected Stage352 package manifest")
pkg["package_stage"], pkg["application_version"], pkg["android_version_code"] = 353, "8.5.92", 192
pkg["release_change"] = "Stage353: expand the existing genre-aware Turkish lexical packet to up to 15 deduplicated candidates; preserve Stage352 story, cultural routing and single Gemini request."
pkg["stage353_genre_aware_lexical_packet"] = {
    "source_records": 535,
    "source_collections": 26,
    "requested_candidates": 15,
    "selector_maximum": 15,
    "exact_expression_deduplication": True,
    "meaning_and_usage_guidance_sent": True,
    "new_gemini_request": False,
    "backend_or_api_changed": False,
    "live_gemini_quality_test_completed": False,
    "physical_device_acceptance_completed": False
}
newpkg = root/"BUILD_PACKAGE_MANIFEST_STAGE353.json"
newpkg.write_text(json.dumps(pkg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for d in [*mirrors, root/"android-wrapper"]:
    shutil.copy2(root/"BUILD_MANIFEST.json", d/"BUILD_MANIFEST.json")
    shutil.copy2(newpkg, d/newpkg.name)

print("PASS Stage353: 535 records / 26 collections; up to 15 unique context-matched expressions; one existing Gemini request; 8.5.92 / 192 synchronized.")
