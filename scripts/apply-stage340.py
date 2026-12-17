#!/usr/bin/env python3
"""Stage340: connect the active writer contract and enforce causal evidence."""
from pathlib import Path
import json, shutil, sys

R=Path(sys.argv[1]).resolve()
def replace(path, old, new, label):
    p=R/path
    s=p.read_text(encoding="utf-8")
    n=s.count(old)
    if n != 1:
        raise SystemExit(f"{label} anchor mismatch in {path}: {n}")
    p.write_text(s.replace(old,new,1),encoding="utf-8")

prompt="stage288-complete-prompt-synthesis.js"
old_story="""      '2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'Preserve the causal chain: event → goal vs obstacle → development changing the options → motivated decision → consequence answering the opening. Dramatize, do not recite the plan. Verse 1 sets event/goal/obstacle; Verse 2 changes the situation; bridge is optional; ending shows consequence or an intentional open position. Keep relationship and POV consistent. One coherent plan, not unrelated cues. Preserve user facts; do not force plots onto non-narrative pieces. HUMAN-FIRST: build from human conflict, choice and consequence; objects are optional and must earn their place.',"""
new_story="""      '2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'Preserve the causal chain: event → goal vs obstacle/conflict → development changing the options → motivated decision → consequence. Verse 1 sets event/goal/obstacle; Verse 2 changes the situation; bridge is optional; ending shows consequence. Keep POV consistent. One coherent plan, not unrelated cues. Preserve user facts; do not force plots onto non-narrative pieces. HUMAN-FIRST: originality comes from human stakes and choices; Objects are optional; settings are optional too, never plot substitutes. OBJECT TEST: props never replace human action.',"""
old_helper="""    const languageNaturalness=/turkish|türkçe|turkce|^tr$/i.test(language)
      ? 'TURKISH PHRASE CHECK: Use natural contemporary Turkish; reject invented collocations, broken idioms, dangling phrases and rhyme-driven inversions. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.'
      : 'PHRASE CHECK: Reject invented collocations, broken idioms and dangling syntax. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.';"""
new_helper="""    const languageNaturalness=/turkish|türkçe|turkce|^tr$/i.test(language)
      ? 'TURKISH PHRASE CHECK: Use natural contemporary Turkish; reject invented collocations, broken idioms, dangling phrases and rhyme-driven inversions. Meaning must be clear without explanation.'
      : 'PHRASE CHECK: Use idiomatic selected-language syntax and collocations; reject broken idioms, dangling phrases and rhyme-led inversions. Meaning must be clear without explanation.';"""
old_language="""      '3. LANGUAGE: Write idiomatic '+language+'. Judge the full phrase, not isolated words. '+languageNaturalness+' Reject invented collocations, broken idioms, dangling syntax and rhyme-led inversions; repair the whole defective line. Keep poetic images only when clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice. Keep the voice vivid and adult, not flat or simplistic.',"""
new_language="""      '3. LANGUAGE: Write idiomatic '+language+'. Judge the full phrase, not isolated words. '+languageNaturalness+' rewrite the whole phrase or sentence rather than patching one word; rewrite the whole defective line when needed. Keep poetic images only when clear and earned. Check complete syntax, natural collocations and clear meaning; reject opaque images and rhyme-led inversions. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice. Keep the voice vivid and adult, not flat or simplistic.',"""
old_progress="""      '6. STORY PROGRESSION: Verse 1: event/goal/obstacle. Verse 2: causal change, not repeated emotion. Decision: clear reason. Ending: consequence, not a generic moral. Avoid default apology, burden-sharing or mentor reversal unless this arc requires it. New props/settings alone are not a new story. OBJECT TEST: if a prop erases the conflict or choice when removed, rebuild around human action; never swap in another prop. Recent evidence: '+String(c.storyDiversityGuidance||'None.').slice(0,20),
      '7. ARTISTRY: Use only imagery that sharpens the thought; do not recycle references.',
      '8. FINAL CHECK: Are event, conflict, development, decision reason and outcome clear? Repair missing links. Open endings are valid. Check POV, time, cause/effect and natural flow. Return lyrics only.'"""
new_progress="""      '6. STORY PROGRESSION: Verse 1 sets event/goal/obstacle; Verse 2 changes the situation, not repeated emotion. Decision: clear reason. Ending shows consequence or an honest open position. Avoid default apology, burden-sharing or mentor reversal. A request is not approval; intention is not result. Never invent outcomes. Recent evidence: '+String(c.storyDiversityGuidance||'None.').slice(0,20),
      '7. ARTISTRY: Keep imagery only when it sharpens the song.',
      'STAGE340 WRITER GATE: Turkish lines must be complete, idiomatic spoken thoughts with natural collocations. Reject dangling syntax, forced inversion, opaque images and rhyme-only wording. Distinguish request from approval; intention is not result. Never invent an unsupported outcome; leave unknown results open. Keep the chorus specific, not a generic slogan.',
      '8. FINAL CHECK: Check POV, time, cause/effect, meaning and singable flow. Repair only supported gaps; open endings are valid. Return lyrics only.'"""
