#!/usr/bin/env python3
"""Stage282: evidence-led natural speech, song-specific hooks and section purpose."""
from pathlib import Path
import re,sys
root=Path(sys.argv[1])
apps=[root/'app.js',root/'www/app.js',root/'android-wrapper/app/src/main/assets/app.js',root/'android-wrapper/app/src/main/assets/www/app.js',root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls=[root/'index.html',root/'www/index.html',root/'android-wrapper/app/src/main/assets/index.html',root/'android-wrapper/app/src/main/assets/www/index.html',root/'android-wrapper/app/src/main/assets-runtime/www/index.html']
for p in apps:
 s=p.read_text(encoding='utf-8')
 start=s.index('function buildStage281LanguageHookGenreConsistencyGuidance(')
 end=s.index('\nfunction buildStage276GenreAwareLyricFitProtocol(',start)
 part=s[start:end]
 old=" return base+'\\n\\nSTAGE281 — NATURAL LANGUAGE, DISTINCTIVE HOOK AND GENRE CONSISTENCY\\n'+natural+'\\n'+hook+'\\n'+coherence+'\\n'+genre+'\\n'+guard;"
 new=""" const stage282='STAGE282 — NATURAL SPEECH AND SECTION PURPOSE: First express each thought in plain, idiomatic language; only then shape it for rhyme, melody or flow. Check exact word pairing, verb-object relation, suffixes, pronoun reference and spoken stress. Grammatical wording is not automatically natural. If a line sounds unlike something this narrator would genuinely say, rebuild the thought rather than decorating it with another metaphor. Keep each image in one coherent scene and make its plain meaning clear.\\\\n'+
 'SECTION PURPOSE: A verse adds a revealing detail, event or changed understanding when the brief is narrative. A pre-chorus creates a genuine lift or unresolved thought. The chorus distils a specific contradiction, choice or consequence belonging to this song; reject a hook that could transfer unchanged to unrelated songs. A bridge changes perspective, decision or emotional position, not merely states a general moral. For a mood piece, chant or portrait, do not force plot or conventional section functions. Preserve primary Music DNA, vocal cadence, groove, BPM, arrangement and vocal roles; secondary tags remain layers only. No forced rhyme, equal line lengths, extra API call, score gate, blocking, automatic full-song rewrite or third output.';
 return base+'\\n\\nSTAGE281 — NATURAL LANGUAGE, DISTINCTIVE HOOK AND GENRE CONSISTENCY\\n'+natural+'\\n'+hook+'\\n'+coherence+'\\n'+genre+'\\n'+guard+'\\n\\n'+stage282;"""
 if part.count(old)!=1: raise SystemExit('Stage281 return marker mismatch: '+str(p))
 p.write_text(s[:start]+part.replace(old,new,1)+s[end:],encoding='utf-8')
for p in htmls:
 s=p.read_text(encoding='utf-8')
 if '8.5.25' not in s or 'Stage281' not in s or 'Build 125' not in s: raise SystemExit('Unexpected HTML release identity: '+str(p))
 p.write_text(s.replace('8.5.25','8.5.26').replace('Stage281','Stage282').replace('Build 125','Build 126'),encoding='utf-8')
g=root/'android-wrapper/app/build.gradle.kts'; s=g.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\s*=\s*125','versionCode = 126',s,count=1)
s,b=re.subn(r'versionName\s*=\s*"8\.5\.25"','versionName = "8.5.26"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Android version update failed')
g.write_text(s,encoding='utf-8')
print('Stage282 implementation applied to five app mirrors, three HTML mirrors and Android identity.')
