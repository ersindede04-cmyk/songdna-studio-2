#!/usr/bin/env python3
"""Apply the Stage306 evidence-led writer layer to a verified Stage305 source."""
from pathlib import Path
import json,sys
R=Path(sys.argv[1]).resolve()
rel="stage288-complete-prompt-synthesis.js"
paths=[R/rel,R/"www"/rel,R/"android-wrapper/app/src/main/assets"/rel,R/"android-wrapper/app/src/main/assets/www"/rel,R/"android-wrapper/app/src/main/assets-runtime/www"/rel]
core="""  const CORE = [
    'Follow the user brief, selected language, exclusions and requested form. Preserve the primary Music DNA as the writing identity.',
    'Write a believable song in natural, idiomatic language. Make the central idea clear before shaping rhyme, imagery or technical phrasing.',
    'Let the primary Music DNA determine voice, emotional intensity, phrase density, cadence, repetition and section design. Secondary styles are layers, not replacements.',
    'Create a song-specific hook that is memorable and singable; align natural word stress, breath and phrasing with the groove.',
    'Use human experience, thought, behaviour, relationship or choice as the source of originality. Add a concrete detail only when it genuinely reveals character, advances the moment or carries emotion.',
    'Meaning and natural speech outrank rhyme. Keep strong lines; make only the smallest change that fixes a real problem.',
    'Do not copy wording, distinctive imagery, characters or plots from reference songs; transfer craft principles only.'
  ].join(' ');"""
guide=r"""  function buildStage306EvidenceLedGuidance(context, automaticStoryMode) {
    const c=context&&typeof context==='object'?context:{};
    const language=normalize(c.language||c.languageLabel||c.selectedLanguage||'');
    const turkish=/^(turkish|turkce|turkçe|turk|tr)$/.test(language);
    const lines=[
      'STAGE306 EVIDENCE-LED SONGWRITING:',
      'Write the song the brief calls for, not a checklist. First understand its central human feeling or idea; then express it through the most natural voice and form for the primary Music DNA.',
      'Use a simple, living, idiomatic voice. Prefer clear natural expression to ornate wording, unnecessary inversion or complicated syntax. Never distort meaning, grammar, word choice or natural sentence order to force an end rhyme; a natural unrhymed line is better.',
      'Originality comes from a distinctive human angle: what someone thinks, says, does, avoids, chooses, risks or changes. Do not manufacture drama, a twist, a profession-based premise or a mandatory plot.',
      'Objects, places, weather and sensory details are allowed, but none is required. Use one only when it reveals character, changes the situation, clarifies a relationship or carries necessary emotion. Do not build a decorative inventory, swap one familiar prop for another, or force a detail to satisfy a quota. A meaningful object may remain; an irrelevant object should give way to a human action, thought, line of dialogue or choice.',
      'Avoid repeating the same underlying scene or motif across recent songs, even when its surface noun changes. Treat motif memory as a soft originality cue, never as a ban or a reason to remove a natural, story-essential detail.',
      'Choose the most effective narrative entry point for THIS song: an event already in progress, a turning point, an exchange, a memory, a confession or a quiet moment. These are options, not a mandatory checklist. Do not force a twist or a plot merely to appear original.',
      'Let sections progress when the song is story-led; a later verse may add an action, fact, decision, perspective or consequence. Do not force every verse to introduce a new event. In groove-led forms, a compact motif, repetition, call-and-response or emotional shift may be the right musical development.',
      'Give the chorus one song-specific central thought. Repetition should make it more memorable or emotionally meaningful, not merely fill space. A bridge or conventional verse-chorus plot is optional when the Music DNA does not call for it.',
      'Preserve strong natural lines and the narrator’s voice. Repair only genuine weaknesses with the smallest effective change; do not polish away personality or flatten the primary Music DNA. Keep the best lines intact.',
      'Extract only high-level craft principles from successful references: natural speech, meaningful human detail, distinctive hook, section contrast, cadence and singability. Never copy or closely imitate lyrics, distinctive metaphors, melodies, characters or plot.'
    ];
    if(turkish) lines.push('TURKISH NATURALNESS: use contemporary, idiomatic Turkish and natural word combinations. Avoid forced inversions, translation-sounding phrases, artificial suffix constructions and rhyme-driven syntax.');
    else lines.push('LANGUAGE NATURALNESS: write directly in the selected language, following its own grammar, idiom, register, collocations, script and prosody. Never transfer Turkish or English rules to another language.');
    if(automaticStoryMode===true) lines.push('AUTOMATIC STORY MODE: use the supplied Stage302/303 human-story concept as optional narrative grounding; preserve its people and meaningful situation, but do not let it impose a plot on a groove-led song.');
    else if(automaticStoryMode===false) lines.push('USER STORY MODE: honor the user’s requested subject, people, facts and exclusions. Do not override the request with an automatic theme or story concept.');
    return lines.join(' ');
  }
  function buildStage305HybridGuidance(context,automaticStoryMode) {
    return buildStage306EvidenceLedGuidance(context,automaticStoryMode);
  }
"""
for p in paths:
 if not p.is_file(): raise SystemExit("Missing prompt mirror: "+str(p))
 s=p.read_text(encoding="utf-8")
 a=s.find("  const CORE = ["); b=s.find("  ].join(' ');",a)
 if a<0 or b<0: raise SystemExit("CORE anchor missing")
 s=s[:a]+core+s[b+len("  ].join(' ');"):]
 a=s.find("  function buildStage305HybridGuidance("); b=s.find("  function buildStage288CompletePromptSynthesis(",a)
 if a<0 or b<0: raise SystemExit("Stage305 helper anchor missing")
 s=s[:a]+guide+"\n"+s[b:]
 s=s.replace("const hybrid = buildStage305HybridGuidance(c, automaticStoryMode);","const hybrid = buildStage306EvidenceLedGuidance(c, automaticStoryMode);",1)
 s=s.replace("  root.buildStage305HybridGuidance = buildStage305HybridGuidance;","  root.buildStage305HybridGuidance = buildStage305HybridGuidance;\n  root.buildStage306EvidenceLedGuidance = buildStage306EvidenceLedGuidance;",1)
 s=s.replace("'Stage305 hybrid professional songwriting layer'","'Stage306 evidence-led human-first songwriting layer'")
 p.write_text(s,encoding="utf-8")
