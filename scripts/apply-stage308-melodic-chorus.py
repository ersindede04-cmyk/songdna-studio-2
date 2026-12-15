#!/usr/bin/env python3
"""Apply Stage308's conditional melodic-chorus editorial layer to verified Stage307 source."""
from pathlib import Path
import json,sys

R=Path(sys.argv[1]).resolve()
REL="stage288-complete-prompt-synthesis.js"
PATHS=[
    R/REL,
    R/"www"/REL,
    R/"android-wrapper/app/src/main/assets"/REL,
    R/"android-wrapper/app/src/main/assets/www"/REL,
    R/"android-wrapper/app/src/main/assets-runtime/www"/REL,
]
HELPER=r"""
  const buildStage307Prompt = buildStage288CompletePromptSynthesis;

  function buildStage308MelodicChorusGuidance(context) {
    const c = context && typeof context === 'object' && !Array.isArray(context) ? context : {};
    const primary = ['primaryMusicDna', 'musicDNA', 'dna', 'style']
      .map(key => c[key])
      .find(value => typeof value === 'string' && value.trim()) || '';
    const kind = typeof root.classifyStage292PrimaryMusicDna === 'function'
      ? root.classifyStage292PrimaryMusicDna(primary) : null;
    const normalized = String(primary).toLocaleLowerCase('en-US');
    const melodicRap = kind === 'rap' && /melodic|r\s*&?\s*b|rnb|cloud rap/.test(normalized);
    const applies = ['melodicTrap', 'melodic', 'pop', 'arabesk', 'arabeskRap'].includes(kind) || melodicRap;
    if (!applies) return '';

    const voice = kind === 'rap'
      ? 'For Melodic Rap / Hip-Hop / R&B, keep the verse conversational and rhythmically alive; let the chorus open into a clearly more melodic, emotionally focused phrase without changing the narrator into a different character.'
      : kind === 'pop'
        ? 'For Pop, make the refrain immediately understandable and easy to remember while keeping its central thought specific to this song; accessible must not mean generic.'
        : kind === 'arabesk' || kind === 'arabeskRap'
          ? 'For Arabesk / Arabesk Rap, allow emotional intensity and expressive melodic language, but anchor it in a particular human conflict; do not stack familiar pain, fate, tears or darkness phrases.'
          : 'For Melodic Trap / Emotional Trap / Cloud Rap, allow the conversational verse to open into selective melodic imagery and a resonant refrain; do not turn the chorus into a generic heartbreak slogan.';

    return [
      '6A. MELODIC CHORUS EDITORIAL — CONDITIONAL PRIMARY-DNA LAYER',
      'Find the chorus’s emotional centre before choosing rhyme: what does this narrator most deeply feel, want, realise, contradict or decide in THIS song? Turn that centre into one fresh, song-specific, memorable and singable hook. It must grow from this song’s actual story and voice, not from a reusable slogan. When a title exists and naturally carries the central thought, connect it to the hook or recurring anchor; never force the title into an awkward line.',
      'Let the language become artful through precision, emotional contrast and a selective image or metaphor when it clarifies the meaning. Do not decorate every line, pile up unrelated metaphors or make the thought obscure merely to sound poetic. Keep the words idiomatic in the selected language.',
      'Rhyme is optional craft, never a requirement: do not force end-rhyme pairs, a fixed rhyme scheme or a rhyme quota. Meaning, natural grammar, idiom, emotional truth and natural word stress outrank rhyme. Use assonance, internal rhyme, consonance or repeated sounds only when they arise naturally. If a rhyme requires an unnatural word, inversion, suffix or meaning change, discard the rhyme and write the honest line.',
      'Give the chorus a recognisable lyrical anchor. Repetition may strengthen memory, but each surrounding line must deepen, turn or sharpen the central thought rather than paraphrase it. Avoid generic motivational statements, stock heartbreak phrases and empty abstract-word lists.',
      'Shape the refrain for singing: natural stress, breath, vowel flow, phrase length and cadence must suit the selected language, tempo, groove and vocal role. Do not impose identical syllable counts or line lengths when they damage natural expression.',
      'Before finishing, check every chorus line for clear meaning in context, natural language, a distinct emotional function and singability. Remove rhyme-only words, forced inversions, filler and lines that could be pasted unchanged into almost any other song.',
      voice
    ].join(' ');
  }

  function buildStage308OrderedPrompt(context, automaticStoryMode) {
    const base = buildStage307Prompt(context, automaticStoryMode);
    const guidance = buildStage308MelodicChorusGuidance(context);
    if (!guidance) return base;
    const anchor = '7. PROSODY AND DELIVERY:';
    if (!base.includes(anchor)) throw new Error('Stage307 prosody insertion anchor missing');
    return base.replace(anchor, guidance + '\n\n' + anchor);
  }
"""
for p in PATHS:
    if not p.is_file():
        raise SystemExit("Missing prompt mirror: "+str(p))
    s=p.read_text(encoding="utf-8")
    if "function buildStage308MelodicChorusGuidance(" in s:
        raise SystemExit("Stage308 helper already exists: "+str(p))
    marker="  root.buildStage288CompletePromptSynthesis = buildStage288CompletePromptSynthesis;"
    if marker not in s:
        raise SystemExit("Stage307 export marker missing: "+str(p))
    replacement=HELPER+"\n"+ "  root.buildStage288CompletePromptSynthesis = buildStage308OrderedPrompt;\n" + "  root.buildStage308MelodicChorusGuidance = buildStage308MelodicChorusGuidance;\n" + "  root.MelodyDNAStage308 = { buildMelodicChorusGuidance: buildStage308MelodicChorusGuidance };"
    s=s.replace(marker,replacement,1)
    s=s.replace(
        "  root.buildStage285BestGenreGuidance = buildStage288CompletePromptSynthesis;",
        "  root.buildStage285BestGenreGuidance = buildStage308OrderedPrompt;",
        1
    )
    s=s.replace(
        "buildCompletePromptSynthesis: buildStage288CompletePromptSynthesis,",
        "buildCompletePromptSynthesis: buildStage308OrderedPrompt,",
        1
    )
    p.write_text(s,encoding="utf-8")

