#!/usr/bin/env python3
"""Stage321: single-owner Lyrics prompt and story-memory cleanup."""
from pathlib import Path
import json, re, shutil, sys

root=Path(sys.argv[1]).resolve()
m=json.loads((root/"BUILD_MANIFEST.json").read_text())
if (m.get("stage"),m.get("version"),m.get("android",{}).get("version_code")) != (320,"8.5.63",163):
    raise SystemExit("Expected exact Stage320 source")
dirs=[root,root/"www",root/"android-wrapper/app/src/main/assets",
      root/"android-wrapper/app/src/main/assets/www",
      root/"android-wrapper/app/src/main/assets-runtime/www"]
if not all(d.is_dir() for d in dirs): raise SystemExit("Runtime mirror missing")

p=root/"stage287-compact-human-songwriting.js"; s=p.read_text()
s,n=re.subn(r"      adlibChoice: cap\(c\.adlib, 80\),\n      selectedInstruments:.*?\n      userRequest:",
"""      adlibChoice: cap(c.adlib, 80),
      adlibPlacement: cap(c.adlibPlacement, 100),
      adlibArrangement: cap(c.adlibArrangementMode, 80),
      vocalTexture: cap(c.vocalTexture, 80),
      emotion: cap(c.emotionProfile && c.emotionProfile.label || c.emotion, 80),
      userRequest:""",s,count=1,flags=re.S)
if n!=1: raise SystemExit("Stage287 lyric/production boundary missing")
s,n=re.subn(r"      profiles: \{\n        primaryLyrics:.*?\n      \}\n    \};",
            "      vocalPerformance: profileText(c.vocalProfile, 450)\n    };",s,count=1,flags=re.S)
if n!=1 or "selectedInstruments: cap(c.selectedInstruments" in s: raise SystemExit("Stage287 profile cleanup failed")
p.write_text(s)

