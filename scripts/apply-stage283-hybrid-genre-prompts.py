#!/usr/bin/env python3
"""Stage283: select the proven genre-specific writing approaches without changing production DNA."""
from pathlib import Path
import re, sys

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

helper = r'''function buildStage283HybridGenreGuidance(c,automaticStoryMode){
 const primary=String(c.primaryMusicDna||c.musicDNA||c.dna||c.style||'').trim();
 const key=primary.toLowerCase();
 const base=buildStage281LanguageHookGenreConsistencyGuidance(c,automaticStoryMode);
 let selected='';
 if(/organic afro|afro house|afro-house|african dance|vocal afro/.test(key)){
  selected=[
   'STAGE283 SOURCE: STAGE277 + STAGE278 — ORGANIC AFRO HOUSE. Keep the concise, cyclical vocal-writing approach: one or two emotionally grounded motifs, breathable phrases and repetition that gains meaning, energy or a fresh response. Call-and-response is optional and must fit the chosen vocal roles. Do not force long pop verses, dense rap bars or a conventional plot into a groove-led piece.',
   'Build from a believable human moment when the brief supports one; use only details that belong to this song. Let the motif evolve through subtle wording, response or emotional emphasis rather than adding unrelated scenes. Preserve the Stage270 natural-language and selective-editing quality core. Never invent African-language words, dialect, ritual phrases or cultural claims.'
  ].join('\n');
 }else if(/melodic trap|emotional trap|cloud rap/.test(key)){
  selected=[
   'STAGE283 SOURCE: STAGE270 — MELODIC / EMOTIONAL TRAP. Preserve the emotionally specific, melody-led writing identity. Verses should sound like a real person thinking or speaking, with controlled rhythmic phrasing; the refrain should open into a clear, memorable melodic thought. Let emotional intensity come from a precise human contradiction, memory, boundary or decision—not generic heartbreak slogans.',
   'Keep the emotional line coherent without forcing a cinematic plot. Use natural language before rhyme, vary line density for breath and melody, and retain strong plainspoken phrases. Do not import Drill aggression, street persona, dense punchline writing or unrelated production choices.'
  ].join('\n');
 }else if(/modern trap|\bdrill\b|dark trap/.test(key)){
  selected=[
   'STAGE283 SOURCE: STAGE270 — MODERN TRAP / DRILL. Keep the direct, rhythmically decisive voice, but let cadence grow from a believable spoken thought. Vary sentence length, stress, pauses, breath and rhythmic density. A punchline is optional; impact must come from a precise observation, contradiction, consequence or credible turn of phrase.',
   'The hook must belong to this narrator and brief, not a generic slogan about winning, loyalty, pain or dominance. Do not manufacture criminal identity, weapons, rivalries or street details. Preserve the selected primary DNA and do not let secondary tags change the genre.'
  ].join('\n');
 }else if(/melodic rap|hip.?hop|r&b/.test(key)){
  selected=[
   'STAGE283 SOURCE: STAGE282 — MELODIC RAP / HIP-HOP / R&B. Let the verse carry an individual conversational voice with varied cadence and meaningful internal rhythm. Give the melodic refrain a clearer, more open vowel flow and a memorable phrase that expresses this song’s specific human truth.',
   'Make the rap-to-melody contrast arise from phrase length, stress, breath and vocal contour—not rigid syllable counts. Verse 2 should add a changed understanding, new detail or consequence when the brief is narrative. Do not borrow Drill aggression, force punchlines into every bar, reduce characters to occupations or overfill the groove.'
  ].join('\n');
 }else if(/turkish pop|türkçe pop|turkce pop|turkish slow|slow pop/.test(key)){
  selected=[
   "STAGE274 — TURKISH POP. Stage283 adaptation of the 8+ creative production standard: preserve a clear, accessible melodic sentence and a refrain that can be understood and remembered on first hearing without becoming generic. Build the song around a specific human situation and a natural emotional turn; let the title and hook emerge from that song’s own central thought.",
   'Keep verses expressive but economical, with natural contemporary Turkish, idiomatic word pairings and spoken stress. Use a satisfying pop-section progression only when the brief supports it. Do not add rap density, forced folk diction, ornamental inversions or stock heartbreak imagery. The pop identity shapes delivery, not the story topic.'
  ].join('\n');
 }
 if(!selected)return base;
 return base+'\n\n'+selected+'\n\nSTAGE283 ISOLATION: Apply this profile only when it is the selected primary Music DNA. Secondary tags may add compatible layers but cannot trigger or replace this profile. Keep the user’s language, brief, BPM, groove, instruments, arrangement, energy, lead/backing vocal roles, ad-lib choices and Styles unchanged. This is lyric-guidance selection only: retain one existing lyrics request, Styles + Lyrics, current validation and API flow. No extra planner/API call, score gate, blocking, automatic full-song rewrite or third output.';
}'''

for p in apps:
    if not p.is_file(): raise SystemExit('Missing app runtime mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    if 'function buildStage283HybridGenreGuidance(' in s: raise SystemExit('Stage283 helper already exists: '+str(p))
    marker='\nfunction buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode){'
    if s.count(marker)!=1: raise SystemExit('Stage276 insertion point mismatch: '+str(p))
    s=s.replace(marker,'\n'+helper+marker,1)
    old='buildStage281LanguageHookGenreConsistencyGuidance(currentContext,'
    if s.count(old)!=2: raise SystemExit('Expected exactly two Stage282 route calls in '+str(p)+', found '+str(s.count(old)))
    s=s.replace(old,'buildStage283HybridGenreGuidance(currentContext,')
    p.write_text(s,encoding='utf-8')

for p in htmls:
    if not p.is_file(): raise SystemExit('Missing HTML runtime mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    if '8.5.26' not in s or 'Stage282' not in s or 'Build 126' not in s:
        raise SystemExit('Unexpected Stage282 HTML identity: '+str(p))
    p.write_text(s.replace('8.5.26','8.5.27').replace('Stage282','Stage283').replace('Build 126','Build 127'),encoding='utf-8')

g=root/'android-wrapper/app/build.gradle.kts'
s=g.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\s*=\s*126','versionCode = 127',s,count=1)
s,b=re.subn(r'versionName\s*=\s*"8\.5\.26"','versionName = "8.5.27"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Stage283 Android identity update failed')
g.write_text(s,encoding='utf-8')
print('Stage283 applied: five isolated hybrid genre groups; other primary DNA profiles retain Stage282 guidance.')
