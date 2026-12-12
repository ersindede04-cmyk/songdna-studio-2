#!/usr/bin/env python3
"""Stage277: reduce lyric-only instruction stacking for low-scoring profiles; preserve strong profiles."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
apps = [
    root/'app.js', root/'www/app.js',
    root/'android-wrapper/app/src/main/assets/app.js',
    root/'android-wrapper/app/src/main/assets/www/app.js',
    root/'android-wrapper/app/src/main/assets-runtime/www/app.js'
]
htmls = [
    root/'index.html', root/'www/index.html',
    root/'android-wrapper/app/src/main/assets/index.html',
    root/'android-wrapper/app/src/main/assets/www/index.html',
    root/'android-wrapper/app/src/main/assets-runtime/www/index.html'
]

helper = r'''function buildStage277LyricWritingGuidance(c,automaticStoryMode){
 const dna=String(c.dna||'')+' '+String(c.style||'')+' '+String(c.primaryMusicDna||'')+' '+String(c.musicDNA||'');
 const key=dna.toLowerCase();
 let concise='';
 if(/organic afro|afro house|afro-house|african dance|vocal afro/.test(key)){
  concise=[
   'STAGE277 — ORGANIC AFRO HOUSE LYRIC BRIEF: Write for the selected cyclical, organic dance groove. Use a few clear, emotionally grounded vocal ideas and breathable phrases; let repetition become hypnotic through meaningful variation, intensification or a related response. Call-and-response is optional, must answer the lead meaningfully and must fit the selected vocal roles. Do not force a long narrative or a conventional pop verse/chorus structure when the brief does not need one.',
   'Keep the user’s actual subject, people, relationships and events at the centre. Use the selected lyric language naturally. Do not invent African-language words, dialect, ritual phrases or cultural claims. The existing Music DNA already defines the sound; do not alter BPM, groove, instruments, arrangement, vocal roles or Styles.'
  ].join(' ');
 }else if(/modern trap|\bdrill\b|dark trap/.test(key) && !/melodic trap/.test(key)){
  concise=[
   'STAGE277 — MODERN TRAP / DRILL LYRIC BRIEF: Give the narrator a distinct voice, a believable motive and a specific human situation. Let the selected groove shape concise phrases, pauses, stress and flow variation; do not make every bar the same length. Build a memorable hook from this song’s own central thought.',
   'Avoid default threats, weapons, crime, luxury clichés, generic street slogans and borrowed slang. Pressure, loyalty, ambition, loss, conflict, resilience or ordinary life are all valid when they genuinely belong to the brief. Keep the selected language idiomatic. Preserve the selected Music DNA, BPM, production and vocal roles exactly.'
  ].join(' ');
 }else if(/melodic rap/.test(key) && /hip.?hop|r&b|rhythm and blues/.test(key) && !/emotional trap|melodic trap|cloud rap/.test(key)){
  concise=[
   'STAGE277 — MELODIC RAP / HIP-HOP / R&B LYRIC BRIEF: Let the verses sound like a real person speaking rhythmically, with varied flow and natural phrasing. Let the hook open into a more melodic, memorable thought. Keep the character larger than a job or label: show a desire, contradiction, relationship or choice through one believable human moment.',
   'Use rhyme only when it arrives naturally; never bend grammar or meaning to complete a bar. Keep the hook specific to this story, and make later sections add a new perspective or consequence when the song form calls for it. Preserve the selected Music DNA, BPM, sound and vocal roles.'
  ].join(' ');
 }
 if(concise) return [
  concise,
  'SHARED WRITING PRIORITY: Follow the user’s brief and facts; write clear, natural language; make the human situation believable; then shape phrase length and delivery for the selected style. Keep strong user-provided phrases. Do not add decorative scenes, random objects, forced metaphors or filler. Meaning comes before rhyme.',
  'OUTPUT: Return only the requested title and complete lyrics with the established section tags. No analysis, score, editorial report or extra output. This is a lyric-only adaptation; do not rewrite the Styles prompt or production choices.'
 ].join('\n');
 // Protect all profiles without a documented sub-7 sample: keep their existing guidance byte-for-byte.
 return [
  buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode),
  buildStage268SelectiveEditorialStandard(c,automaticStoryMode),
  buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode),
  buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode),
  buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode),
  buildStage275EvidenceLedLyricCraftProtocol(c,automaticStoryMode),
  buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode)
 ].join('\n\n');
}'''

for p in apps:
    if not p.is_file():
        raise SystemExit('Missing runtime app mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    marker='function buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode){'
    if 'function buildStage277LyricWritingGuidance' in s:
        raise SystemExit('Stage277 already applied: '+str(p))
    if marker not in s:
        raise SystemExit('Missing Stage276 insertion point: '+str(p))
    s=s.replace(marker,helper+'\n'+marker,1)
    for mode in ('true','false'):
        old=("prompt=buildGeminiInstructionEnvelope('lyrics',currentContext,makeLyricsPrompt(currentContext)+'\\n\\n'+"
             "buildStage268HumanTruthSceneArchitecture(currentContext,"+mode+")+'\\n\\n'+"
             "buildStage268SelectiveEditorialStandard(currentContext,"+mode+")+'\\n\\n'+"
             "buildStage269NaturalLanguageOriginalityProtocol(currentContext,"+mode+")+'\\n\\n'+"
             "buildStage269ASemanticIntegrityProtocol(currentContext,"+mode+")+'\\n\\n'+"
             "buildStage270NaturalSongwritingCraftProtocol(currentContext,"+mode+")+'\\n\\n'+"
             "buildStage275EvidenceLedLyricCraftProtocol(currentContext,"+mode+")+'\\n\\n'+"
             "buildStage276GenreAwareLyricFitProtocol(currentContext,"+mode+"));")
        new=("prompt=buildGeminiInstructionEnvelope('lyrics',currentContext,makeLyricsPrompt(currentContext)+'\\n\\n'+"
             "buildStage277LyricWritingGuidance(currentContext,"+mode+"));")
        if s.count(old)!=1:
            raise SystemExit('Expected exactly one legacy prompt assembly for '+mode+' in '+str(p)+', found '+str(s.count(old)))
        s=s.replace(old,new,1)
    p.write_text(s,encoding='utf-8')

for p in htmls:
    if not p.is_file():
        raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    s=s.replace('MelodiDNA 8.5.20 · Stage276','MelodiDNA 8.5.21 · Stage277')
    s=s.replace('8.5.20 · Stage276 · Build 120','8.5.21 · Stage277 · Build 121')
    s=s.replace('Stage276','Stage277')
    p.write_text(s,encoding='utf-8')

gradle=root/'android-wrapper/app/build.gradle.kts'
s=gradle.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\s*=\s*\d+','versionCode = 121',s,count=1)
s,b=re.subn(r'versionName\s*=\s*"[^"]+"','versionName = "8.5.21"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Stage277 Android version update failed')
gradle.write_text(s,encoding='utf-8')
print('Stage277 applied: low-score lyric profiles use concise guidance; other profiles retain the existing prompt stack.')