p=root/"stage288-complete-prompt-synthesis.js"; s=p.read_text()
start=s.index("  function buildStage319LanguageGenreGuidance(context) {")
end=s.index("\n  function buildStage307OrderedPrompt",start)
s=s[:start]+"""  function buildStage319LanguageGenreGuidance(context) {
    const language = String(context && context.language || '').trim().toLocaleLowerCase('en-US');
    if (/^(turkish|türkçe|turkce|tr)$/.test(language)) {
      return 'LANGUAGE-SPECIFIC PROSODY: Preserve Turkish suffix harmony, case endings, natural spoken word order and lexical stress. Never create a rhyme by distorting a suffix or inverting a sentence.';
    }
    if (/^(spanish|español|espanol|es)$/.test(language)) {
      return 'LANGUAGE-SPECIFIC PROSODY: Preserve Spanish agreement, idiomatic word order and lexical stress. Do not invert a phrase or choose an unnatural word only to complete a rhyme.';
    }
    if (/^(english|en)$/.test(language)) {
      return 'LANGUAGE-SPECIFIC PROSODY: Let English lexical stress and natural conversational phrasing lead; use contractions only when they fit the narrator and style.';
    }
    return '';
  }
""" + s[end:]
s=s.replace("    const brief=first(['userStoryRequest','theme','songTheme','creativeTopic','storyEvent','currentTopic','broadTheme']);\n","",1)
anchor="    const languageGenre=buildStage319LanguageGenreGuidance(c);\n"
seed=anchor+"""    const selectedStory=c.editorialStory&&typeof c.editorialStory==='object'?c.editorialStory:{};
    const blueprint=selectedStory.storyBlueprint&&typeof selectedStory.storyBlueprint==='object'?selectedStory.storyBlueprint:{};
    const storySeed=!c.userStoryRequest&&!selectedStory.custom&&blueprint.premise?{
      premise:String(blueprint.premise).slice(0,220),
      area:String(selectedStory.area||blueprint.area||'').slice(0,90),
      narrativeMode:String(blueprint.narrativeMode||'').slice(0,80),
      emotionalRegister:String(blueprint.emotionalRegister||'').slice(0,70)
    }:null;
"""
if anchor not in s: raise SystemExit("Stage288 story seed insertion point missing")
s=s.replace(anchor,seed,1)
old="      '2. COHERENT STORY BEFORE LYRICS: For an open brief, use the DOMINANT COHERENT STORY PREMISE supplied below as one connected human situation. Before writing, silently establish one protagonist or clear relationship, what they want, the specific event that changes the situation, the real obstacle, the action or choice, and the consequence. Every link must cause or meaningfully affect the next. Do not combine unrelated random prompts into a plot, and do not use a familiar relationship-breakup arc by default. For a user-provided brief, preserve its premise and build only coherent connective events. Do not show the plan; write the song in this same response.',"
new="      '2. COHERENT STORY BEFORE LYRICS: '+(storySeed?'DOMINANT STORY SEED (creative input, not a checklist): '+JSON.stringify(storySeed)+'. ':'No automatic story seed was selected. ')+'Use one connected human situation. Before writing, silently establish what the person wants, what changes the situation, the real obstacle, the consequential action or choice, and what follows. Keep cause and effect believable. Do not combine unrelated random prompts or default to a familiar relationship-breakup arc. For a user-provided brief, preserve its premise and build only coherent connective events. Do not show a plan; write the song in this same response.',"
if old not in s: raise SystemExit("Stage288 story section not found")
s=s.replace(old,new,1).replace("MELODYDNA — STAGE320 COHERENT SONGWRITING EDITORIAL","MELODYDNA — STAGE321 SINGLE-OWNER SONGWRITING EDITORIAL",1)
start=s.index("  function buildStage308MelodicChorusGuidance(context) {")
end=s.index("\n  function buildStage308OrderedPrompt",start)
s=s[:start]+"""  function buildStage308MelodicChorusGuidance(context) {
    const c = context && typeof context === 'object' && !Array.isArray(context) ? context : {};
    if (buildStage285BestGenreGuidance(c)) return '';
    const primary = ['primaryMusicDna', 'musicDNA', 'dna', 'style']
      .map(key => c[key]).find(value => typeof value === 'string' && value.trim()) || '';
    const kind = classifyPrimaryMusicDna(primary);
    if (!['melodicTrap','melodic','pop','arabesk','arabeskRap','rap'].includes(kind)) return '';
    if (kind === 'rap') return 'MELODIC DELIVERY CONTRAST: Keep the verse conversational and rhythmically alive; let the refrain open into a clearer melodic phrase while preserving the same narrator and emotional point.';
    if (kind === 'pop') return 'MELODIC DELIVERY CONTRAST: Keep the verse focused and let the refrain open naturally in melodic range and emotional clarity; retain the song-specific central thought.';
    if (kind === 'arabesk' || kind === 'arabeskRap') return 'MELODIC DELIVERY CONTRAST: Let the refrain carry greater melodic and emotional intensity, grounded in the same specific human conflict rather than generic pain language.';
    return 'MELODIC DELIVERY CONTRAST: Keep verses conversational and let the refrain open into a more melodic phrase without changing the narrator, story or selected primary identity.';
  }
""" + s[end:]
p.write_text(s)

p=root/"app.js"; s=p.read_text()
start=s.index("currentContext.storyDiversityGuidance=[globalThis.MelodyDnaOriginalStoryMemory")
end=s.index(".slice(0,1200);",start)+len(".slice(0,1200);")
s=s[:start]+"""const originalHistory=globalThis.MelodyDnaOriginalStoryMemory?.read?.()||[];const editorialHistory=globalThis.MelodyDnaEditorialStoryEngine?.read?.().items||[];const recentOriginal=originalHistory.slice(-3).map(x=>({brief:String(x.brief||x.theme||x.topic||'').slice(0,90),event:String(x.mainEvent||'').slice(0,70),ending:String(x.ending||'').slice(0,55),motifs:(x.motifs||[]).slice(0,2)}));const recentEditorial=editorialHistory.slice(-3).map(x=>({premise:String(x.storyBlueprint?.premise||x.axes?.mechanism||'').slice(0,150),opening:String(x.lyricOpening||'').slice(0,90)}));const motifCounts={};for(const item of originalHistory.slice(-24))for(const motif of item.motifs||[])motifCounts[motif]=(motifCounts[motif]||0)+1;currentContext.storyDiversityGuidance=JSON.stringify({recentOriginalStories:recentOriginal,recentPlannedPremises:recentEditorial,repeatedMotifFamilies:Object.entries(motifCounts).filter(([,count])=>count>=2).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([motif,count])=>({motif,count}))}).slice(0,900);""" + s[end:]
p.write_text(s)

