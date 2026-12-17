#!/usr/bin/env python3
from pathlib import Path
import json, re, shutil, sys

root=Path(sys.argv[1]).resolve()
old=(347,"8.5.86",186)
new=(348,"8.5.87",187)
old_label="8.5.86 · Stage347 · Build 186"
new_label="8.5.87 · Stage348 · Build 187"

def replace_once(text, old, new, label):
    if new in text and old not in text:
        return text
    count=text.count(old)
    if count!=1:
        raise SystemExit(f"{label}: expected one Stage347 source anchor, found {count}")
    return text.replace(old,new,1)

# Stage348 quality patch: distinguish narrative-led writing from groove/refrain-led forms.
app_path=root/"app.js"
app=app_path.read_text()
app=replace_once(app,
 "Build one clear narrative/emotional arc. Each verse must add a new action, revelation, image or consequence; later sections must logically grow from what came before. Keep narrator, tense, relationships and point of view consistent unless a deliberate, understandable transition is part of the story.",
 "Build one clear narrative/emotional arc when the brief or selected form is story-led. In story-led songs, each later narrative section should add a meaningful action, revelation, changed circumstance, decision or consequence; do not merely paraphrase an earlier verse. For groove-led, refrain-led, dance, chant or non-narrative forms, do not invent a plot or force a new event into every section: develop the song through purposeful hook returns, rhythmic/vocal variation, call-and-response, changing emphasis, emotional shading and arrangement space while keeping one coherent emotional or thematic thread. The selected primary Music DNA and explicit structure choice determine which form is appropriate. Keep narrator, tense, relationships and point of view consistent when a narrative is present.",
 "Stage159 genre-aware story progression")
app=replace_once(app,
 "maintain grammatical correctness, idiomatic naturalness, semantic clarity, coherent narrator/time/viewpoint and story progression; use concrete meaningful imagery;",
 "maintain grammatical correctness, idiomatic naturalness and semantic clarity; preserve a coherent narrator/time/viewpoint when the song is narrative-led, and otherwise maintain a coherent emotional or thematic thread without inventing a plot; use concrete meaningful imagery;",
 "Stage160 universal quality layer")
app_path.write_text(app)

prompt_path=root/"stage288-complete-prompt-synthesis.js"
prompt=prompt_path.read_text()
prompt=replace_once(prompt,
 "'2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'Preserve the causal chain: event → goal vs obstacle → development changing the options → motivated decision → consequence answering the opening. Dramatize, do not recite the plan. Verse 1 sets event/goal/obstacle; Verse 2 changes the situation; bridge is optional; ending shows consequence or an intentional open position. Keep relationship and POV consistent. One coherent plan, not unrelated cues. Preserve user facts; do not force plots onto non-narrative pieces. HUMAN-FIRST: build from human conflict, choice and consequence; objects are optional and must earn their place.',",
 "'2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'When this is a story-led song, preserve the causal chain: event → goal vs obstacle → development changing the options → motivated decision → consequence answering the opening. Dramatize, do not recite the plan. Verse 1 may establish event/goal/obstacle; a later narrative section should change the story state; the ending shows a consequence or an intentional open position. Keep relationship and POV consistent. One coherent plan, not unrelated cues. Preserve user facts; do not force a plot onto a non-narrative portrait, groove-led dance vocal or refrain-led form. HUMAN-FIRST: build from human conflict, choice and consequence when narrative is intended; objects are optional and must earn their place.',",
 "Stage307 story-vs-groove distinction")
prompt=replace_once(prompt,
 "'5A. FLOW: '+prosodyGuidance,",
 "'5A. FLOW: '+prosodyGuidance,\n      '5B. GENRE-AWARE FORM GOVERNANCE: The selected primary Music DNA, profile arrangement guidance and explicit structure preference are authoritative. For story-led songs, preserve causal development without padding. For groove-led dance identities (including Afro House, Organic/Deep House and related continuous-groove forms), refrain-led traditional forms, chants or participatory call-and-response, do not force a pop plot, a new event in every verse, or a conventional verse/chorus/bridge sequence. Build meaningful progression through hook/refrain returns, vocal motif variation, call-and-response, phrasing, energy, texture and arrangement space. Repetition is valid when it serves groove, communal response or emotional emphasis; remove only empty, unmotivated repetition. Non-narrative emotional portraits are valid. Never invent a story solely to satisfy a story checklist, and never flatten a story-led song into a generic loop.',",
 "Stage307 genre-aware form governance")
