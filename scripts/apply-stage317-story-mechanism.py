#!/usr/bin/env python3
"""Stage317: add coherent optional dramatic mechanisms without prompt stacking."""
from pathlib import Path
import json, shutil, sys

R=Path(sys.argv[1]).resolve()
engine=R/"stage315-editorial-story-engine.js"
if not engine.is_file(): raise SystemExit("Missing Stage317 story-mechanism engine")
manifest=R/"BUILD_MANIFEST.json"
m=json.loads(manifest.read_text(encoding="utf-8"))
if m.get("stage")!=316 or m.get("version")!="8.5.59" or m.get("android",{}).get("version_code")!=159:
    raise SystemExit("Stage317 requires the verified Stage316 / 8.5.59 / 159 source")
if m.get("android",{}).get("application_id")!="com.songdna.studio":
    raise SystemExit("Unexpected Android application ID")

dirs=[R,R/"www",R/"android-wrapper/app/src/main/assets",R/"android-wrapper/app/src/main/assets/www",R/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    if not d.is_dir(): raise SystemExit("Missing runtime mirror: "+str(d))
    if d!=R: shutil.copy2(engine,d/engine.name)

for d in dirs:
    p=d/"index.html"
    s=p.read_text(encoding="utf-8")
    pairs=[("8.5.59 · Stage316 · Build 159","8.5.60 · Stage317 · Build 160"),("MelodiDNA 8.5.59 · Stage316","MelodiDNA 8.5.60 · Stage317")]
    for old,new in pairs:
        if old not in s: raise SystemExit("Missing Stage316 identity in "+str(p)+": "+old)
        s=s.replace(old,new)
    p.write_text(s,encoding="utf-8")

m["stage"]=317
m["version"]="8.5.60"
m["phase_label"]="Stage317 — add coherent optional dramatic mechanisms to story selection; preserve the compact natural-language writer"
m["render_target"]="Stage317 client-side story selection refinement only. Backend, API, Render and deployment settings remain unchanged."
m.setdefault("android",{}).update({"version_code":160,"version_name":"8.5.60","target_version_name":"8.5.60","configured_version_name":"8.5.60"})
for d in dirs:
    (d/"BUILD_MANIFEST.json").write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

g=R/"android-wrapper/app/build.gradle.kts"
gs=g.read_text(encoding="utf-8")
if "versionCode = 159" not in gs or 'versionName = "8.5.59"' not in gs:
    raise SystemExit("Gradle identity is not Stage316")
gs=gs.replace("versionCode = 159","versionCode = 160",1).replace('versionName = "8.5.59"','versionName = "8.5.60"',1)
g.write_text(gs,encoding="utf-8")

package={
 "package_stage":317,"application_version":"8.5.60","android_version_code":160,
 "application_id":"com.songdna.studio",
 "base":{"stage":316,"version":"8.5.59","workflow_run_id":49689429000,"artifact_id":16948893980},
 "preserved":{
  "stage270_natural_turkish_and_meaning_before_rhyme":True,
  "stage287_compact_single_songwriting_prompt":True,
  "stage288_single_primary_genre_lens_and_editorial_design":True,
  "stage315_love_nonlove_rotation_and_story_area_memory":True,
  "confirmed_lyric_derived_memory_priority":True,
  "lyrics_api_calls_added":0,"extra_generation_passes":0,
  "score_gate":False,"automatic_full_song_rewrite":False,
  "backend_changed":False,"render_deployed":False
 },
 "stage317_change":{
  "category_specific_causal_mechanism_cards":{"love":12,"non_love":12},
  "mechanism_role":"optional causal spark, never a required plot or checklist",
  "mechanism_history_weight":2.5,
  "recent_suggestion_max_characters":480,
  "object_bans_added":False,
  "new_prompt_layers_added":0,
  "gemini_generation_calls_added":0
 }
}
for d in dirs:
    (d/"BUILD_PACKAGE_MANIFEST_STAGE317.json").write_text(json.dumps(package,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("PASS Stage317 applied: optional causal story mechanisms added; Stage270/287/288 writing core, one Gemini lyrics request and backend unchanged.")