for d in dirs[1:]:
    for name in ["app.js","stage287-compact-human-songwriting.js","stage288-complete-prompt-synthesis.js"]:
        shutil.copy2(root/name,d/name)

gpath=root/"android-wrapper/app/build.gradle.kts"; g=gpath.read_text()
if "versionCode = 163" not in g or 'versionName = "8.5.63"' not in g: raise SystemExit("Gradle Stage320 identity missing")
gpath.write_text(g.replace("versionCode = 163","versionCode = 164",1).replace('versionName = "8.5.63"','versionName = "8.5.64"',1))

mpaths=[root/"BUILD_MANIFEST.json",root/"www/BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json",
 root/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",root/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",
 root/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
m=json.loads(mpaths[0].read_text()); m.update(stage=321,version="8.5.64",phase_label="Single-owner songwriting prompts and coherent story seed integration")
m.setdefault("android",{}).update(version_code=164,version_name="8.5.64",target_version_name="8.5.64",configured_version_name="8.5.64")
m["render_target"]="Stage321 client-side prompt ownership cleanup only. Backend Stage254 is separate; no Render deployment."
m.setdefault("changes",[]).extend([
 "Stage321: Stage288 owns universal natural-language, story, hook, prosody and editorial instructions; language guidance contains only language-specific prosody.",
 "Stage321: the selected Stage315 story premise is passed into the actual Lyrics prompt once as compact creative data; user-provided stories remain authoritative.",
 "Stage321: Original Story Memory and Editorial Story Memory are combined as one compact data-only context; one prompt instruction owns its interpretation.",
 "Stage321: production-only instruments, techniques, arrangement and production profiles are removed from Lyrics; vocal/performance choices and primary Music DNA remain.",
 "Stage321: conditional melodic-chorus guidance is reduced to a unique delivery contrast and is omitted when a verified Stage285 recipe already covers it.",
 "Stage321: no additional Gemini calls, forced-rhyme rule, object ban, backend change or Render deployment."
])
for q in mpaths: q.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")
pkg=json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE320.json").read_text())
pkg.update(package_stage=321,application_version="8.5.64",android_version_code=164,base_stage=320,
 focus="Single-owner songwriting prompts and coherent story seed integration")
pkg["preserved"].update({"stage285_genre_recipes":True,"stage319_language_specific_prosody":True,
 "stage308_melodic_delivery_contrast":True,"additional_gemini_calls":0,"backend_changed":False,"render_changed":False,"render_deployed":False})
pkg["verification"].update({"node_tests":"pending CI","android_debug_apk":"pending CI","physical_device_install":"not tested","real_gemini_lyric_quality":"requires live controlled generation tests"})
for d in [root,*dirs[1:],root/"android-wrapper"]:
    (d/"BUILD_PACKAGE_MANIFEST_STAGE321.json").write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
for d in dirs:
    hpath=d/"index.html"; h=hpath.read_text()
    if "MelodiDNA 8.5.63 · Stage320" not in h or "8.5.63 · Stage320 · Build 163" not in h: raise SystemExit("Unexpected index release identity: "+str(hpath))
    hpath.write_text(h.replace("MelodiDNA 8.5.63 · Stage320","MelodiDNA 8.5.64 · Stage321",1).replace("8.5.63 · Stage320 · Build 163","8.5.64 · Stage321 · Build 164",1))
print("Stage321 prompt ownership transformation completed.")
