import json, pathlib, shutil, sys

root=pathlib.Path(sys.argv[1]).resolve()
stage331=pathlib.Path(sys.argv[2]).resolve()

def replace_once(path, old, new, label):
    text=path.read_text(encoding="utf-8")
    count=text.count(old)
    if count!=1:
        raise SystemExit(f"{label}: expected one exact source block, found {count}")
    path.write_text(text.replace(old,new,1),encoding="utf-8")

# Stage330 and Stage331 are separate overlays from the same Stage329 base.
# Keep Stage330's linewise audit implementation and verify Stage315 story engine identity.
for name in ["stage315-editorial-story-engine.js"]:
    if (root/name).read_bytes() != (stage331/name).read_bytes():
        raise SystemExit(f"Incompatible Stage315 source: {name}")

prompt=root/"stage288-complete-prompt-synthesis.js"
replace_once(prompt,
"""    const blueprint=selectedStory.storyBlueprint&&typeof selectedStory.storyBlueprint==='object'?selectedStory.storyBlueprint:{};
    const storySeed=!c.userStoryRequest&&!selectedStory.custom&&blueprint.premise?{
      premise:String(blueprint.premise).slice(0,220),
      area:String(selectedStory.area||blueprint.area||'').slice(0,90),
      narrativeMode:String(blueprint.narrativeMode||'').slice(0,80),
      emotionalRegister:String(blueprint.emotionalRegister||'').slice(0,70)
    }:null;""",
"""    const blueprint=selectedStory.storyBlueprint&&typeof selectedStory.storyBlueprint==='object'?selectedStory.storyBlueprint:{};
    const selectedAxes=selectedStory.axes&&typeof selectedStory.axes==='object'?selectedStory.axes:{};
    const cue=(value)=>String(value||'').trim().split(/\\s+/).slice(0,4).join(' ');
    const storySeed=!c.userStoryRequest&&!selectedStory.custom&&blueprint.premise?{
      premise:String(blueprint.premise).slice(0,220),
      storyCues:[cue(selectedAxes.event),cue(selectedAxes.relation),cue(selectedAxes.conflict),cue(selectedAxes.choice),cue(selectedAxes.pov),cue(selectedAxes.ending)]
    }:null;""","Stage331 compact cue delivery")

replace_once(prompt,
"""      '2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'For story-led songs, clarify who is involved and their relationship, what the protagonist wants, the obstacle, the event or choice that changes things, the stakes and result. Show the chain—situation, pressure, action, result—in the lyrics. Keep motives clear; preserve user facts. No unexplained return or convenient resolution. Do not force plots onto portraits, dance vocals or emotional moments.',""",
"""      '2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'For story-led songs, clarify who is involved and their relationship, what the protagonist wants, the obstacle, the stakes and result. Show the chain—situation, pressure, action, result—in the lyrics. Five links: OPENING EVENT—what starts it; CONFLICT—who wants what and what blocks them; DEVELOPMENT—what changes; DECISION REASON—why the choice follows; OUTCOME—what consequence follows or what clear final position completes an intentional open ending. The six selected story cues are optional and subordinate to the premise; ignore mismatches. Preserve user facts. Do not force plots onto portraits, dance vocals or emotional moments.',""","Five-point generation story check")

