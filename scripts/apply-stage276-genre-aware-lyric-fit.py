#!/usr/bin/env python3
"""Stage276: genre-aware lyric adaptation without changing production DNA."""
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

protocol = r'''function buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const dna=String(c.dna||'')+' '+String(c.style||'');
 const isTurkish=/turkish|türkçe/i.test(language);
 const key=dna.toLowerCase();
 let profile='';
 if(/organic afro|afro house|afro-house|african dance|vocal afro/.test(key)){
  profile=[
   'ORGANIC AFRO HOUSE LYRIC ADAPTATION (WORDS ONLY): The existing production DNA is already selected; do not rewrite its instruments, groove, BPM, arrangement or Styles description. Write vocal material that can live inside its cyclical groove. Choose phrase length according to the actual song brief and vocal role; do not automatically create long narrative verses or impose a pop verse/chorus template.',
   'Use a small number of meaningful, emotionally legible vocal ideas when that serves the track. Repetition must intensify, answer, reframe or gradually deepen the central thought; do not repeat empty syllables or the same sentence merely to fill time. Call-and-response is optional and must have a clear semantic relationship between lead and response, and must fit the selected backing-vocal roles. Leave lyrical space where the arrangement needs breathing room. Do not fabricate African-language words, dialect, ritual phrases or cultural references; keep the selected lyric language and the user’s story.'
  ].join(' ');
 }else if(/melodic rap|melodic trap|emotional trap|cloud rap/.test(key)){
  profile=[
   'MELODIC RAP / MELODIC TRAP LYRIC ADAPTATION (WORDS ONLY): Keep the existing production DNA and vocal selections unchanged. Write verses with a natural rap-speaking voice and a varied, intentional flow; allow the chorus to open into a more melodic, spacious and memorable vocal thought. Make the rap-to-melody transition audible through sentence length, stress, vowel shape and phrase density, not by inserting production instructions into the lyric.',
   'Do not make every line equally dense or force every line into the same rhyme pattern. Use internal rhyme and end rhyme only when they arise naturally from the thought. Give the chorus a distinctive phrase rooted in this song’s actual story; avoid generic emotional declarations. A melodic line must remain a complete, idiomatic sentence or a deliberately clear fragment, not a rhyme-driven word pile.'
  ].join(' ');
 }else if(/modern trap|\bdrill\b|dark trap/.test(key)){
  profile=[
   'MODERN TRAP / DRILL LYRIC ADAPTATION (WORDS ONLY): Preserve the already selected production DNA, tempo, groove and vocal roles. Give the narrator a specific point of view, credible motive and individual voice. Use rhythmic contrast, concise phrases, varied stress placement, internal rhyme and deliberate pauses where they serve the delivery; do not make every bar the same length or cadence.',
   'Do not default to threats, weapons, criminality, luxury, generic street slogans or borrowed regional slang. Drill can express pressure, ambition, loyalty, loss, observation, conflict, resilience or ordinary lived experience without turning the narrator into a stereotype. The hook must be memorable and specific, not a stack of aggressive catchphrases. Keep Turkish (or the selected language) idiomatic even when the delivery is sharp.'
  ].join(' ');
 }else{
  profile='GENRE-AWARE LYRIC ADAPTATION (WORDS ONLY): Preserve the existing Music DNA and production choices. Let the selected style shape lyric density, phrase length, repetition, section function and vocal delivery without imposing a fixed topic, character, rhyme scheme or pop structure. Every line must remain natural in the selected language and meaningful in the user’s brief.';
 }
 const languageRules=isTurkish
  ? 'TURKISH NATURALNESS AND PROSODY: Compose directly in natural Turkish. Check subject–verb logic, case suffixes, possessives, pronoun references, vowel harmony, idiomatic word partnerships and contemporary spoken register (or the explicitly selected traditional register). Respect Turkish word stress and sentence focus; do not place musical emphasis on a suffix or weak syllable in a way that makes the phrase sound unnatural. Shape line breaks around meaning, breath and natural phrase closure. Do not force equal syllable counts, inverted syntax, suffix-only rhymes or unnatural vowel stretching. Read each line aloud as ordinary Turkish before shaping it for singing. Preserve local dialect only when explicitly selected or supplied by the user.'
  : 'SELECTED-LANGUAGE NATURALNESS AND PROSODY: Compose directly in '+language+'. Check native syntax, idiom, morphology, word stress, phrase boundaries, breath and singable pronunciation for that language. Do not translate from Turkish or English, import another language’s rhyme habits, force identical syllable counts or apply Turkish-specific grammar rules.';
 return [
  'STAGE276 — GENRE-AWARE LYRIC FIT: This layer adapts the WORDS to the already-selected production. It does not redesign or regenerate production guidance. Apply silently inside the existing single lyrics request.',
  'NON-NEGOTIABLE SCOPE: Do not alter the existing Music DNA profile, Styles prompt, BPM, instruments, bass, synths, percussion, arrangement, energy, vocal gender/roles, ad-lib controls or user selections. The task is to write the most suitable lyrics for that existing musical identity.',
  languageRules,
  profile,
  'MEANING AND HUMAN VOICE: Before ornamenting a line, confirm its plain meaning, speaker, action and reference. Prefer precise verbs and natural collocations. Never use a strange phrase merely because it rhymes or sounds poetic. Preserve the brief, relationships, events and ending.',
  'SECTION FUNCTION: Make each section earn its place. In a narrative song, Verse 2 adds a new event, consequence, decision or changed understanding; in a loop, chant, portrait or dance form, create progression through meaningful variation, contrast or intensification instead of forcing a plot.',
  'HOOK AND ORIGINALITY: The hook belongs to this particular song and expresses its central human truth. Avoid interchangeable slogans, stock metaphors, random object-based titles and filler repetition. A short hook is welcome when it carries meaning; a long hook is welcome only when the musical and narrative brief needs it.',
  'RHYTHM WITHOUT AUDIO CLAIMS: Use text-level syllable, stress, phrase-length and breath checks as predictions only. Do not claim the actual melody, vocal performance or mix has been validated without an audio sample.',
  'MINIMAL REPAIR: Preserve strong lines and user-authored material. Correct only the smallest weak passage; do not rewrite the whole song, add a score gate, create a new planner/API request or add a third output.',
  'ACTIVE MUSIC DNA FOR THIS REQUEST: '+dna+'. The identity is a constraint for lyric adaptation, not permission to change the production prompt.'
 ].join('\\n');
}'''

