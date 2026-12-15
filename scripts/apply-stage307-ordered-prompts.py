#!/usr/bin/env python3
"""Apply Stage307 ordered genre-aware prompt presets to a verified Stage306 source."""
from pathlib import Path
import json,sys
R=Path(sys.argv[1]).resolve()
rel="stage288-complete-prompt-synthesis.js"
paths=[R/rel,R/"www"/rel,R/"android-wrapper/app/src/main/assets"/rel,R/"android-wrapper/app/src/main/assets/www"/rel,R/"android-wrapper/app/src/main/assets-runtime/www"/rel]
helper=r"""
  function buildStage307OrderedPrompt(context, automaticStoryMode) {
    const c=context&&typeof context==='object'?context:{};
    const first=(keys)=>keys.map(k=>c[k]).find(v=>typeof v==='string'&&v.trim())||'';
    const brief=first(['userStoryRequest','theme','songTheme','creativeTopic','storyEvent','currentTopic','broadTheme']);
    const language=first(['language','languageLabel','selectedLanguage'])||'the selected language';
    const dna=first(['primaryMusicDna','musicDNA','dna','style'])||'the selected primary Music DNA';
    const lens=buildStage292GenreAwareQualityGuidance(c);
    const lexical=buildStage293LexicalGuidance(c);
    const sections=[
      'MELODYDNA — COMPACT SONGWRITING CORE / ORDERED SONGWRITING PROMPT',
      '1. USER BRIEF: Follow the user brief and the user’s actual subject, language, facts, point of view, requested form and exclusions. Do not replace or override the user’s specific request with an automatic theme. Do not override the request. Honor the requested direction. '+(brief?'Requested creative direction: '+brief+'.':'If no topic is specified, choose a fresh, human-relevant idea without defaulting to familiar props or settings.'),
      '2. PRIMARY MUSIC DNA: '+dna+' is the primary Music DNA as the writing identity. Let it determine voice, register, emotional intensity, phrase density, cadence, repetition, section shape and delivery. Secondary styles are layers, not replacements. '+(lens?'PRIMARY MUSIC DNA — '+lens.replace('a small memorable motif','a compact motif, repetition, call-and-response'):'If no recognizable preset is available, preserve the selected DNA without inventing genre conventions.'),
      '3. LANGUAGE AND MEANING: Write directly in '+language+' with its own grammar, idiom, natural collocations, register, script and prosody. Use a simple, living, idiomatic voice and clear, believable language. Natural expression and semantic clarity outrank rhyme. Never distort meaning, grammar, word choice or natural sentence order to force an end rhyme; a natural unrhymed line is better. '+(/^(turkish|turkce|turkçe|turk|tr)$/i.test(language)?'TURKISH NATURALNESS: use contemporary idiomatic Turkish; avoid forced inversions, translation-sounding phrases, artificial suffix constructions and rhyme-driven syntax.':'LANGUAGE NATURALNESS: write directly in the selected language. Do not transfer Turkish or English language rules to another language. Never transfer Turkish or English rules.'),
      '4. DISTINCTIVE HUMAN IDEA: Originality comes from a distinctive human angle: what a person thinks, says, does, avoids, chooses, risks, admits or changes. Use a believable human angle when it serves the brief. Choose the most effective narrative entry point for THIS song; an event already in progress, a turning point, an exchange, a memory, a confession or a quiet moment. These are options, not a mandatory checklist. Do not force a twist or a plot. Do not manufacture drama, a profession-based premise or a mandatory plot.',
      '5. CONCRETE DETAILS AND MOTIF CONTROL: Objects, places, weather and sensory details are allowed, but none is required. Use a detail only when it reveals character, changes the situation, clarifies a relationship or carries necessary emotion. Avoid a decorative inventory, decorative inventories, quotas and surface-level prop swaps; do not satisfy a quota by adding props, and do not swap one familiar prop for another. Do not repeat the same underlying scene or motif across recent songs merely by changing its noun. Motif memory is a soft originality cue, never as a ban; use it as advisory guidance, not an absolute prohibition; keep a natural or story-essential detail. If a detail is irrelevant, prefer a human action, thought, dialogue or choice instead.',
      '6. SONG FORM AND HOOK: Shape sections for this song and this Music DNA, not a universal template. Give the chorus one song-specific central thought that is memorable and singable. Repetition should build meaning, emotion or groove. Let story-led songs progress naturally. Do not force every verse to introduce a new event; groove-led forms may develop through a compact motif, meaningful repetition, call-and-response or an emotional shift. Repetition should earn its place by building groove, meaning or emotion. A bridge and conventional verse-chorus plot are optional.',
      '7. PROSODY AND DELIVERY: Fit natural word stress, syllable density, breath, pauses, cadence and rhyme to the selected tempo, groove and vocal role. Keep phrases singable; do not sacrifice natural speech for technical neatness.',
      '8. RESTRAINED EDITORIAL CRAFT: Preserve strong lines and the narrator’s voice. Change only what genuinely needs fixing, using the smallest effective change. Do not polish away the narrator’s personality or flatten the primary Music DNA. Learn only high-level craft principles. Extract only high-level craft principles from successful examples, never their wording, distinctive metaphors, melody, characters or plot. Never copy or closely imitate successful lyrics.'
    ];
    if(lexical) sections.splice(3,0,'LANGUAGE-SPECIFIC VOCABULARY SUPPORT: '+lexical);
    if(automaticStoryMode===true) sections.push('AUTOMATIC STORY MODE: Treat the supplied Stage302/303 human-story concept as optional narrative grounding and optional grounding only. Preserve its meaningful people and situation when relevant, but do not let it impose a plot on a groove-led song or override the brief, language, Music DNA or naturalness.');
    else if(automaticStoryMode===false) sections.push('USER STORY MODE: Honor the user’s requested subject, people, facts and exclusions. Do not override the user’s request with an automatic theme or story concept. Do not override the request.');
    return sections.join('\n\n');
  }
"""
for p in paths:
 if not p.is_file(): raise SystemExit("Missing prompt mirror: "+str(p))
 s=p.read_text(encoding="utf-8")
 anchor="  function buildStage288CompletePromptSynthesis(context, automaticStoryMode) {"
 if anchor not in s: raise SystemExit("Stage288 builder anchor missing: "+str(p))
 if "function buildStage307OrderedPrompt(" not in s:
  s=s.replace(anchor,helper+"\n"+anchor,1)
 start=s.index(anchor)
 end=s.index("\n  root.buildStage288CompletePromptSynthesis =",start)
 replacement="""  function buildStage288CompletePromptSynthesis(context, automaticStoryMode) {
    return buildStage307OrderedPrompt(context, automaticStoryMode);
  }
"""
 s=s[:start]+replacement+s[end:]
 export="  root.buildStage288CompletePromptSynthesis = buildStage288CompletePromptSynthesis;"
 s=s.replace(export,export+"\n  root.buildStage307OrderedPrompt = buildStage307OrderedPrompt;",1)
 s=s.replace("includedSources: ['Stage292 compact core', 'one primary Music DNA lens', 'Stage306 evidence-led human-first songwriting layer']","includedSources: ['Stage307 ordered user brief', 'one primary Music DNA writing preset', 'language and meaning', 'human originality', 'semantic motif control', 'song form and prosody']")
 p.write_text(s,encoding="utf-8")
