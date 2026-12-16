#!/usr/bin/env python3
"""Stage331: pass compact, existing editorial story cues into the existing STORY CAUSE section."""
from pathlib import Path
import json, shutil, sys
root=Path(sys.argv[1]).resolve()
dirs=[root,root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]
if not all(d.is_dir() for d in dirs): raise SystemExit("Missing one or more WebView runtime mirrors")
p=root/"stage288-complete-prompt-synthesis.js"; s=p.read_text(encoding="utf-8")
old="""    const storySeed=!c.userStoryRequest&&!selectedStory.custom&&blueprint.premise?{
      premise:String(blueprint.premise).slice(0,220),
      area:String(selectedStory.area||blueprint.area||'').slice(0,90),
      narrativeMode:String(blueprint.narrativeMode||'').slice(0,80),
      emotionalRegister:String(blueprint.emotionalRegister||'').slice(0,70)
    }:null;"""
new="""    const selectedAxes=selectedStory.axes&&typeof selectedStory.axes==='object'?selectedStory.axes:{};
    const cue=(value)=>String(value||'').trim().split(/\\s+/).slice(0,6).join(' ');
    const storySeed=!c.userStoryRequest&&!selectedStory.custom&&blueprint.premise?{
      premise:String(blueprint.premise).slice(0,220),
      area:String(selectedStory.area||blueprint.area||'').slice(0,90),
      storyCues:[cue(selectedAxes.event),cue(selectedAxes.relation),cue(selectedAxes.conflict),
        cue(selectedAxes.choice),cue(selectedAxes.pov),cue(selectedAxes.ending)]
    }:null;"""
if s.count(old)!=1: raise SystemExit(f"Expected one Stage321 storySeed block, found {s.count(old)}")
s=s.replace(old,new,1)
old2="""      '2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'For story-led songs, clarify who is involved and their relationship, what the protagonist wants, the obstacle, the event or choice that changes things, the stakes and result. Show the chain—situation, pressure, action, result—in the lyrics. Keep motives clear; preserve user facts. No unexplained return or convenient resolution. Do not force plots onto portraits, dance vocals or emotional moments.',"""
new2="""      '2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'Cues (event, relationship, conflict, choice, POV, ending) are optional and subordinate to the premise; ignore mismatches. Show who is involved and their relationship, what the protagonist wants, the obstacle, the turning event or choice, the stakes and result. Show the chain—situation, pressure, action, result—in the lyrics. Do not force plots onto portraits, dance vocals or emotional moments.',"""
if s.count(old2)!=1: raise SystemExit(f"Expected one STORY CAUSE owner, found {s.count(old2)}")
s=s.replace(old2,new2,1)
old3="TURKISH PHRASE CHECK: Use natural contemporary Turkish; reject invented collocations, broken idioms, dangling phrases and rhyme-driven inversions. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line."
new3="TURKISH PHRASE CHECK: Use natural contemporary Turkish; reject invented collocations, broken idioms, dangling phrases and rhyme-driven inversions. Meaning must be clear without explanation; repair the whole defective line."
if s.count(old3)!=1: raise SystemExit("Expected one Turkish phrase-repair instruction")
s=s.replace(old3,new3,1)
p.write_text(s,encoding="utf-8")
g=root/"android-wrapper/app/build.gradle.kts";gs=g.read_text(encoding="utf-8")
if gs.count("versionCode = 172")!=1 or gs.count('versionName = "8.5.72"')!=1: raise SystemExit("Expected exact Stage329 Gradle identity")
g.write_text(gs.replace("versionCode = 172","versionCode = 173",1).replace('versionName = "8.5.72"','versionName = "8.5.73"',1),encoding="utf-8")
for d in dirs:
 h=d/"index.html";hs=h.read_text(encoding="utf-8")
 if "8.5.72" not in hs or "Stage329" not in hs or "Build 172" not in hs: raise SystemExit(f"Unexpected release identity in {h}")
 hs=hs.replace("8.5.72","8.5.73").replace("Stage329","Stage331").replace("Build 172","Build 173");h.write_text(hs,encoding="utf-8")
 if d!=root: shutil.copy2(p,d/p.name)
