#!/usr/bin/env python3
"""Stage285: select each tested genre's strongest existing songwriting approach."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()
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

helper = r'''function buildStage285BestGenreGuidance(c,automaticStoryMode){
 const primary=String(c.primaryMusicDna||c.musicDNA||c.dna||c.style||'').trim();
 const key=primary.toLowerCase();
 let selected='';
 if(/organic afro|afro house|afro-house|african dance|vocal afro/.test(key)){
  selected=[
   'STAGE279 — ORGANIC AFRO HOUSE: Keep the vocal writing concise, rhythmic and breathable for the cyclical groove. Build from a clear human moment and a few details that genuinely belong to it. Let a short, memorable motif return with a changed emphasis or response; repetition should create movement rather than fill space. Male/female call-and-response should exchange meaning, not merely echo sounds. Avoid long prose-like lines and do not insert production words such as “organic” into the lyric.'
  ].join('\n');
 }else if(/melodic trap/.test(key)){
  selected=[
   'STAGE284 — MELODIC TRAP: Let the verse sound like a real person speaking or thinking in rhythm, with a clear melodic opening in the refrain. Use concrete, believable interactions and small character-revealing details when the brief supports them; let humour or awkwardness emerge naturally rather than forcing it. Keep the hook memorable and specific to this song. Vary phrase density for breath and melody; avoid generic heartbreak slogans and rhyme-led wording.'
  ].join('\n');
 }else if(/emotional trap|cloud rap/.test(key)){
  selected=[
   'STAGE274 — EMOTIONAL TRAP / CLOUD RAP: Build intimacy through ordinary shared moments, small observations and gradual changes in a relationship. Let emotion accumulate from what the people do, notice or leave unsaid instead of announcing the feeling in slogans. Use simple, natural language, warm melodic phrasing and an understated but memorable refrain. Keep the mood intimate; do not force a dramatic plot or overdecorate the lines.'
  ].join('\n');
 }else if(/modern trap|\bdrill\b|dark trap/.test(key)){
  selected=[
   'STAGE284 — MODERN TRAP / DRILL: Start with a believable spoken thought in the narrator’s own voice, then shape it into rhythm. Vary sentence length, stress, pauses, breath and rhythmic density. Let impact come from a precise observation, contradiction or consequence; not every bar needs a punchline. The hook must belong to this narrator and brief, not a generic slogan. Do not manufacture criminal identity, weapons, rivalries or street details.'
  ].join('\n');
 }else if(/boom bap|soul hip.?hop/.test(key)){
  selected=[
   'STAGE274 — BOOM BAP / SOUL HIP-HOP: Use reflective, human-centred storytelling with a conversational rap voice and room for meaningful detail. Let the groove support memories, relationship history or a real change in perspective; do not turn the lyric into a list of rhymes or abstract declarations. Give the refrain one distinctive thought that carries the emotional change. Keep the cadence natural over the swung, head-nod feel.'
  ].join('\n');
 }else if(/melodic rap|hip.?hop|r&b/.test(key)){
  selected=[
   'STAGE272 — MELODIC RAP / HIP-HOP / R&B: Keep the verse conversational but rhythmically shaped, with varied phrase lengths and natural syllable placement. Let the refrain open into a more melodic phrase so the contrast between rap and melody is clear. Use internal rhythm and rhyme only when they arise naturally. Ground the writing in a human experience with concrete details, while keeping the hook clear and memorable. Do not force dense bars or turn the song into a generic manifesto.'
  ].join('\n');
 }else if(/turkish pop|türkçe pop|turkce pop|turkish slow|slow pop/.test(key)){
  selected=[
   'STAGE274 — TURKISH POP: Use natural contemporary Turkish and a clear, accessible melodic topline. Create a satisfying contrast between verse and chorus; let the refrain express one memorable thought that belongs to this song. Keep the emotional movement understandable and earned by the situation, with a natural progression rather than disconnected poetic lines. Turkish folk or makam colour belongs only when selected; do not force folk diction, rap density or stock heartbreak imagery.'
  ].join('\n');
 }
 if(!selected)return buildStage281LanguageHookGenreConsistencyGuidance(c,automaticStoryMode);
 return selected+'\n'+
  'Apply this approach only when it matches the selected primary Music DNA. Preserve the user’s language and brief, BPM, groove, production, vocal roles and existing Styles. Secondary tags remain layers and cannot replace the primary genre.';
}'''

for p in apps:
    if not p.is_file(): raise SystemExit('Missing app runtime mirror: '+str(p))
    s = p.read_text(encoding='utf-8')
    if 'function buildStage285BestGenreGuidance(' in s: raise SystemExit('Stage285 helper already exists: '+str(p))
    marker = '\nfunction buildStage275EvidenceLedLyricCraftProtocol(c,automaticStoryMode){'
    if s.count(marker) != 1: raise SystemExit('Stage276 insertion point mismatch: '+str(p))
    s = s.replace(marker, '\n'+helper+marker, 1)
    old = 'buildStage283HybridGenreGuidance(currentContext,'
    if s.count(old) != 2: raise SystemExit('Expected two Stage283 route calls in '+str(p)+', found '+str(s.count(old)))
    p.write_text(s.replace(old, 'buildStage285BestGenreGuidance(currentContext,'), encoding='utf-8')

for p in htmls:
    if not p.is_file(): raise SystemExit('Missing HTML runtime mirror: '+str(p))
    s = p.read_text(encoding='utf-8')
    if '8.5.28' not in s or 'Stage284' not in s or 'Build 128' not in s: raise SystemExit('Unexpected Stage284 HTML identity: '+str(p))
    p.write_text(s.replace('8.5.28','8.5.29').replace('Stage284','Stage285').replace('Build 128','Build 129'), encoding='utf-8')

gradle = root/'android-wrapper/app/build.gradle.kts'
s = gradle.read_text(encoding='utf-8')
s,a = re.subn(r'versionCode\s*=\s*128','versionCode = 129',s,count=1)
s,b = re.subn(r'versionName\s*=\s*"8\.5\.28"','versionName = "8.5.29"',s,count=1)
if a != 1 or b != 1: raise SystemExit('Stage285 Android identity update failed')
gradle.write_text(s,encoding='utf-8')

legacy_test=root/'tests/test-stage283-hybrid-genre-prompts.js'
if legacy_test.is_file():
    t=legacy_test.read_text(encoding='utf-8')
    t2=t.replace('buildStage283HybridGenreGuidance\\(currentContext,','buildStage285BestGenreGuidance\\(currentContext,')
    if t2==t: raise SystemExit('Stage283 route assertion was not found')
    t2=t2.replace('versionCode = 127','versionCode = 129').replace('versionName = "8.5.27"','versionName = "8.5.29"')
    t2=t2.replace('8.5.27','8.5.29').replace('8\\.5\\.27','8\\.5\\.29')
    t2=t2.replace('/Stage283/','/Stage285/').replace('Build 127','Build 129')
    legacy_test.write_text(t2,encoding='utf-8')
lyricmind_test=root/'tests/test-stage284-lyricmind-repair.js'
if lyricmind_test.is_file():
    t=lyricmind_test.read_text(encoding='utf-8')
    t=t.replace('versionCode = 128','versionCode = 129').replace('versionName = "8.5.28"','versionName = "8.5.29"')
    lyricmind_test.write_text(t,encoding='utf-8')
print('Stage285 applied: genre-specific best approaches selected; no new audit, score gate, API request or production change.')
