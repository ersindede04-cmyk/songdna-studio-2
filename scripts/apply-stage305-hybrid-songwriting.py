#!/usr/bin/env python3
"""Apply Stage305 hybrid songwriting guidance to a verified Stage304 source tree."""
from pathlib import Path
import json,sys

ROOT=Path(sys.argv[1]).resolve()
REL="stage288-complete-prompt-synthesis.js"
MIRRORS=[
 ROOT/REL,
 ROOT/"www"/REL,
 ROOT/"android-wrapper/app/src/main/assets"/REL,
 ROOT/"android-wrapper/app/src/main/assets/www"/REL,
 ROOT/"android-wrapper/app/src/main/assets-runtime/www"/REL,
]
CORE_OLD="""    'Meaning and natural speech come before rhyme. Keep strong lines and change only what genuinely needs fixing.'
  ].join(' ');"""
CORE_NEW="""    'Meaning and natural speech come before rhyme. Keep strong lines and change only what genuinely needs fixing.',
    'Use a simple, living, idiomatic voice. Prefer the clearest natural expression over ornate wording, unnecessary inversion, decorative metaphor or complicated syntax.',
    'Never distort meaning, grammar, word choice or natural sentence order to force an end rhyme. A natural unrhymed line is better than an awkward rhyming line.',
    'Do not make every line poetic. Let poetic intensity, metaphor density, sentence length and emotional pressure follow the selected primary Music DNA; natural language remains non-negotiable.',
    'Build the song as a song, not as prose divided into sections: give each section a clear musical and emotional purpose, protect breath and vocal phrasing, and make the chorus memorable and singable.',
    'Learn only transferable craft principles from successful songwriting references (clarity, emotional movement, economy, hook design and singability). Never copy or closely imitate their lyrics, distinctive metaphors, melodies, characters or plot.'
  ].join(' ');"""
if not any(p.is_file() for p in MIRRORS): raise SystemExit("Stage288 prompt composer not found")
for p in MIRRORS:
 if not p.exists(): continue
 s=p.read_text(encoding="utf-8")
 if "function buildStage305HybridGuidance(" not in s:
  if CORE_OLD not in s: raise SystemExit("Stage292 compact core anchor missing in "+str(p))
  s=s.replace(CORE_OLD,CORE_NEW,1)
  anchor="""  function buildStage288CompletePromptSynthesis(context, automaticStoryMode) {
    const c = context && typeof context === 'object' ? context : {};
    const lens = buildStage292GenreAwareQualityGuidance(c);"""
  replacement="""  function buildStage305HybridGuidance(context, automaticStoryMode) {
    const c = context && typeof context === 'object' ? context : {};
    const language = normalize(c.language || c.languageLabel || c.selectedLanguage || '');
    const turkish = /^(turkish|turkce|turkçe|turk|tr)$/.test(language);
    const lines = [
      'STAGE305 HYBRID PROFESSIONAL SONGWRITING LAYER:',
      'Start from the user brief and the Stage302/303 human-story concept when present. Preserve the selected characters, relationship, event, conflict, narrator, choice and consequence; do not replace the story with a generic template.',
      'Choose the most effective narrative entry point for THIS song: an event already in progress, a turning point, a meeting or exchange, a memory leading to the present, a confession or a quiet scene before change. These are options, not a mandatory checklist. Do not force a twist or a plot merely to appear original.',
      'Before drafting, make the causal spine understandable: who is involved, what changed, why it happened, what the narrator wants or chooses, and what consequence follows. Keep only details that reveal character, move the event, clarify a decision or carry necessary emotion.',
      'Each verse must add a new action, fact, decision, perspective or emotional consequence. Rewording the same feeling is not story progression. The bridge is optional and must add a meaningful shift; the final section should earn its emotional resolution.',
      'Give the chorus one song-specific central thought that can be remembered and sung naturally. Repetition should strengthen the hook, not compensate for missing development.',
      'Edit like a restrained professional editor: preserve strong natural lines; repair only real weaknesses; use the smallest effective change. Do not polish away the narrator voice or flatten the primary Music DNA.',
      'No reference-song wording, distinctive metaphor, melody, character or plot is to be reused. Extract only high-level craft principles and create original expression.'
    ];
    if (turkish) lines.push('TURKISH NATURALNESS: use contemporary, idiomatic, fluent Turkish; choose the word a real Turkish speaker would naturally use in this context. Avoid forced inversions, translation-sounding collocations, artificial suffix constructions and rhyme-driven syntax. Do not sacrifice meaning or everyday naturalness for rhyme.');
    else lines.push('LANGUAGE NATURALNESS: write directly in the selected language and follow that language’s own grammar, idiom, register, collocations, script and prosody. Never transfer Turkish or English rules to another language; when uncertain, prefer clear natural phrasing over invented idiom.');
    if (automaticStoryMode === true) lines.push('AUTOMATIC STORY MODE: use the supplied automatic story concept as the narrative foundation, but treat it as creative guidance rather than permission to weaken language, story logic, chorus quality or Music DNA.');
    else if (automaticStoryMode === false) lines.push('USER STORY MODE: honor the user’s requested subject, characters, facts and exclusions. Do not override the request with an automatic theme or story concept.');
    return lines.join(' ');
  }

  function buildStage288CompletePromptSynthesis(context, automaticStoryMode) {
    const c = context && typeof context === 'object' ? context : {};
    const lens = buildStage292GenreAwareQualityGuidance(c);"""
  if anchor not in s: raise SystemExit("Stage288 synthesis function anchor missing in "+str(p))
  s=s.replace(anchor,replacement,1)
  oldret="""    const lexical = buildStage293LexicalGuidance(c);
    return lexical ? base + '\\n\\n' + lexical : base;"""
  newret="""    const lexical = buildStage293LexicalGuidance(c);
    const hybrid = buildStage305HybridGuidance(c, automaticStoryMode);
    return [base, lexical, hybrid].filter(Boolean).join('\\n\\n');"""
  if oldret not in s: raise SystemExit("Stage288 return anchor missing in "+str(p))
  s=s.replace(oldret,newret,1)
  s=s.replace("  root.buildStage288CompletePromptSynthesis = buildStage288CompletePromptSynthesis;","  root.buildStage288CompletePromptSynthesis = buildStage288CompletePromptSynthesis;\n  root.buildStage305HybridGuidance = buildStage305HybridGuidance;",1)
  s=s.replace("    includedSources: ['Stage292 compact core', 'one primary Music DNA lens']","    includedSources: ['Stage292 compact core', 'one primary Music DNA lens', 'Stage305 hybrid professional songwriting layer']",1)
  p.write_text(s,encoding="utf-8")