replace_once(prompt,
"""      '1. USER BRIEF: Preserve the user’s subject, facts, point of view, exact phrases, exclusions and requested form. The selected language and creative input below are authoritative; never replace a specific request with an automatic premise.',""",
"""      '1. USER BRIEF: Preserve the user’s subject, facts, point of view, exact phrases, exclusions and requested form. The user’s language and creative input are authoritative.',""","compact user brief")
replace_once(prompt,
"""      '3. LANGUAGE: Write in '+language+' with native grammar, idiom and natural word order. A grammatically possible line can still be unnatural: judge the complete phrase and sentence, not isolated words. If unnatural, rewrite the whole phrase or sentence rather than patching one word. '+languageNaturalness+' Keep poetic imagery when its meaning is clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice for rhyme. Keep the voice vivid and adult, not flat or simplistic.',""",
"""      '3. LANGUAGE: Write in '+language+' with native grammar, idiom and natural word order. A grammatically possible line can still be unnatural: judge the complete phrase and sentence, not isolated words. '+languageNaturalness+' Keep poetic imagery when its meaning is clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice for rhyme. Keep the voice vivid and adult, not flat or simplistic.',""","remove duplicate phrase-repair instruction")
replace_once(prompt,
"""      '5. FORM AND HOOK: Give the chorus one specific, memorable thought that is singable—not a plot summary or explanation. Keep the hook concise enough to remember; avoid question chains and generic life lessons.',""",
"""      '5. FORM AND HOOK: Give the chorus one specific, memorable thought that is singable—not a plot summary or explanation. Keep the hook concise enough to remember; avoid question chains and generic life lessons.',""","hook contract")
replace_once(prompt,
"""      '6. STORY PROGRESSION: Verse 1 sets situation/tension and who wants what. Verse 2 adds a new fact, action or consequence; Verse 2 must change the situation, not paraphrase. Bridge, if used, adds information or shifts perspective. Let the event determine the ending; avoid default reconciliation, self-liberation or new-start arcs. End with the consequence, not a generic moral. Avoid recent conflict arcs. A different object or setting is not a different story. Recent actual-story and lyric evidence: '+(c.storyDiversityGuidance||'No recent story memory is available.'),""",
"""      '6. STORY PROGRESSION: Verse 1 sets situation/tension and who wants what. Verse 2 adds a new fact, action or consequence; Verse 2 must change the situation, not paraphrase. Decision reason follows the preceding event. Bridge, if used, adds information or shifts perspective. Let the event determine the ending; avoid default reconciliation, self-liberation or new-start arcs. End with the consequence, not a generic moral. Avoid recent conflict arcs. A different object or setting is not a different story. Recent evidence: '+(c.storyDiversityGuidance||'No recent story memory is available.'),""","five-point verse progression")
replace_once(prompt,
"""      '7. ARTISTRY: Use metaphor, internal rhyme and poetic compression only when they sharpen this song’s thought. Preserve distinctive details that genuinely belong to the situation; do not imitate or recycle reference lyrics, images or plots.',""",
"""      '7. ARTISTRY: Use only imagery that sharpens the thought; do not recycle references.',""","compact artistry")
replace_once(prompt,
"""      '8. FINAL CHECK: Check point of view, pronouns, time and cause/effect; follow who is involved, what happened and what changed. Read every line naturally and repair unclear or incomplete wording as a whole line, without disturbing strong lines. Confirm Verse 2 advances the event and the ending follows from it. Return no plan, explanation or score.'""",
"""      '8. FINAL CHECK: Can the listener infer the opening event, conflict, development, decision reason and outcome/final position? Repair only missing links. Open endings are valid; do not force a happy ending. Check point of view, pronouns, time and cause/effect; read every line naturally and repair unclear lines as a whole. Return no plan, explanation or score.'""","five-point final check")

# Add the same five checks to LYRICMIND's existing audit owner; Independent Review inherits it.
audit=root/"lyrics-coherence-engine.js"
needle="Do not demand literal retelling of every theme word, and do not misclassify metaphor, flashback, unreliable narration or intentional ambiguity as story errors.\\n\\nSELECTED CONTEXT (authoritative):"
insert="Do not demand literal retelling of every theme word, and do not misclassify metaphor, flashback, unreliable narration or intentional ambiguity as story errors.\\n\\nSTORY CAUSALITY — FIVE-POINT REVIEW: For story-led lyrics, verify (1) OPENING EVENT: can the listener infer the concrete event or change that starts the story; (2) CONFLICT: are the parties, their wants and the actual obstacle understandable; (3) DEVELOPMENT: does each later section add a new fact, action, pressure or consequence; (4) DECISION REASON: is the protagonist’s choice motivated by the preceding event or realization; (5) OUTCOME: does the consequence address the opening tension, or does an intentionally open ending leave the protagonist’s final position clear? Judge what the lyrics actually communicate, not what the plan merely contains. Use exact line evidence for verified gaps. Do not require a happy ending. For portraits, dance vocals or non-narrative emotional pieces, do not invent a plot requirement. Do not infer missing user facts.\\n\\nSELECTED CONTEXT (authoritative):"
replace_once(audit,needle,insert,"LYRICMIND five-point story audit")

