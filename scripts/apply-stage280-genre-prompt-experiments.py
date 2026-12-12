#!/usr/bin/env python3
"""Apply Stage280's focused alternative writing method to weak Modern Trap/Drill only."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
apps = [root/'app.js', root/'www/app.js', root/'android-wrapper/app/src/main/assets/app.js', root/'android-wrapper/app/src/main/assets/www/app.js', root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls = [root/'index.html', root/'www/index.html', root/'android-wrapper/app/src/main/assets/index.html', root/'android-wrapper/app/src/main/assets/www/index.html', root/'android-wrapper/app/src/main/assets-runtime/www/index.html']

helper = r'''function buildStage280GenreExperimentGuidance(c,automaticStoryMode,variant='B'){
 const primary=String(c.primaryMusicDna||c.musicDNA||c.dna||c.style||'');
 const key=primary.toLowerCase();
 const isModernTrap=/modern trap|\\bdrill\\b|dark trap/.test(key);
 if(!isModernTrap)return buildStage279HybridLyricWritingGuidance(c,automaticStoryMode);
 const selected=String(variant||'B').toUpperCase();
 if(selected==='A')return buildStage279HybridLyricWritingGuidance(c,automaticStoryMode);
 const base=buildStage278LyricWritingGuidance(c,automaticStoryMode);
 let alternative='';
 if(selected==='B'){
  alternative=[
   'STAGE280 — MODERN TRAP / DRILL: SPEECH-CADENCE METHOD. Build the verse from a believable spoken thought in the narrator’s own voice. First establish what this person actually thinks, notices, refuses, regrets or decides; then shape that thought into rhythmic bars. Let sentence length, stress, pauses and breath create the flow. Vary density deliberately: leave room after a decisive line and use faster phrasing only where the thought naturally accelerates.',
   'Do not make every bar a punchline, force equal line lengths, or chase end rhymes at the expense of idiomatic language. A hard line earns its impact through a precise observation, contradiction, consequence or unexpected but credible turn of phrase. The hook should be a compact statement that belongs to this narrator and this brief, not a generic slogan about winning, loyalty, pain or being unstoppable. Keep the selected primary Music DNA dominant; secondary style tags must not change the genre.',
   'Use only details supported by the brief or clearly implied by it. Do not invent weapons, criminal acts, street identities, locations, occupations or rivalries to make the lyric sound like Drill. If the brief is not a plot, do not force one. Preserve all user facts, language, BPM, groove, production, arrangement and vocal roles. Return the lyric only through the existing single lyrics request.'
  ].join('\\n');
 }else if(selected==='C'){
  alternative=[
   'STAGE280 — MODERN TRAP / DRILL: PRESSURE-AND-CHOICE METHOD. Find the central pressure, contradiction or decision already present in the brief. Let the verse reveal it through observation, reaction and consequence. Use this progression only when the brief supports it; for a portrait, mood or declaration, retain that natural form rather than inventing a story.',
   'Make the chorus the shortest clear expression of what is at stake for this narrator. Verse 2 should change the listener’s understanding by adding a real consequence, a new piece of information or a changed position—not by repeating the same claim with different rhymes. Use rhythmic contrast, rests, internal rhyme and selective punchlines to serve meaning. Do not force a punchline into every bar or use generic aggression as a substitute for character.',
   'Every phrase must sound natural in the selected language when spoken aloud. Preserve the user’s premise, primary Music DNA, BPM, groove, production, arrangement and vocal roles. Never add stereotyped criminal or street details that the user did not request. Keep the existing single lyrics request and return only the requested lyrics.'
  ].join('\\n');
 }else{
  throw new Error('Unsupported Stage280 lyric experiment variant: '+selected);
 }
 return base+'\\n\\n'+alternative;
}'''

for p in apps:
    if not p.is_file(): raise SystemExit('Missing runtime app mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    if 'function buildStage280GenreExperimentGuidance(' in s: raise SystemExit('Stage280 helper already exists: '+str(p))
    marker='\\nfunction buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode){'
    if s.count(marker)!=1: raise SystemExit('Expected one Stage276 insertion point in '+str(p))
    s=s.replace(marker,'\\n'+helper+marker,1)
    old='buildStage279HybridLyricWritingGuidance(currentContext,'
    if s.count(old)!=2: raise SystemExit('Expected two Stage279 route calls in '+str(p)+', got '+str(s.count(old)))
    s=s.replace(old,'buildStage280GenreExperimentGuidance(currentContext,',2)
    s=s.replace('buildStage280GenreExperimentGuidance(currentContext,true)',"buildStage280GenreExperimentGuidance(currentContext,true,'B')")
    s=s.replace('buildStage280GenreExperimentGuidance(currentContext,false)',"buildStage280GenreExperimentGuidance(currentContext,false,'B')")
    p.write_text(s,encoding='utf-8')

for p in htmls:
    if not p.is_file(): raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    if '8.5.23' not in s or 'Stage279' not in s: raise SystemExit('Expected Stage279 identity in '+str(p))
    s=s.replace('8.5.23','8.5.24').replace('Stage279','Stage280').replace('Build 123','Build 124')
    p.write_text(s,encoding='utf-8')

gradle=root/'android-wrapper/app/build.gradle.kts'
s=gradle.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\\s*=\\s*123','versionCode = 124',s,count=1)
s,b=re.subn(r'versionName\\s*=\\s*"8\\.5\\.23"','versionName = "8.5.24"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Stage280 Android version update failed')
gradle.write_text(s,encoding='utf-8')

for rel in ['tests/test-stage278-human-story-quality-core.js','tests/test-stage279-hybrid-songwriting-core.js']:
    p=root/rel
    s=p.read_text(encoding='utf-8')
    s=s.replace('/versionCode = 123/','/versionCode = 124/').replace('/versionName = "8.5.23"/','/versionName = "8.5.24"/')
    s=s.replace('both generation routes use Stage279','both generation routes use Stage280')
    s=s.replace('both automatic and user-brief generation routes use the same Stage278 helper','both automatic and user-brief generation routes use Stage280')
    s=s.replace('assert.equal((app.match(/buildStage279HybridLyricWritingGuidance\\(currentContext,/g) || []).length, 2);\\n  assert.doesNotMatch(app, /buildStage278LyricWritingGuidance\\(currentContext,/);',
      'assert.equal((app.match(/buildStage280GenreExperimentGuidance\\(currentContext,/g) || []).length, 2);\\n  assert.doesNotMatch(app, /buildStage279HybridLyricWritingGuidance\\(currentContext,/);')
    s=s.replace('assert.equal((app.match(/buildStage278LyricWritingGuidance\\(currentContext,/g) || []).length, 2);\\n  assert.doesNotMatch(app, /buildStage277LyricWritingGuidance\\(currentContext,/);',
      'assert.equal((app.match(/buildStage280GenreExperimentGuidance\\(currentContext,/g) || []).length, 2);\\n  assert.doesNotMatch(app, /buildStage279HybridLyricWritingGuidance\\(currentContext,/);')
    p.write_text(s,encoding='utf-8')
print('Stage280 patch applied.')