contents=[p.read_bytes() for p in MIRRORS if p.is_file()]
if len(contents)<2 or any(x!=contents[0] for x in contents[1:]): raise SystemExit("Stage288 runtime mirrors are missing or divergent")
# Update the release identity and all synchronized manifests.
gradle=ROOT/"android-wrapper/app/build.gradle.kts"
g=gradle.read_text(encoding="utf-8")
if 'versionCode = 147' not in g or 'versionName = "8.5.47"' not in g: raise SystemExit("Stage304 Gradle identity missing")
gradle.write_text(g.replace('versionCode = 147','versionCode = 148',1).replace('versionName = "8.5.47"','versionName = "8.5.48"',1),encoding="utf-8")
manifest_paths=[ROOT/"BUILD_MANIFEST.json",ROOT/"www/BUILD_MANIFEST.json",ROOT/"android-wrapper/BUILD_MANIFEST.json",ROOT/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",ROOT/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",ROOT/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
if not all(p.is_file() for p in manifest_paths): raise SystemExit("One or more Stage304 build manifests are missing")
base=json.loads(manifest_paths[0].read_text(encoding="utf-8"))
if base.get("stage")!=304 or base.get("version")!="8.5.47" or base.get("android",{}).get("version_code")!=147: raise SystemExit("Stage304 manifest identity mismatch")
base["stage"]=305;base["version"]="8.5.48";base["phase_label"]="Hybrid professional songwriting: Stage270 craft + Stage302/303 story + Stage304 multilingual editorial"
base["android"].update({"version_code":148,"version_name":"8.5.48","target_version_name":"8.5.48","configured_version_name":"8.5.48"})
base["stage305_hybrid_songwriting"]={"stage270_naturalness_and_meaning_first":True,"simplicity_and_no_forced_rhyme":True,"story_entry_point_selection":True,"preserve_stage302_303_story_diversity":True,"preserve_stage304_multilingual_profiles":True,"preserve_primary_music_dna":True,"no_low_score_generation_gate":True,"automatic_full_song_rewrite":False,"additional_generation_api_calls":0,"reference_lyric_copying":False}
for p in manifest_paths: p.write_text(json.dumps(base,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
package={"package_stage":305,"application_version":"8.5.48","android_version_code":148,"application_id":"com.songdna.studio","base_stage":304,"hybrid_policy":{"natural_language_before_rhyme":True,"forced_rhyme":False,"unnecessary_ornament":False,"preserve_strong_lines":True,"select_story_entry_point":True,"verse_semantic_progression":True,"song_specific_memorable_hook":True,"genre_specific_poetic_intensity":True,"reference_copying":False},"preserved":{"stage302_303_story_diversity":True,"stage304_multilingual_editorial":True,"primary_music_dna":True,"low_score_delivery_gate":False,"automatic_full_song_rewrite":False,"user_selected_section_editing":True,"additional_gemini_calls":0,"render_changed":False,"render_deployed":False},"android":{"gradle":"8.9","sdk":35,"java":17}}
(ROOT/"BUILD_PACKAGE_MANIFEST_STAGE305.json").write_text(json.dumps(package,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
# Keep UI mirrors and release labels aligned.
index_paths=[ROOT/"index.html",ROOT/"www/index.html",ROOT/"android-wrapper/app/src/main/assets/index.html",ROOT/"android-wrapper/app/src/main/assets/www/index.html",ROOT/"android-wrapper/app/src/main/assets-runtime/www/index.html"]
for p in index_paths:
 if not p.is_file(): raise SystemExit("Missing index mirror: "+str(p))
 s=p.read_text(encoding="utf-8")
 s=s.replace("8.5.47","8.5.48").replace("Stage304","Stage305").replace("Build 147","Build 148")
 p.write_text(s,encoding="utf-8")
print("PASS Stage305 hybrid songwriting overlay; compact prompt, genre lens, multilingual naturalness, manifests and runtime mirrors updated.")