# Release identity: Stage333 / 8.5.74 / Android versionCode 174.
gradle=root/"android-wrapper/app/build.gradle.kts"
replace_once(gradle,"versionCode = 173","versionCode = 174","Gradle versionCode")
replace_once(gradle,'versionName = "8.5.73"','versionName = "8.5.74"',"Gradle versionName")

manifest=json.loads((root/"BUILD_MANIFEST.json").read_text(encoding="utf-8"))
if (manifest.get("stage"),manifest.get("version"),manifest.get("android",{}).get("version_code"))!=(330,"8.5.73",173):
    raise SystemExit("Unexpected Stage330 manifest identity")
manifest["stage"]=333
manifest["version"]="8.5.74"
manifest["phase_label"]="Stage333 five-point story causality with Stage330 complete linewise editorial review and Stage331 story cues"
manifest["android"].update(version_code=174,version_name="8.5.74",target_version_name="8.5.74",configured_version_name="8.5.74",version_code_status="VERIFIED",build_ready=True)
manifest.setdefault("changes",[]).append("Stage333 combines Stage330 exact-source linewise editorial review with Stage331 story cue delivery; adds five-point story causality checks to the existing Stage288 generation and LYRICMIND audit prompts. No new engine, Gemini request, API or backend change.")
manifest["stage333_story_causality"]={
 "existing_prompt_owner":"Stage288 / Stage307 ordered Lyrics prompt",
 "existing_audit_owner":"LYRICMIND buildAuditPrompt; Independent Review inherits the same audit contract",
 "five_checks":["opening_event","concrete_conflict","story_development","decision_reason","outcome_or_clear_open_ending"],
 "non_narrative_exemption":True,"happy_ending_required":False,
 "plan_presence_is_not_lyric_evidence":True,"linewise_source_ledger_required":True,
 "additional_gemini_calls":0,"new_engine_layers":0,"new_api_endpoints":0,
 "backend_changed":False,"render_deployed":False
}
manifest_paths=["BUILD_MANIFEST.json","www/BUILD_MANIFEST.json","android-wrapper/BUILD_MANIFEST.json",
 "android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",
 "android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",
 "android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
for rel in manifest_paths:
    (root/rel).write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

package=json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE330.json").read_text(encoding="utf-8"))
package.update(package_stage=333,application_version="8.5.74",android_version_code=174,base_stage=332,
 focus="Preserve Stage330 exact-source linewise editorial review and Stage331 story cue delivery; strengthen five-point story causality in the existing generation and LYRICMIND prompts.")
package["preserved"].update(stage331_story_cues=True,stage332_alternating_32_song_cycle=True,stage333_five_point_story_causality=True,
 additional_gemini_calls=0,new_engine_layers=0,new_api_endpoints=0)
package["verification"].update(node_tests="pending CI",android_debug_apk="pending CI",
 matched_live_gemini_quality="required before claiming editorial improvement",physical_device_install="not tested")
package_paths=["BUILD_PACKAGE_MANIFEST_STAGE333.json","www/BUILD_PACKAGE_MANIFEST_STAGE333.json",
 "android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE333.json",
 "android-wrapper/app/src/main/assets/BUILD_PACKAGE_MANIFEST_STAGE333.json",
 "android-wrapper/app/src/main/assets/www/BUILD_PACKAGE_MANIFEST_STAGE333.json",
 "android-wrapper/app/src/main/assets-runtime/www/BUILD_PACKAGE_MANIFEST_STAGE333.json"]
for rel in package_paths:
    (root/rel).write_text(json.dumps(package,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

# Synchronize the active prompt, audit owner and release identity across runtime mirrors.
mirrors=["www","android-wrapper/app/src/main/assets","android-wrapper/app/src/main/assets/www","android-wrapper/app/src/main/assets-runtime/www"]
for d in mirrors:
    d=root/d
    for name in ["stage288-complete-prompt-synthesis.js","lyrics-coherence-engine.js"]:
        shutil.copy2(root/name,d/name)
    shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json")
    shutil.copy2(root/"BUILD_PACKAGE_MANIFEST_STAGE333.json",d/"BUILD_PACKAGE_MANIFEST_STAGE333.json")
    h=d/"index.html"
    text=h.read_text(encoding="utf-8")
    for old,new in [("8.5.73","8.5.74"),("Stage330","Stage333"),("Stage331","Stage333"),("Stage332","Stage333"),("Build 173","Build 174")]:
        text=text.replace(old,new)
    h.write_text(text,encoding="utf-8")
h=root/"index.html"
text=h.read_text(encoding="utf-8")
for old,new in [("8.5.73","8.5.74"),("Stage330","Stage333"),("Stage331","Stage333"),("Stage332","Stage333"),("Build 173","Build 174")]:
    text=text.replace(old,new)
h.write_text(text,encoding="utf-8")

# Update tests that assert the current release identity; historical-stage assertions remain intact.
for test in (root/"tests").glob("*.js"):
    text=test.read_text(encoding="utf-8")
    for old,new in [
      ("manifest.stage,330","manifest.stage,333"),("m.stage,330","m.stage,333"),
      ("manifest.stage,331","manifest.stage,333"),("m.stage,331","m.stage,333"),
      ("manifest.version,'8.5.73'","manifest.version,'8.5.74'"),("m.version,'8.5.73'","m.version,'8.5.74'"),
      ("manifest.android.version_code,173","manifest.android.version_code,174"),("m.android.version_code,173","m.android.version_code,174"),
      ("pkg.package_stage,330","pkg.package_stage,333"),("pkg.application_version,'8.5.73'","pkg.application_version,'8.5.74'"),
      ("pkg.android_version_code,173","pkg.android_version_code,174"),("versionCode = 173","versionCode = 174"),
      (r'versionName = "8\.5\.73"',r'versionName = "8\.5\.74"'),
      (r'8\.5\.73 · Stage330 · Build 173',r'8\.5\.74 · Stage333 · Build 174'),
      (r'8\.5\.73 · Stage331 · Build 173',r'8\.5\.74 · Stage333 · Build 174'),
      ("BUILD_PACKAGE_MANIFEST_STAGE330.json","BUILD_PACKAGE_MANIFEST_STAGE333.json")]:
        text=text.replace(old,new)
    test.write_text(text,encoding="utf-8")

# Import Stage331's regression test from its verified source artifact and fix its old escaped whitespace regex.
shutil.copy2(stage331/"tests/test-stage331-story-cue-delivery.js",root/"tests/test-stage331-story-cue-delivery.js")
test331=root/"tests/test-stage331-story-cue-delivery.js"
text=test331.read_text(encoding="utf-8").replace(r"split(/\\s+/)",r"split(/\s+/)").replace(".slice(0,6)",".slice(0,4)")
for old,new in [
 ("m.stage,331","m.stage,333"),("m.version,'8.5.73'","m.version,'8.5.74'"),
 ("m.android.version_code,173","m.android.version_code,174"),("versionCode = 173","versionCode = 174"),
 (r'versionName = "8\.5\.73"',r'versionName = "8\.5\.74"'),
 (r'8\.5\.73 · Stage331 · Build 173',r'8\.5\.74 · Stage333 · Build 174')]:
    text=text.replace(old,new)
test331.write_text(text,encoding="utf-8")

test332=root/"tests/test-stage332-32-song-cycle.js"
if test332.exists():
    text=test332.read_text(encoding="utf-8").replace(".slice(0, 6)",".slice(0, 4)")
    test332.write_text(text,encoding="utf-8")

print("Stage333 overlay applied: Stage330 linewise engines + Stage331 story cues + five-point story integrity.")