if len({p.read_bytes() for p in PATHS}) != 1:
    raise SystemExit("Stage308 runtime prompt mirrors diverged")

gradle=R/"android-wrapper/app/build.gradle.kts"
g=gradle.read_text(encoding="utf-8")
if 'versionCode = 150' not in g or 'versionName = "8.5.50"' not in g:
    raise SystemExit("Stage307 Gradle identity mismatch")
g=g.replace('versionCode = 150','versionCode = 151',1).replace('versionName = "8.5.50"','versionName = "8.5.51"',1)
gradle.write_text(g,encoding="utf-8")

manifests=[
    R/"BUILD_MANIFEST.json",R/"www/BUILD_MANIFEST.json",R/"android-wrapper/BUILD_MANIFEST.json",
    R/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",
    R/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",
    R/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json",
]
if not all(p.is_file() for p in manifests):
    raise SystemExit("Missing synchronized BUILD_MANIFEST mirror")
manifest=json.loads(manifests[0].read_text(encoding="utf-8"))
if manifest.get("stage") != 307 or manifest.get("version") != "8.5.50":
    raise SystemExit("Stage307 manifest identity mismatch")
manifest["stage"]=308
manifest["version"]="8.5.51"
manifest["phase_label"]="Conditional melodic chorus editorial system"
manifest.setdefault("android",{}).update({
    "version_code":151,"version_name":"8.5.51",
    "target_version_name":"8.5.51","configured_version_name":"8.5.51"
})
manifest["stage308_melodic_chorus_editorial"]={
    "conditional_primary_dna_layer":True,
    "profiles":["melodicTrap","emotionalTrap","cloudRap","melodicRapRnb","pop","arabesk","arabeskRap"],
    "artistic_expression_without_forced_rhyme":True,
    "meaning_and_natural_language_before_rhyme":True,
    "song_specific_hook":True,
    "meaningful_repetition":True,
    "language_specific_prosody":True,
    "additional_gemini_calls":0,
    "generation_gate":False,
    "automatic_full_song_rewrite":False,
    "render_changed":False,
    "render_deployed":False
}
for p in manifests:
    p.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

pkg={
 "package_stage":308,"application_version":"8.5.51","android_version_code":151,
 "application_id":"com.songdna.studio","base_stage":307,
 "prompt_change":"Conditional melodic chorus editorial inserted between form/hook and prosody",
 "melodic_profiles":["Melodic Trap","Emotional Trap","Cloud Rap","Melodic Rap / Hip-Hop / R&B","Pop","Arabesk","Arabesk Rap"],
 "preserved":{
   "stage307_ordered_prompt":True,"stage302_303_story_memory":True,
   "stage304_multilingual_editorial":True,"single_lyrics_request":True,
   "styles_plus_lyrics":True,"primary_music_dna_authoritative":True,
   "forced_rhyme":False,"fixed_syllable_quota":False,
   "low_score_generation_gate":False,"low_score_delivery_gate":False,"generationOrDeliveryGate":False,"generation_or_delivery_gate":False,"automatic_full_song_rewrite":False,
   "additional_generation_api_calls":0,"render_changed":False,"render_deployed":False
 },
 "android":{"gradle":"8.9","sdk":35,"java":17}
}
(R/"BUILD_PACKAGE_MANIFEST_STAGE308.json").write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

for p in [
 R/"index.html",R/"www/index.html",R/"android-wrapper/app/src/main/assets/index.html",
 R/"android-wrapper/app/src/main/assets/www/index.html",
 R/"android-wrapper/app/src/main/assets-runtime/www/index.html"
]:
    if not p.is_file(): raise SystemExit("Missing index mirror: "+str(p))
    s=p.read_text(encoding="utf-8").replace("8.5.50","8.5.51").replace("Stage307","Stage308").replace("Build 150","Build 151")
    p.write_text(s,encoding="utf-8")

print("PASS Stage308 conditional melodic chorus editorial and synchronized identity.")
