#!/usr/bin/env python3
"""Stage278: restore the Stage270 quality core inside the successful Organic Afro House creative approach."""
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

helper = r'''function buildStage278LyricWritingGuidance(c,automaticStoryMode){
 const dna=String(c.dna||'')+' '+String(c.style||'')+' '+String(c.primaryMusicDna||'')+' '+String(c.musicDNA||'');
 const key=dna.toLowerCase();
 const isAfro=/organic afro|afro house|afro-house|african dance|vocal afro/.test(key);
 if(!isAfro){
  return [
   buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode),
   buildStage268SelectiveEditorialStandard(c,automaticStoryMode),
   buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode),
   buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode),
   buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode),
   buildStage275EvidenceLedLyricCraftProtocol(c,automaticStoryMode),
   buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode)
  ].join('\n\n');
 }
 const language=String(c.language||'the selected language');
 return [
  'STAGE278 — SHARED HUMAN SONGWRITING CORE: Follow the user’s actual brief, facts, people, relationships, point of view and emotional intent. Begin from a believable human situation, not from a pile of poetic images or a preselected lyric formula. Find the human meaning, what the person notices or wants, and why this moment matters. Let the story, character and emotional movement emerge naturally; do not force a conventional plot, twist or resolution when the song works better as a vivid moment or cyclical scene.',
  'STAGE270 QUALITY STANDARD — APPLY SILENTLY: Every line must have a clear, defensible meaning in natural '+language+'. Use idiomatic word combinations, correct grammar and precise verbs. A listener should be able to paraphrase the line plainly. Keep subjects, actions, pronouns, relationships, time and objects coherent. Do not use words only because they rhyme; meaning and natural speech come first, rhyme last. Remove malformed phrases, vague filler, stacked metaphors and decorative details that do not reveal character, move the moment or deepen the feeling.',
  'HUMAN STORY AND ORIGINALITY: Prefer specific, ordinary human behaviour, choices, reactions and small revealing details over generic slogans or stock scenery. Give each person an individual presence through what they do, say, avoid or misunderstand; do not reduce anyone to an occupation or label. Every detail must belong to this particular song. Avoid recycling familiar scene families, titles, objects and metaphors. Do not manufacture novelty by adding random props or implausible events.',
  'SONG FORM AND HOOK: Let each section earn its place. When the lyric is narrative, Verse 2 should add a new action, fact, consequence or changed perspective; when it is a vignette or dance form, deepen the moment without inventing a forced plot. The bridge must bring a distinct emotional or musical turn. Build the chorus around one natural, memorable, song-specific central thought; do not stack several explanations or generic slogans. Preserve strong user-provided lines.',
  'ORGANIC AFRO HOUSE DELIVERY: Write for a cyclical, earthy, hypnotic dance groove. Use concise, breathable vocal phrases and a small number of clear, emotionally grounded ideas. Repetition is welcome when it gains energy, meaning or a fresh response; do not repeat merely to fill bars. Call-and-response is optional, must answer the lead meaningfully and must fit the selected vocal roles. Do not force long narrative verses or conventional pop structure when the brief does not need them. Let the groove carry movement while the words remain human and understandable.',
  'SINGABILITY AND MUSIC IDENTITY: Shape phrase length, syllable density, natural word stress, breath and vowel flow for the selected language, BPM, groove and vocal role. Keep the selected primary Music DNA and user choices intact. The existing Music DNA defines the sound; do not alter BPM, instruments, percussion, bass, arrangement, energy, vocal roles or Styles. Do not invent African-language words, dialect, ritual phrases or cultural claims.',
  'ONE QUIET EDITORIAL PASS: Before returning the song, check plain meaning, natural language, believable human behaviour, continuity, section purpose, chorus memorability and singability. Repair only the weak phrase or passage; preserve distinctive strong ideas. Do not expose analysis, scores, checklists or editorial notes.',
  'OUTPUT: Return only the requested title and complete lyrics with the established section tags. No analysis, score, editorial report or extra output. This is a lyric-only adaptation. Preserve the existing single lyrics request, Styles + Lyrics outputs and current API flow; no extra planner/API call, no score gate, no full-song automatic rewrite and no third output.'
 ].join('\n');
}'''

for p in apps:
    if not p.is_file():
        raise SystemExit('Missing runtime app mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    start=s.find('function buildStage277LyricWritingGuidance(c,automaticStoryMode){')
    if start < 0:
        raise SystemExit('Missing Stage277 guidance function: '+str(p))
    marker='\nfunction buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode){'
    end=s.find(marker,start)
    if end < 0:
        raise SystemExit('Missing Stage276 boundary after Stage277 helper: '+str(p))
    s=s[:start]+helper+s[end:]
    old='buildStage277LyricWritingGuidance(currentContext,'
    if s.count(old)!=2:
        raise SystemExit('Expected two Stage277 route calls in '+str(p)+', found '+str(s.count(old)))
    s=s.replace(old,'buildStage278LyricWritingGuidance(currentContext,')
    p.write_text(s,encoding='utf-8')

for p in htmls:
    if not p.is_file():
        raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    s=s.replace('MelodiDNA 8.5.21 · Stage277','MelodiDNA 8.5.22 · Stage278')
    s=s.replace('8.5.21 · Stage277 · Build 121','8.5.22 · Stage278 · Build 122')
    s=s.replace('Stage277','Stage278')
    p.write_text(s,encoding='utf-8')

gradle=root/'android-wrapper/app/build.gradle.kts'
s=gradle.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\\s*=\\s*\\d+','versionCode = 122',s,count=1)
s,b=re.subn(r'versionName\\s*=\\s*"[^"]+"','versionName = "8.5.22"',s,count=1)
if a!=1 or b!=1:
    raise SystemExit('Stage278 Android version update failed')
gradle.write_text(s,encoding='utf-8')
print('Stage278 applied: Stage270 quality core restored inside concise Organic Afro House creative guidance; other profiles remain unchanged.')