old_prosody="'LANGUAGE-SPECIFIC PROSODY: Preserve Turkish suffix harmony, case endings, natural spoken word order and lexical stress. Never create a rhyme by distorting a suffix or inverting a sentence.'"
new_prosody="'LANGUAGE-SPECIFIC PROSODY: Keep Turkish suffix harmony, case endings, spoken word order and lexical stress natural; never invert a sentence for rhyme.'"
p=R/prompt
s=p.read_text(encoding="utf-8")
for old,new,label in [(old_story,new_story,"story"),(old_helper,new_helper,"language helper"),(old_language,new_language,"language section"),(old_progress,new_progress,"story progression"),(old_prosody,new_prosody,"prosody")]:
    if s.count(old)!=1: raise SystemExit(f"{label} prompt anchor mismatch: {s.count(old)}")
    s=s.replace(old,new,1)
p.write_text(s,encoding="utf-8")

engine="lyrics-coherence-engine.js"
p=R/engine
s=p.read_text(encoding="utf-8")
anchor="STORY CAUSALITY — FIVE-POINT REVIEW:"
insert="IDIOMATIC LANGUAGE EVIDENCE: For Turkish, assess the complete phrase, not isolated words. A line must communicate a coherent thought in natural spoken word order with idiomatic collocations. Flag wording that requires the listener to silently repair syntax, supply a missing relationship or guess an opaque image; do not mistake intentional metaphor or ambiguity for an error. Rhyme never validates unnatural wording.\n\n"
if s.count(anchor)!=1: raise SystemExit("LYRICMIND idiom anchor mismatch")
s=s.replace(anchor,insert+anchor,1)
ending="P1 ENDING: the ending must resolve, transform or deliberately leave open the established conflict while making the protagonist's final position understandable. Do not accept an unsupported claim that uncertainty is over."
outcome=" OUTCOME EVIDENCE: distinguish a submitted request/proposal from approval, and intention from completed result. Do not treat an application, promise or plan as proof that the external situation changed. Require lyric evidence for the causal step that produces the claimed outcome; if the result is unknown, assess an honest open ending rather than inventing success."
if s.count(ending)!=1: raise SystemExit("Story outcome anchor mismatch")
s=s.replace(ending,ending+outcome,1)
final="- Re-read every lyric line and its neighboring lines in the context of the whole song. Do not merely concatenate or repeat the reports. Search especially for unnatural native-language collocations, wrong word choice, broken syntax, semantic contradictions, unclear metaphors, forced rhyme, repeated filler, weak story causality, object-led plotting that substitutes props for human action, and lines that do not advance the song."
extra=" For claimed outcomes, verify the missing causal bridge: a submitted file/request is not approval and a stated intention is not a completed result. Do not invent an institutional response or successful resolution absent from the source."
if s.count(final)!=1: raise SystemExit("Final Gemini evidence anchor mismatch")
s=s.replace(final,final+extra,1)
p.write_text(s,encoding="utf-8")

# Keep the five active WebView copies identical.
mirrors=["www","android-wrapper/app/src/main/assets","android-wrapper/app/src/main/assets/www","android-wrapper/app/src/main/assets-runtime/www"]
for name in [prompt,engine]:
    for d in mirrors: shutil.copy2(R/name,R/d/name)

# Update legacy regression expectations to the new release identity.
for p in (R/"tests").glob("test-*.js"):
    t=p.read_text(encoding="utf-8")
    if any(x in t for x in ["m.stage,339","manifest.stage,339","pkg.package_stage,339","versionCode = 180","BUILD_PACKAGE_MANIFEST_STAGE339.json"]):
        t=t.replace("BUILD_PACKAGE_MANIFEST_STAGE339.json","BUILD_PACKAGE_MANIFEST_STAGE340.json")
        t=t.replace("8.5.80","8.5.81").replace(r"8\.5\.80",r"8\.5\.81")
        t=t.replace("versionCode = 180","versionCode = 181")
        t=t.replace("stage,339","stage,340").replace("package_stage,339","package_stage,340")
        t=t.replace("version_code,180","version_code,181").replace("android_version_code,180","android_version_code,181")
        p.write_text(t,encoding="utf-8")