if len({p.read_bytes() for p in paths})!=1: raise SystemExit("Prompt mirrors diverged")
g=R/"android-wrapper/app/build.gradle.kts"; t=g.read_text()
if 'versionCode = 148' not in t or 'versionName = "8.5.48"' not in t: raise SystemExit("Stage305 Gradle identity mismatch")
g.write_text(t.replace('versionCode = 148','versionCode = 149',1).replace('versionName = "8.5.48"','versionName = "8.5.49"',1))
mps=[R/"BUILD_MANIFEST.json",R/"www/BUILD_MANIFEST.json",R/"android-wrapper/BUILD_MANIFEST.json",R/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",R/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",R/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
m=json.loads(mps[0].read_text())
if m.get("stage")!=305 or m.get("version")!="8.5.48": raise SystemExit("Stage305 manifest mismatch")
m["stage"]=306;m["version"]="8.5.49";m["phase_label"]="Evidence-led human-first songwriting; genre-specific craft; balanced semantic motif diversity"
m.setdefault("android",{}).update({"version_code":149,"version_name":"8.5.49","target_version_name":"8.5.49","configured_version_name":"8.5.49"})
m["stage306_evidence_led_songwriting"]={"human_experience_first":True,"objects_allowed_not_required":True,"object_quota":False,"decorative_prop_inventory":False,"semantic_motif_cooldown":"soft/advisory","story_progression":"conditional on song form and primary Music DNA","additional_generation_api_calls":0,"low_score_generation_gate":False,"automatic_full_song_rewrite":False,"render_changed":False,"render_deployed":False}
for p in mps:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")
pkg={"package_stage":306,"application_version":"8.5.49","android_version_code":149,"application_id":"com.songdna.studio","base_stage":305,"object_policy":{"objects_allowed":True,"required_objects":False,"quota":False,"decorative_inventory":False,"semantic_motif_cooldown":"soft/advisory"},"prompt_order":["brief and human idea","primary Music DNA","natural language and meaning","distinctive human angle","only relevant concrete detail","genre-appropriate form and hook","prosody"],"preserved":{"stage302_303_story_memory":True,"stage304_multilingual_editorial":True,"stage305_editorial_repair_policy":True,"single_lyrics_request":True,"styles_plus_lyrics":True,"low_score_delivery_gate":False,"automatic_full_song_rewrite":False,"additional_generation_api_calls":0,"render_changed":False,"render_deployed":False},"android":{"gradle":"8.9","sdk":35,"java":17}}
(R/"BUILD_PACKAGE_MANIFEST_STAGE306.json").write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
for p in [R/"index.html",R/"www/index.html",R/"android-wrapper/app/src/main/assets/index.html",R/"android-wrapper/app/src/main/assets/www/index.html",R/"android-wrapper/app/src/main/assets-runtime/www/index.html"]:
 if not p.is_file():raise SystemExit("Missing index mirror: "+str(p))
 p.write_text(p.read_text().replace("8.5.48","8.5.49").replace("Stage305","Stage306").replace("Build 148","Build 149"))
print("PASS Stage306 evidence-led prompt and Android identity.")