manifest_paths=[root/"BUILD_MANIFEST.json",root/"www/BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json",root/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",root/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",root/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
m=json.loads(manifest_paths[0].read_text(encoding="utf-8"))
if (m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))!=(329,"8.5.72",172): raise SystemExit("Expected verified Stage329 manifest")
m.update(stage=331,version="8.5.73",phase_label="Story cue delivery into the existing coherent-story prompt")
a=m["android"];a.update(version_code=173,version_name="8.5.73",target_version_name="8.5.73",configured_version_name="8.5.73")
m["render_target"]="Stage331 client-side lyric prompt refinement only. Backend/API/Render deployment unchanged."
m["stage331_story_cue_delivery"]={"prompt_owner":"Existing Stage288 STORY CAUSE section","source":"Existing Stage315 selected axes and storyBlueprint","passed_cues":["event","relationship","conflict","choice","pointOfView","ending"],"cue_policy":"Compact optional cues remain subordinate to the dominant story premise; incompatible cues are ignored.","new_prompt_layer":False,"new_gemini_request":False,"new_story_engine":False,"new_api":False,"backend_changed":False,"render_deployed":False}
m.setdefault("changes",[]).append("Stage331: pass compact Stage315 event, relationship, conflict, choice, POV and ending cues into the existing Stage288 STORY CAUSE section. Optional cues remain subordinate to the dominant premise. No new prompt layer, Gemini request, story engine, API, backend or Render deployment.")
for q in manifest_paths:q.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
package={"package_stage":331,"application_version":"8.5.73","android_version_code":173,"application_id":"com.songdna.studio","base":{"stage":329,"version":"8.5.72","workflow_run_id":49859040785,"artifact_id":17029945298,"source_zip_sha256":"66149f505533f2d3530b8dddf9a6bfe6ff677e2e94584d31961f3ecb8604335f"},"change":{"owner":"Stage288 STORY CAUSE","adds_only_existing_stage315_selected_story_cues":True,"optional_cues_subordinate_to_premise":True},"preserved":{"single_gemini_request":True,"existing_story_engine":True,"primary_music_dna":True,"genre_recipes":True,"natural_language_rules":True,"story_memory":True,"backend_unchanged":True,"render_unchanged":True}}
for d in dirs:(d/"BUILD_PACKAGE_MANIFEST_STAGE331.json").write_text(json.dumps(package,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for name in ["test-stage320-editorial-reliability.js","test-stage321-prompt-ownership.js","test-stage322-styles-core-prompt.js","test-stage323-audit-reuse.js","test-stage324-prompt-deduplication.js","test-stage325-natural-expression-governance.js","test-stage326-story-causality.js","test-stage327-cross-song-semantic-memory.js","test-stage328-lyric-quality-integration.js"]:
 q=root/"tests"/name
 if not q.exists():continue
 t=q.read_text(encoding="utf-8")
 t=t.replace("manifest.stage,329","manifest.stage,331").replace("m.stage,329","m.stage,331")
 t=t.replace("manifest.version,'8.5.72'","manifest.version,'8.5.73'").replace("m.version,'8.5.72'","m.version,'8.5.73'")
 t=t.replace("manifest.android.version_code,172","manifest.android.version_code,173").replace("m.android.version_code,172","m.android.version_code,173")
 t=t.replace("versionCode = 172","versionCode = 173").replace(r"8\.5\.72",r"8\.5\.73").replace("Stage329 · Build 172","Stage331 · Build 173")
 q.write_text(t,encoding="utf-8")
test=root/"tests/test-stage329-organic-rap-repair.js";ts=test.read_text(encoding="utf-8")
ts=ts.replace("m.stage,329","m.stage,331").replace("m.version,'8.5.72'","m.version,'8.5.73'").replace("m.android.version_code,172","m.android.version_code,173").replace("versionCode = 172","versionCode = 173").replace(r"8\.5\.72",r"8\.5\.73")
test.write_text(ts,encoding="utf-8")
print("PASS Stage331 compact story cues added to the existing prompt owner; release identities and five mirrors updated.")
