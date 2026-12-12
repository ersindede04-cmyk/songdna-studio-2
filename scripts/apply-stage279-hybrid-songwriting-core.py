#!/usr/bin/env python3
"""Apply Stage279's evidence-led, profile-specific hybrid songwriting layer."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
apps = [root/'app.js', root/'www/app.js', root/'android-wrapper/app/src/main/assets/app.js', root/'android-wrapper/app/src/main/assets/www/app.js', root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls = [root/'index.html', root/'www/index.html', root/'android-wrapper/app/src/main/assets/index.html', root/'android-wrapper/app/src/main/assets/www/index.html', root/'android-wrapper/app/src/main/assets-runtime/www/index.html']
helper = r'''function buildStage279HybridLyricWritingGuidance(c,automaticStoryMode){
 const base=buildStage278LyricWritingGuidance(c,automaticStoryMode);
 const dna=String(c.dna||'')+' '+String(c.style||'')+' '+String(c.primaryMusicDna||'')+' '+String(c.musicDNA||'');
 const key=dna.toLowerCase();
 const isAfro=/organic afro|afro house|afro-house|african dance|vocal afro/.test(key);
 if(isAfro)return base;
 let focused='';
 if(/modern trap|\bdrill\b|dark trap/.test(key)){
  focused=[
   'STAGE279 — MODERN TRAP / DRILL PRECISION: Keep the Stage270 meaning-first discipline and the existing Stage276 rhythmic identity. Build the narrator from the user’s actual premise: a recognisable motive, pressure, choice or contradiction, not a borrowed street persona or a list of genre stereotypes.',
   'Make the hook a short, unmistakable thought that only this song’s narrator could own. Let its wording grow from a concrete choice, consequence or personal point of view; reject interchangeable bravado, generic victory lines and catchphrase piles. Vary bar length, sentence shape, stress and silence to serve the thought; do not force a rhyme scheme or make every line punchline-shaped. Verse 2 advances the perspective or consequence when the brief is narrative; otherwise it adds a meaningful contrast without inventing a plot.',
   'This is a lyric adaptation only: preserve the selected language, primary Music DNA, BPM, groove, production, vocal roles and all user choices. Retain strong lines and make only the smallest necessary correction inside the existing single lyrics request.'
  ].join('\n');
 }else if(/melodic trap|emotional trap|cloud rap/.test(key)){
  focused=[
   'STAGE279 — MELODIC / EMOTIONAL TRAP PRECISION: Keep the Stage270 meaning-first discipline and the existing Stage276 rap-to-melody contrast. Let the verse sound like a believable person thinking or speaking in rhythm; let the chorus open into a clear melodic thought without turning into a generic emotional slogan.',
   'Make emotional weight come from the actual relationship, action, omission, decision or consequence in the brief. Prefer one precise, revealing detail over several abstract declarations or stacked metaphors. The chorus should contain one natural, memorable line specific to this song; the bridge, if present, must change the emotional perspective rather than restate the hook. Use varied phrase density and natural word stress, not uniform rhyme or identical line lengths.',
   'Do not force a plot into a mood piece or vignette. Preserve the selected language, primary Music DNA, BPM, groove, production, vocal roles and all user choices; retain strong lines and repair only the smallest weak passage inside the existing single lyrics request.'
  ].join('\n');
 }
 return focused?base+'\n\n'+focused:base;
}'''

for p in apps:
    s = p.read_text(encoding='utf-8')
    if 'function buildStage279HybridLyricWritingGuidance(' in s:
        raise SystemExit(f'Stage279 helper already exists: {p}')
    marker = '\nfunction buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode){'
    if s.count(marker) != 1:
        raise SystemExit(f'Expected one Stage276 insertion point in {p}')
    s = s.replace(marker, '\n' + helper + marker, 1)
    old = 'buildStage278LyricWritingGuidance(currentContext,'
    if s.count(old) != 2:
        raise SystemExit(f'Expected two Stage278 route calls in {p}, got {s.count(old)}')
    s = s.replace(old, 'buildStage279HybridLyricWritingGuidance(currentContext,')
    p.write_text(s, encoding='utf-8')

for p in htmls:
    s = p.read_text(encoding='utf-8')
    if '8.5.22' not in s or 'Stage278' not in s:
        raise SystemExit(f'Expected Stage278 identity in {p}')
    s = s.replace('8.5.22', '8.5.23').replace('Stage278', 'Stage279').replace('Build 122', 'Build 123')
    p.write_text(s, encoding='utf-8')

gradle = root/'android-wrapper/app/build.gradle.kts'
s = gradle.read_text(encoding='utf-8')
s, a = re.subn(r'versionCode\s*=\s*122', 'versionCode = 123', s, count=1)
s, b = re.subn(r'versionName\s*=\s*"8\.5\.22"', 'versionName = "8.5.23"', s, count=1)
if a != 1 or b != 1:
    raise SystemExit('Android version bump failed')
gradle.write_text(s, encoding='utf-8')

test = root/'tests/test-stage278-human-story-quality-core.js'
s = test.read_text(encoding='utf-8')
s = s.replace(r'buildStage278LyricWritingGuidance\(currentContext,', r'buildStage279HybridLyricWritingGuidance\(currentContext,')
s = s.replace(r'buildStage277LyricWritingGuidance\(currentContext,', r'buildStage278LyricWritingGuidance\(currentContext,')
test.write_text(s, encoding='utf-8')
print('Stage279 hybrid applied to five app mirrors; HTML identity and Android version updated to 8.5.23 / 123.')