if len({p.read_bytes() for p in paths})!=1: raise SystemExit("Stage288 runtime mirrors diverged")
g=R/"android-wrapper/app/build.gradle.kts"; t=g.read_text(encoding="utf-8")
if 'versionCode = 149' not in t or 'versionName = "8.5.49"' not in t: raise SystemExit("Stage306 Gradle identity mismatch")
g.write_text(t.replace('versionCode = 149','versionCode = 150',1).replace('versionName = "8.5.49"','versionName = "8.5.50"',1),encoding="utf-8")
mps=[R/"BUILD_MANIFEST.json",R/"www/BUILD_MANIFEST.json",R/"android-wrapper/BUILD_MANIFEST.json",R/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",R/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",R/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
if not all(p.is_file() for p in mps): raise SystemExit("Missing synchronized manifest")
m=json.loads(mps[0].read_text(encoding="utf-8"))
if m.get("stage")!=306 or m.get("version")!="8.5.49": raise SystemExit("Stage306 manifest mismatch")
m["stage"]=307;m["version"]="8.5.50";m["phase_label"]="Ordered genre-aware Gemini songwriting presets"
m.setdefault("android",{}).update({"version_code":150,"version_name":"8.5.50","target_version_name":"8.5.50","configured_version_name":"8.5.50"})
m["stage307_ordered_prompt_presets"]={"ordered_prompt":True,"brief_first":True,"primary_music_dna_second":True,"language_semantics_before_rhyme":True,"human_angle_before_optional_detail":True,"semantic_motif_soft_cooldown":True,"genre_specific_song_form":True,"prosody_last":True,"single_generation_path":True,"additional_gemini_calls":0,"render_changed":False,"render_deployed":False}
for p in mps:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
pkg={"package_stage":307,"application_version":"8.5.50","android_version_code":150,"application_id":"com.songdna.studio","base_stage":306,"prompt_order":["user brief and exclusions","primary Music DNA writing preset","language and semantic clarity","distinctive human idea","optional causally relevant concrete detail and motif cooldown","genre-appropriate song form and hook","prosody and vocal delivery","restrained editorial craft"],"preserved":{"stage302_303_story_memory":True,"stage304_multilingual_editorial":True,"stage305_editorial_craft":True,"stage306_human_first_motif_policy":True,"single_lyrics_request":True,"styles_plus_lyrics":True,"low_score_delivery_gate":False,"automatic_full_song_rewrite":False,"additional_generation_api_calls":0,"render_changed":False,"render_deployed":False},"android":{"gradle":"8.9","sdk":35,"java":17}}
(R/"BUILD_PACKAGE_MANIFEST_STAGE307.json").write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for p in [R/"index.html",R/"www/index.html",R/"android-wrapper/app/src/main/assets/index.html",R/"android-wrapper/app/src/main/assets/www/index.html",R/"android-wrapper/app/src/main/assets-runtime/www/index.html"]:
 if not p.is_file(): raise SystemExit("Missing index mirror: "+str(p))
 p.write_text(p.read_text(encoding="utf-8").replace("8.5.49","8.5.50").replace("Stage306","Stage307").replace("Build 149","Build 150"),encoding="utf-8")
print("PASS Stage307 ordered Gemini prompt presets and synchronized release identity.")