p=R/"tests/test-stage320-editorial-reliability.js"
p.write_text(p.read_text(encoding="utf-8").replace(r"8\.5\.81 · Stage339",r"8\.5\.81 · Stage340"),encoding="utf-8")
p=R/"tests/test-stage328-lyric-quality-integration.js"
t=p.read_text(encoding="utf-8").replace("assert.match(p,/Verse 2: causal change/);","assert.match(p,/Verse 2 changes the situation/);").replace("assert.match(p,/not a generic moral/);","assert.match(p,/ending shows consequence/);").replace("assert.ok(p.includes('New props/settings alone are not a new story'));","assert.ok(p.includes('OBJECT TEST'));assert.ok(p.includes('Objects are optional'));")
p.write_text(t,encoding="utf-8")
p=R/"tests/test-stage338-human-first-story-object-neutrality.js"
t=p.read_text(encoding="utf-8").replace("assert.match(p,/event → goal vs obstacle → development changing the options → motivated decision → consequence/);","assert.ok(p.includes('event → goal vs obstacle/conflict → development changing the options → motivated decision → consequence'));")
p.write_text(t,encoding="utf-8")

# Release identity.
g=R/"android-wrapper/app/build.gradle.kts"
t=g.read_text(encoding="utf-8")
if "versionCode = 180" not in t or 'versionName = "8.5.80"' not in t: raise SystemExit("Stage339 Gradle identity mismatch")
g.write_text(t.replace("versionCode = 180","versionCode = 181",1).replace('versionName = "8.5.80"','versionName = "8.5.81"',1),encoding="utf-8")

m=json.loads((R/"BUILD_MANIFEST.json").read_text(encoding="utf-8"))
if m.get("stage")!=339 or m.get("version")!="8.5.80": raise SystemExit("Stage339 manifest mismatch")
m["stage"]=340; m["version"]="8.5.81"
m["phase_label"]="Reconnect the active human-first writer contract to Gemini and strengthen idiomatic language and causal-outcome verification"
m.setdefault("android",{}).update({"version_code":181,"version_name":"8.5.81","target_version_name":"8.5.81","configured_version_name":"8.5.81"})
m["stage340_active_writer_contract"]={"stage306_guidance_reconnected_to_active_prompt":True,"idiomatic_turkish_line_gate":True,"causal_outcome_evidence_gate":True,"objects_optional_not_banned":True,"primary_music_dna_preserved":True,"single_lyrics_generation_request":True,"new_generation_api_calls":0,"low_score_delivery_gate":False,"automatic_full_song_rewrite":False,"render_deployed":False}
for rel in [".","www","android-wrapper","android-wrapper/app/src/main/assets","android-wrapper/app/src/main/assets/www","android-wrapper/app/src/main/assets-runtime/www"]:
    d=R/rel; d.mkdir(parents=True,exist_ok=True)
    (d/"BUILD_MANIFEST.json").write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

pkg=json.loads((R/"BUILD_PACKAGE_MANIFEST_STAGE339.json").read_text(encoding="utf-8"))
pkg["package_stage"]=340; pkg["application_version"]="8.5.81"; pkg["android_version_code"]=181
pkg["generation_contract"]={"active_writer_gate":"human-first, idiomatic phrase integrity, meaning-before-rhyme, causal outcome evidence","stage306_guidance_reconnected":True,"objects":"optional; judged by human/story function, not noun quota","unsupported_outcome_claims":"must remain open unless brief/story supplies causal evidence"}
pkg.setdefault("editorial_review",{}).update({"idiomatic_language_evidence":True,"causal_outcome_evidence":True})
pkg.setdefault("score_policy",{}).update({"idiomatic_language_evidence":True,"causal_outcome_evidence":True})
pkg["release_change"]="Reconnect the missing human-first Stage306 writing contract to the active Gemini Lyrics prompt; verify idiomatic Turkish and prevent unsupported causal endings."
for rel in [".","www","android-wrapper","android-wrapper/app/src/main/assets","android-wrapper/app/src/main/assets/www","android-wrapper/app/src/main/assets-runtime/www"]:
    d=R/rel; d.mkdir(parents=True,exist_ok=True)
    (d/"BUILD_PACKAGE_MANIFEST_STAGE340.json").write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

for rel in ["index.html","www/index.html","android-wrapper/app/src/main/assets/index.html","android-wrapper/app/src/main/assets/www/index.html","android-wrapper/app/src/main/assets-runtime/www/index.html"]:
    p=R/rel; t=p.read_text(encoding="utf-8").replace("8.5.80","8.5.81").replace("Stage339","Stage340").replace("Build 180","Build 181"); p.write_text(t,encoding="utf-8")
print("PASS Stage340 active writer and causal-evidence overlay")
