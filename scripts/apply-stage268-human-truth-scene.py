#!/usr/bin/env python3
from pathlib import Path
import sys
r=Path(sys.argv[1])
apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']
arch="""function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const authority=automaticStoryMode?'Treat the selected theme as creative territory, not a prewritten plot. Find a believable human stake; do not force a profession, place, prop, conflict or twist.':'The user brief is authoritative: preserve its premise, facts, characters, relationships, events, point of view, language, requested form and exclusions.';
 return [
 'STAGE268: HUMAN TRUTH → CARRIER SCENE → MEANINGFUL CHANGE → SONG. Apply privately in this existing lyrics request; never print a plan.',
 'HUMAN TRUTH: identify the particular lived feeling, desire, fear, contradiction or relationship beneath the topic; avoid generic theme statements. '+authority,
 'CARRIER SCENE: choose a motivated action, exchange, habit, memory, observation or decision that makes the truth visible. Every detail must reveal character, establish necessary context, change the situation or carry emotion. No decorative inventory or routine-work filler.',
 'MEANINGFUL CHANGE: each section contributes something distinct. Verse 1 establishes the human situation; pre-chorus raises genuine tension when useful; chorus carries this song’s emotional centre; verse 2 adds new information, action or perspective; bridge brings confession, decision, changed understanding or purposeful emotional-musical contrast; outro leaves a truthful emotional residue. Adapt to portraits, vignettes, dance songs and observations; never force plot or mandatory sections.',
 'NATURAL LANGUAGE FIRST: form a clear idiomatic thought in '+language+' before shaping lyrics. Preserve who did what, why, to whom and when. Then shape stress, breath, syllable density and groove. Meaning and natural expression outrank rhyme; rhyme is optional.',
 'SONG IDENTITY: chorus must be memorable because it belongs to this speaker and situation, not because it is a generic slogan. Use a coherent image-world; metaphors must clarify or intensify the human truth.',
 'CONSISTENCY: keep narrator, person, time, relationships, facts and cause/effect coherent. Do not introduce unexplained people, objects, places or events; do not force an unearned resolution.',
 'MUSIC: preserve selected primary Music DNA, language, BPM/groove, vocal roles, arrangement instructions and form. Secondary layers never replace primary DNA or dictate unrelated story content.',
 'This is a flexible writing discipline, not a rigid template. Do not expose analysis, outline, scores or planning notes.'
 ].join('\\n');
}"""
editor="""function buildStage268SelectiveEditorialStandard(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
 'STAGE268 EDITORIAL STANDARD — silently review the completed draft.',
 'NATURALNESS: each line must carry clear meaning in idiomatic '+language+'. Repair broken syntax, unnatural collocations, vague pronouns and rhyme-driven wording without flattening poetic voice.',
 'SECTION FUNCTION: remove synonym repetition. Each section reveals, deepens, complicates, reframes or musically intensifies something.',
 'SCENE AND CHARACTER: keep details only when they reveal a person, relationship or meaningful situation; no chores, objects, jobs or scenery lists as realism filler.',
 'CHORUS: reject generic slogans, topic summaries and interchangeable lines. The hook must be natural, singable and specific to this song.',
 'BRIDGE: require confession, confrontation, decision, changed perspective, relationship shift or deliberate musical/emotional contrast; no generic moral.',
 'COHERENCE: verify speaker, addressee, tense, chronology, facts, relationships and cause/effect; remove unsupported details and contradictory images.',
 'PROSODY: check natural word stress, phrase length, breath and syllable density against selected BPM/groove and vocal role. Text alone cannot verify audio performance.',
 'SELECTIVE REPAIR ONLY: preserve strong lines; correct the smallest weak line or passage. No score gate and no automatic full-song rewrite.',
 'Respect user intent and all existing output contracts. Return only requested Styles + Lyrics; no editorial report or third output.'
 ].join('\\n');
}"""
for rel in apps:
 p=r/rel;s=p.read_text(encoding='utf-8')
 if 'function buildStage267HumanTruthDirective(' not in s or 'function buildStage268HumanTruthSceneArchitecture(' in s: raise SystemExit('Unexpected app baseline: '+rel)
 i=s.index('function buildStage267HumanTruthDirective(');s=s[:i]+arch+'\n'+editor+'\n'+s[i:]
 for mode in ('true','false'):
  old=f'buildStage267HumanTruthDirective(currentContext,{mode})'
  new=f"buildStage268HumanTruthSceneArchitecture(currentContext,{mode})+'\\\\n\\\\n'+buildStage268SelectiveEditorialStandard(currentContext,{mode})"
  if s.count(old)!=1: raise SystemExit('Missing/duplicate route '+old)
  s=s.replace(old,new)
 p.write_text(s,encoding='utf-8')
for rel in htmls:
 p=r/rel;s=p.read_text(encoding='utf-8')
 for a,b in [('MelodiDNA 8.5.11 · Stage267','MelodiDNA 8.5.12 · Stage268'),('8.5.11 · Stage267 · Build 110','8.5.12 · Stage268 · Build 111')]:
  if a not in s: raise SystemExit('Missing identity '+a+' in '+rel)
  s=s.replace(a,b)
 p.write_text(s,encoding='utf-8')
p=r/'tests/test-stage267-human-truth.js';s=p.read_text(encoding='utf-8')
for a,b in [('buildStage267HumanTruthDirective(currentContext,true)','buildStage268HumanTruthSceneArchitecture(currentContext,true)'),('buildStage267HumanTruthDirective(currentContext,false)','buildStage268HumanTruthSceneArchitecture(currentContext,false)'),('MelodiDNA 8.5.11 · Stage267','MelodiDNA 8.5.12 · Stage268'),('8.5.11 · Stage267 · Build 110','8.5.12 · Stage268 · Build 111')]:
 if a not in s: raise SystemExit('Missing compatibility assertion '+a)
 s=s.replace(a,b)
p.write_text(s,encoding='utf-8')
