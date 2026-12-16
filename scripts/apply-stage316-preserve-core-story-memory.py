#!/usr/bin/env python3
"""Stage316: preserve the compact writer and expose recent story-axis history."""
from pathlib import Path
import json, shutil, sys

R=Path(sys.argv[1]).resolve()
engine=R/"stage315-editorial-story-engine.js"
if not engine.is_file(): raise SystemExit("Missing Stage316 story-memory engine")
manifest=R/"BUILD_MANIFEST.json"
m=json.loads(manifest.read_text(encoding="utf-8"))
if m.get("stage")!=315 or m.get("version")!="8.5.58" or m.get("android",{}).get("version_code")!=158:
    raise SystemExit("Stage316 requires the verified Stage315 / 8.5.58 / 158 source")
if m.get("android",{}).get("application_id")!="com.songdna.studio":
    raise SystemExit("Unexpected Android application ID")

dirs=[R,R/"www",R/"android-wrapper/app/src/main/assets",R/"android-wrapper/app/src/main/assets/www",R/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    if not d.is_dir(): raise SystemExit("Missing runtime mirror: "+str(d))
    if d!=R: shutil.copy2(engine,d/engine.name)

app=R/"app.js"
app_text=app.read_text(encoding="utf-8")
old_memory_order="currentContext.storyDiversityGuidance=[globalThis.MelodyDnaEditorialStoryEngine?.guidance(currentContext.editorialStory)||'',globalThis.MelodyDnaOriginalStoryMemory?.guidance({userRequest:userStoryRequest})||'']"
new_memory_order="currentContext.storyDiversityGuidance=[globalThis.MelodyDnaOriginalStoryMemory?.guidance({userRequest:userStoryRequest})||'',globalThis.MelodyDnaEditorialStoryEngine?.guidance(currentContext.editorialStory)||'']"
if old_memory_order not in app_text: raise SystemExit("Missing Stage315 story-memory order")
app.write_text(app_text.replace(old_memory_order,new_memory_order,1),encoding="utf-8")
for d in dirs:
    if d!=R: shutil.copy2(app,d/"app.js")

for d in dirs:
    p=d/"index.html"
    s=p.read_text(encoding="utf-8")
    pairs=[
      ("8.5.58 · Stage315 · Build 158","8.5.59 · Stage316 · Build 159"),
      ("MelodiDNA 8.5.58 · Stage315","MelodiDNA 8.5.59 · Stage316")
    ]
    for old,new in pairs:
        if old not in s: raise SystemExit("Missing Stage315 identity in "+str(p)+": "+old)
        s=s.replace(old,new)
    p.write_text(s,encoding="utf-8")

m["stage"]=316
m["version"]="8.5.59"
m["phase_label"]="Stage316 — preserve proven songwriting core; expose recent story-axis memory without adding prompt layers"
m["render_target"]="Stage316 client-side story-history guidance only. Backend, API, Render and deployment settings remain unchanged."
m.setdefault("android",{}).update({"version_code":159,"version_name":"8.5.59","target_version_name":"8.5.59","configured_version_name":"8.5.59"})
for d in dirs:
    (d/"BUILD_MANIFEST.json").write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

g=R/"android-wrapper/app/build.gradle.kts"
gs=g.read_text(encoding="utf-8")
if "versionCode = 158" not in gs or 'versionName = "8.5.58"' not in gs:
    raise SystemExit("Gradle identity is not Stage315")
gs=gs.replace("versionCode = 158","versionCode = 159",1).replace('versionName = "8.5.58"','versionName = "8.5.59"',1)
g.write_text(gs,encoding="utf-8")

package={
 "package_stage":316,"application_version":"8.5.59","android_version_code":159,
 "application_id":"com.songdna.studio",
 "base":{"stage":315,"version":"8.5.58","workflow_run_id":49679246314,"artifact_id":16944448805},
 "preserved":{
  "stage270_natural_sentence_and_meaning_core":True,
  "stage287_compact_songwriting_prompt":True,
  "stage285_best_genre_recipes_in_stage288":True,
  "stage293_300_turkish_lexical_libraries":True,
  "stage315_story_area_rotation_and_axis_selection":True,
  "lyrics_api_calls_added":0,"extra_generation_passes":0,
  "score_gate":False,"automatic_full_song_rewrite":False,
  "backend_changed":False,"render_deployed":False
 },
 "stage316_change":{
  "recently_suggested_story_axes_included_as_unconfirmed_soft_hints":True,
  "confirmed_lyric_derived_memory_priority":True,
  "history_dimensions":["event","relationship","conflict","choice","point of view","emotional arc"],
  "guidance_max_characters":480,
  "guidance_role":"unconfirmed creative suggestion; weak dampening only; confirmed lyric-derived memory comes first",
  "lyrics_or_user_text_stored_in_new_memory":False
 }
}
for d in dirs:
    (d/"BUILD_PACKAGE_MANIFEST_STAGE316.json").write_text(json.dumps(package,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print("PASS Stage316 applied: story-axis memory improved; Stage287/288 writer prompts and backend untouched.")
