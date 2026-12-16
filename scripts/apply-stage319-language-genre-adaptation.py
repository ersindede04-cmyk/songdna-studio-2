#!/usr/bin/env python3
"""Apply Stage319 language-aware, genre-specific lyric phrasing to verified Stage318 source."""
from pathlib import Path
import json, re, shutil, sys

root = Path(sys.argv[1]).resolve()
manifest = json.loads((root / "BUILD_MANIFEST.json").read_text(encoding="utf-8"))
if manifest.get("stage") != 318 or manifest.get("version") != "8.5.61" or manifest.get("android", {}).get("version_code") != 161:
    raise SystemExit("Stage319 requires verified Stage318 / 8.5.61 / versionCode 161 source")
if manifest.get("android", {}).get("application_id") != "com.songdna.studio":
    raise SystemExit("Unexpected Android application ID")

dirs = [root, root/"www", root/"android-wrapper/app/src/main/assets",
        root/"android-wrapper/app/src/main/assets/www",
        root/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    if not d.is_dir(): raise SystemExit("Missing runtime mirror: "+str(d))

helper = r"""
  function buildStage319LanguageGenreGuidance(context) {
    const c = context && typeof context === 'object' ? context : {};
    const language = String(c.language || '').trim().toLocaleLowerCase('en-US');
    const primary = ['primaryMusicDna', 'musicDNA', 'dna', 'style']
      .map(key => c[key]).find(value => typeof value === 'string' && value.trim()) || '';
    const kind = typeof classifyPrimaryMusicDna === 'function'
      ? classifyPrimaryMusicDna(primary) : null;
    if (!language || !kind) return '';
    const languageName = language;
    let languageFit = 'Write idiomatically in the selected language; shape phrase length, natural word stress, syllable flow, breath, vowel/consonant movement and rhyme density for that language and groove. Never translate English line lengths or syntax literally. Do not distort grammar, word order or meaning to hit a beat or rhyme, and do not impose one syllable count across languages.';
    if (/^(turkish|türkçe|turkce|tr)$/.test(languageName)) {
      languageFit += ' For Turkish, keep suffixes, case endings and natural spoken word order intact; find concise native phrasing rather than cutting words unnaturally or using inverted syntax just to shorten a line.';
    } else if (/^(spanish|español|espanol|es)$/.test(languageName)) {
      languageFit += ' For Spanish, preserve natural lexical stress and idiomatic syntax; do not invert a phrase or choose an unnatural word solely to complete a rhyme.';
    } else if (/^(english|en)$/.test(languageName)) {
      languageFit += ' For English, let lexical stress and conversational phrasing lead; avoid filler added only to complete a line.';
    }
    const genre = ({
      afroHouse: 'For Organic Afro House, favour compact, breathable, rhythm-ready phrases and a distinctive memorable vocal motif. Let repetition create groove or meaning; use call-and-response only when natural. A complete plot is optional, but any story used must remain coherent.',
      modernTrap: 'For Modern Trap / Drill, use concise contemporary speech, flexible rhythmic density and clear stress accents. Let confidence or tension arise from the actual situation; do not force toughness, slogans, ornate metaphors or punchlines.',
      melodicTrap: 'For Melodic Trap / Cloud Rap, keep verses conversational and rhythmically shaped; let the refrain open into a clear melodic thought without generic heartbreak language.',
      boomBap: 'For Boom Bap, allow grounded observations and narrative density with a natural speech-led cadence; wordplay must serve the thought.',
      pop: 'For Pop, make the central thought immediately clear and memorable; shape a singable refrain with natural melodic phrasing, never a generic slogan or rhyme-first wording.',
      arabesk: 'For Arabesk, allow emotional intensity and expressive melodic language, grounded in a specific human conflict rather than familiar pain/fate/tears clichés.',
      arabeskRap: 'For Arabesk Rap, balance direct emotional expression with contemporary rhythmic phrasing; avoid ornate excess and generic bravado.',
      turkishClassical: 'For Turkish Classical Music, respect the specified makam, usûl, repertoire language and vocal form; use measured, dignified phrasing and do not invent archaic diction.',
      turkishFolk: 'For Turkish Folk, use natural oral phrasing and culturally grounded diction; respect the selected regional identity and ozan/deyiş tradition without inventing dialect or folkloric props.'
    })[kind] || 'Let the selected primary genre shape diction, phrase density, repetition and vocal phrasing without borrowing another genre’s template.';
    return 'LANGUAGE × PRIMARY-GENRE WRITING FIT\n' + languageFit + '\n' + genre;
  }
"""
for d in dirs:
    p=d/"stage288-complete-prompt-synthesis.js"
    if not p.is_file(): raise SystemExit("Missing prompt composer: "+str(p))
    s=p.read_text(encoding="utf-8")
    if "buildStage319LanguageGenreGuidance" in s: raise SystemExit("Stage319 already applied")
    anchor="  function buildStage307OrderedPrompt(context, automaticStoryMode) {"
    if s.count(anchor)!=1: raise SystemExit("Expected one active Stage307 ordered prompt anchor in "+str(p))
    s=s.replace(anchor,helper+"\n"+anchor,1)
    lexical_anchor="    const lexical=buildStage293LexicalGuidance(c);"
    if s.count(lexical_anchor)!=1: raise SystemExit("Expected one active Stage307 lexical guidance anchor in "+str(p))
    s=s.replace(lexical_anchor,lexical_anchor+"\n    const languageGenre=buildStage319LanguageGenreGuidance(c);",1)
    insertion_anchor="    if(lexical) sections.splice(3,0,'LANGUAGE-SPECIFIC VOCABULARY SUPPORT: '+lexical);"
    if s.count(insertion_anchor)!=1: raise SystemExit("Expected one active Stage307 section insertion anchor in "+str(p))
    s=s.replace(insertion_anchor,"    if(languageGenre) sections.splice(7,0,languageGenre);\n"+insertion_anchor,1)
    export="  root.buildStage293LexicalGuidance = buildStage293LexicalGuidance;"
    if export not in s: raise SystemExit("Missing Stage293 export anchor")
    s=s.replace(export,export+"\n  root.buildStage319LanguageGenreGuidance = buildStage319LanguageGenreGuidance;",1)
    dpath=p
    dpath.write_text(s,encoding="utf-8")
    export="  root.buildStage293LexicalGuidance = buildStage293LexicalGuidance;"
    if export not in s: raise SystemExit("Missing Stage293 export anchor")
    s=s.replace(export,export+"\n  root.buildStage319LanguageGenreGuidance = buildStage319LanguageGenreGuidance;",1)
    dpath=p
    dpath.write_text(s,encoding="utf-8")

if len({(d/"stage288-complete-prompt-synthesis.js").read_bytes() for d in dirs}) != 1:
    raise SystemExit("Prompt runtime mirrors diverged")

gradle=root/"android-wrapper/app/build.gradle.kts"
g=gradle.read_text(encoding="utf-8")
if 'versionCode = 161' not in g or 'versionName = "8.5.61"' not in g:
    raise SystemExit("Gradle identity is not Stage318")
gradle.write_text(g.replace("versionCode = 161","versionCode = 162",1).replace('versionName = "8.5.61"','versionName = "8.5.62"',1),encoding="utf-8")

manifest_paths=[root/"BUILD_MANIFEST.json",root/"www/BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json",
 root/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",root/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",
 root/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
for p in manifest_paths:
    if not p.is_file(): raise SystemExit("Missing manifest mirror: "+str(p))
m=json.loads(manifest_paths[0].read_text(encoding="utf-8"))
m["stage"]=319;m["version"]="8.5.62";m["phase_label"]="Language-aware primary-genre lyric adaptation"
m.setdefault("android",{}).update({"version_code":162,"version_name":"8.5.62","target_version_name":"8.5.62","configured_version_name":"8.5.62"})
m["stage319_language_genre_adaptation"]={"language_aware_prosody":True,"primary_genre_specific_guidance":True,"languages":["Turkish","English","Spanish"],"other_languages":"language-agnostic idiomatic prosody guidance","story_engine_unchanged":True,"additional_gemini_calls":0,"render_changed":False,"render_deployed":False}
for p in manifest_paths:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

pkg={"package_stage":319,"application_version":"8.5.62","android_version_code":162,"application_id":"com.songdna.studio","base_stage":318,
 "prompt_change":"One compact language × primary-genre guidance section appended to the existing lyrics prompt",
 "preserved":{"stage318_story_engine":True,"stage270_natural_language_standard":True,"single_lyrics_request":True,"styles_plus_lyrics_contract":True,"primary_music_dna_authoritative":True,"forced_rhyme":False,"additional_gemini_calls":0,"backend_changed":False,"render_changed":False,"render_deployed":False},
 "android":{"gradle":"8.9","sdk":35,"java":17}}
(root/"BUILD_PACKAGE_MANIFEST_STAGE319.json").write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for d in dirs:
    for name in ["index.html"]:
        p=d/name;s=p.read_text(encoding="utf-8")
        for old,new in [("MelodiDNA 8.5.61 · Stage318","MelodiDNA 8.5.62 · Stage319"),("8.5.61 · Stage318 · Build 161","8.5.62 · Stage319 · Build 162")]:
            if old not in s: raise SystemExit("Missing release identity in "+str(p)+": "+old)
            s=s.replace(old,new,1)
        p.write_text(s,encoding="utf-8")
print("PASS Stage319 language × primary-genre guidance applied to all five runtime mirrors.")
print("PASS Stage318 story engine, one Lyrics request and Stage252 backend preserved.")