for p in apps:
    if not p.is_file():
        raise SystemExit('Missing runtime app mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    marker='function buildStage275EvidenceLedLyricCraftProtocol(c,automaticStoryMode){'
    if 'function buildStage276GenreAwareLyricFitProtocol' in s:
        raise SystemExit('Stage276 already applied: '+str(p))
    if marker not in s:
        raise SystemExit('Missing Stage275 insertion point: '+str(p))
    s=s.replace(marker,protocol+'\n'+marker,1)
    for mode in ('true','false'):
        old=f'buildStage275EvidenceLedLyricCraftProtocol(currentContext,{mode})'
        new=old+f"+'\\n\\n'+buildStage276GenreAwareLyricFitProtocol(currentContext,{mode})"
        if s.count(old)!=1:
            raise SystemExit('Expected one Stage275 route for '+mode+' in '+str(p))
        s=s.replace(old,new,1)
    p.write_text(s,encoding='utf-8')

for p in htmls:
    if not p.is_file():
        raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    replacements=[
      ('MelodiDNA 8.5.19 · Stage275','MelodiDNA 8.5.20 · Stage276'),
      ('8.5.19 · Stage275 · Build 119','8.5.20 · Stage276 · Build 120'),
      ('Stage275','Stage276')
    ]
    for old,new in replacements:
        if old in s: s=s.replace(old,new)
    p.write_text(s,encoding='utf-8')

gradle=root/'android-wrapper/app/build.gradle.kts'
s=gradle.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\\s*=\\s*\\d+','versionCode = 120',s,count=1)
s,b=re.subn(r'versionName\\s*=\\s*"[^"]+"','versionName = "8.5.20"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Stage276 Android version update failed')
gradle.write_text(s,encoding='utf-8')
print('Stage276 applied to both lyric routes, five runtime mirrors, five HTML mirrors and Android version metadata.')