prompt=replace_once(prompt,
 "'6. STORY PROGRESSION: Verse 1: event/goal/obstacle. Verse 2: causal change, not repeated emotion. Decision: clear reason. Ending: consequence, not a generic moral. Requests are not approvals; intentions are not outcomes. Never invent outcomes. Avoid default apology, burden-sharing or mentor reversal unless this arc requires it. New props/settings alone are not a new story. OBJECT TEST: if a prop erases the conflict or choice when removed, rebuild around human action; never swap in another prop. Recent evidence: '+String(c.storyDiversityGuidance||'None.').slice(0,20),",
 "'6. STORY PROGRESSION: Apply this section only when the selected brief/form is story-led: opening event/goal/obstacle; later causal change, not a paraphrase; motivated decision; consequence, not a generic moral. Requests are not approvals; intentions are not outcomes. Never invent outcomes. Avoid default apology, burden-sharing or mentor reversal unless this arc requires it. New props/settings alone are not a new story. OBJECT TEST: if a prop erases the conflict or choice when removed, rebuild around human action; never swap in another prop. For groove-led or non-narrative forms, assess thematic/emotional continuity and purposeful musical repetition instead of demanding plot progression. Recent evidence: '+String(c.storyDiversityGuidance||'None.').slice(0,20),",
 "Stage307 conditional story progression")
prompt_path.write_text(prompt)
for d in [root,root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]:
    if d!=root:
        shutil.copy2(app_path,d/"app.js")
        shutil.copy2(prompt_path,d/"stage288-complete-prompt-synthesis.js")

gradle=root/"android-wrapper/app/build.gradle.kts"
g=gradle.read_text()
if g.count("versionCode = 186")!=1 or g.count('versionName = "8.5.86"')!=1:
    raise SystemExit("Unexpected base Gradle identity; refusing unsafe version rewrite")
gradle.write_text(g.replace("versionCode = 186","versionCode = 187",1).replace('versionName = "8.5.86"','versionName = "8.5.87"',1))

manifest_paths=sorted(p for p in root.rglob("BUILD_MANIFEST.json") if not any(x in {".gradle","build","node_modules"} for x in p.parts))
if len(manifest_paths)<5: raise SystemExit(f"Expected mirrored BUILD_MANIFEST files, found {len(manifest_paths)}")
for p in manifest_paths:
    m=json.loads(p.read_text())
    ident=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
    if ident!=old: raise SystemExit(f"Unexpected manifest identity {ident}: {p}")
    m["stage"]=348; m["version"]="8.5.87"
    m["phase_label"]="Stage348 genre-aware songwriting quality, preserved Stage347 production controls and commercial-readiness gates"
    m.setdefault("android",{}).update(version_code=187,version_name="8.5.87",target_version_name="8.5.87",configured_version_name="8.5.87")
    m.setdefault("changes",[]).append("Stage348: preserves Stage347 features; separates story-led progression from groove/refrain-led forms without adding Gemini calls or audit engines.")
    m["stage348_quality_patch"]={
      "stage347_features_preserved":True,
 "story_led_causal_progression_preserved":True,
 "groove_and_refrain_led_forms_supported":True,
 "non_narrative_forms_allowed":True,
      "story_led_causal_progression_preserved":True,
      "groove_and_refrain_led_forms_supported":True,
      "non_narrative_forms_allowed":True,
      "new_audit_engine":False,
      "additional_gemini_request":0,
      "gemini_call_order_changed":False,
      "backend_changed":False,
      "live_gemini_quality_matrix_completed":False,
      "physical_device_acceptance_completed":False,
      "production_cost_measured":False,
      "debug_apk_only":True
    }
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")

oldpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE347.json"
pkg=json.loads(oldpkg.read_text())
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=old:
    raise SystemExit("Unexpected Stage347 package manifest identity")
pkg["package_stage"]=348
pkg["application_version"]="8.5.87"
pkg["android_version_code"]=187
pkg["release_change"]="Stage348 preserves Stage347 production controls and adds genre-aware story-vs-groove songwriting governance and commercial-readiness gates."
pkg["stage348_quality_patch"]={
 "stage347_features_preserved":True,
 "story_led_causal_progression_preserved":True,
 "groove_and_refrain_led_forms_supported":True,
 "non_narrative_forms_allowed":True,
 "new_audit_engine":False,
 "additional_gemini_request":0,
 "gemini_call_order_changed":False,
 "backend_changed":False,
 "live_gemini_quality_matrix_completed":False,
 "physical_device_acceptance_completed":False,
 "production_cost_measured":False,
 "debug_apk_only":True
}
newpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE348.json"
newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")

dirs=[root,root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    p=d/"index.html"
    s=p.read_text()
    if old_label not in s: raise SystemExit(f"Stage347 label missing in {p}")
    p.write_text(s.replace(old_label,new_label,1))
    if d!=root:
        shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json")
        shutil.copy2(newpkg,d/newpkg.name)
shutil.copy2(root/"BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(newpkg,root/"android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE348.json")

# Verify all runtime identity copies and the unchanged application id.
for d in dirs:
    m=json.loads((d/"BUILD_MANIFEST.json").read_text())
    assert (m["stage"],m["version"],m["android"]["version_code"])==new
    assert new_label in (d/"index.html").read_text()
assert 'applicationId = "com.songdna.studio"' in gradle.read_text()
assert "versionCode = 187" in gradle.read_text()
assert 'versionName = "8.5.87"' in gradle.read_text()
print("PASS Stage348 release identity: 8.5.87 / Stage348 / versionCode 187")
