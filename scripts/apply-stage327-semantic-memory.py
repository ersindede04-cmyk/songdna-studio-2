#!/usr/bin/env python3
"""Apply the Stage327 semantic story-memory overlay to a verified Stage326 source tree."""
from pathlib import Path
import hashlib, json, shutil, sys

root=Path(sys.argv[1]).resolve()
expected=(326,"8.5.69",169)
manifest_path=root/"BUILD_MANIFEST.json"
if not manifest_path.is_file():
    raise SystemExit("Stage326 BUILD_MANIFEST.json is missing")
manifest=json.loads(manifest_path.read_text())
actual=(manifest.get("stage"),manifest.get("version"),manifest.get("android",{}).get("version_code"))
if actual!=expected:
    raise SystemExit(f"Expected exact Stage326 source {expected}; found {actual}")

source=Path(__file__).resolve().parents[1]/"stage302-human-story-engine.js"
if not source.is_file():
    raise SystemExit("Stage327 semantic-memory engine source is missing")
engine=source.read_text()
if "const VERSION=2,KEY='melodydna_stage302_story_concepts_v1'" not in engine:
    raise SystemExit("Stage327 engine schema/key verification failed")
if "RECENT ACTUAL LYRIC EVIDENCE" not in engine or "function extractEvidence(lyrics)" not in engine:
    raise SystemExit("Stage327 semantic evidence logic is missing")
if any(x in engine for x in ("fetch(","XMLHttpRequest","generateContent")):
    raise SystemExit("Stage327 memory module must not add network/Gemini calls")

mirrors=[root,root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]
if not all(p.is_dir() for p in mirrors):
    raise SystemExit("One or more required runtime mirrors are missing")
for d in mirrors:
    (d/"stage302-human-story-engine.js").write_text(engine)

# Retarget historical regression tests to the Stage327 release identity while
# retaining their original Stage320–326 behavioral assertions.
for n in range(320,327):
    f=root/"tests"/("test-stage"+str(n)+"-"+{320:"editorial-reliability",321:"prompt-ownership",322:"styles-core-prompt",323:"audit-reuse",324:"prompt-deduplication",325:"natural-expression-governance",326:"story-causality"}[n]+".js")
    if not f.is_file():
        raise SystemExit(f"Missing historical regression test: {f}")
    t=f.read_text()
    t=t.replace(",326",",327").replace(", 326",", 327")
    t=t.replace("'8.5.69'","'8.5.70'").replace('"8.5.69"','"8.5.70"')
    t=t.replace("8\\.5\\.69","8\\.5\\.70").replace("8\\.5\\.68","8\\.5\\.70")
    t=t.replace("versionCode = 169","versionCode = 170")
    t=t.replace("version_code,169","version_code,170").replace("version_code, 169","version_code, 170")
    t=t.replace("BUILD_PACKAGE_MANIFEST_STAGE326.json","BUILD_PACKAGE_MANIFEST_STAGE327.json")
    t=t.replace("8.5.69 · Stage326 · Build 169","8.5.70 · Stage327 · Build 170")
    t=t.replace("Stage326 release identity","Stage327 release identity")
    t=t.replace("Stage326","Stage327").replace("Build 169","Build 170")
    f.write_text(t)

# Update all build manifests, including mirrors, without changing unrelated metadata.
manifest_files=list(root.rglob("BUILD_MANIFEST.json"))
for f in manifest_files:
    if any(part in {".gradle","build","node_modules"} for part in f.parts): continue
    m=json.loads(f.read_text())
    if m.get("stage")!=326 or m.get("version")!="8.5.69":
        raise SystemExit(f"Unexpected manifest identity in {f}: {m.get('stage')} / {m.get('version')}")
    m["stage"]=327
    m["version"]="8.5.70"
    m["phase_label"]="Cross-song semantic story memory"
    m.setdefault("android",{}).update(version_code=170,version_name="8.5.70",target_version_name="8.5.70",configured_version_name="8.5.70")
    m["stage327_semantic_story_memory"]={
      "memory_schema_version":2,
      "storage_key":"melodydna_stage302_story_concepts_v1",
      "stores_compact_actual_lyrics_evidence":True,
      "evidence_sections":["Verse 1","Verse 2","Chorus"],
      "recent_semantic_examples":5,
      "legacy_memory_compatible":True,
      "additional_gemini_calls":0,
      "new_prompt_layer":False,
      "backend_changed":False,
      "render_deployed":False
    }
    m.setdefault("changes",[]).append("Stage327: add bounded semantic evidence from successful automatic lyrics to existing Stage302/303 cross-song memory; no additional Gemini request.")
    f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")

# Create a Stage327 package manifest and mirror it to every shipped asset location.
pkg_candidates=list(root.rglob("BUILD_PACKAGE_MANIFEST_STAGE326.json"))
if not pkg_candidates:
    raise SystemExit("Stage326 package manifest not found")
pkg=json.loads(pkg_candidates[0].read_text())
pkg.update(package_stage=327,application_version="8.5.70",android_version_code=170,base_stage=326,focus="Semantic cross-song story memory using compact evidence from actual successful lyrics")
pkg.setdefault("preserved",{}).update({
 "stage326_story_causality":True,
 "stage325_natural_expression":True,
 "actual_lyrics_semantic_memory":True,
 "recent_story_examples":5,
 "legacy_memory_compatible":True,
 "additional_gemini_calls":0,
 "new_prompt_layer":False,
 "backend_changed":False,
 "render_changed":False,
 "render_deployed":False
})
pkg.setdefault("verification",{}).update({
 "node_tests":"pending CI",
 "android_debug_apk":"pending CI",
 "real_gemini_quality":"requires matched live generations",
 "physical_device_install":"not tested"
})
package_files=[]
for d in [*mirrors,root/"android-wrapper"]:
    f=d/"BUILD_PACKAGE_MANIFEST_STAGE327.json"
    f.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
    package_files.append(f)

gradle=root/"android-wrapper/app/build.gradle.kts"
s=gradle.read_text()
if 'versionCode = 169' not in s or 'versionName = "8.5.69"' not in s:
    raise SystemExit("Unexpected Stage326 Gradle version identity")
gradle.write_text(s.replace("versionCode = 169","versionCode = 170",1).replace('versionName = "8.5.69"','versionName = "8.5.70"',1))

# Update release labels in each web runtime's index.
for d in mirrors:
    f=d/"index.html"
    if not f.is_file(): raise SystemExit(f"Missing runtime index: {f}")
    s=f.read_text()
    s=s.replace("8.5.69 · Stage326 · Build 169","8.5.70 · Stage327 · Build 170")
    s=s.replace("MelodiDNA 8.5.69 · Stage326","MelodiDNA 8.5.70 · Stage327")
    f.write_text(s)

# Keep manifest and package copies byte-identical across all runtime mirrors.
for d in mirrors[1:]:
    shutil.copy2(manifest_path,d/"BUILD_MANIFEST.json")
    shutil.copy2(mirrors[0]/"BUILD_PACKAGE_MANIFEST_STAGE327.json",d/"BUILD_PACKAGE_MANIFEST_STAGE327.json")

# Ensure each runtime uses the same engine bytes.
digest=hashlib.sha256(engine.encode()).hexdigest()
for d in mirrors:
    if hashlib.sha256((d/"stage302-human-story-engine.js").read_bytes()).hexdigest()!=digest:
        raise SystemExit(f"Engine mirror mismatch: {d}")
print("PASS: Stage327 semantic memory installed in all five runtime mirrors")
print("PASS: release 8.5.70 / versionCode 170")
print("Engine SHA-256:",digest)
