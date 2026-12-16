#!/usr/bin/env python3
"""Stage322: install the single-owner Styles prompt composer."""
from pathlib import Path
import json,shutil,sys
root=Path(sys.argv[1]).resolve()
m=json.loads((root/'BUILD_MANIFEST.json').read_text())
if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(321,'8.5.64',164):
 raise SystemExit('Expected exact Stage321 source')
dirs=[root,root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
if not all(d.is_dir() for d in dirs):raise SystemExit('Runtime mirror missing')
composer=root/'stage322-style-prompt-composer.js'
if not composer.is_file():raise SystemExit('Stage322 style composer missing')
for d in dirs[1:]:shutil.copy2(composer,d/composer.name)
for d in dirs:
 p=d/'index.html';s=p.read_text()
 anchor='<script src="stage297-turkish-melody-grammar.js" defer></script>'
 if 'stage322-style-prompt-composer.js' in s:raise SystemExit('Stage322 script already loaded')
 if anchor not in s:raise SystemExit('Stage297 script anchor missing')
 p.write_text(s.replace(anchor,anchor+'<script src="stage322-style-prompt-composer.js" defer></script>',1))
gpath=root/'android-wrapper/app/build.gradle.kts';g=gpath.read_text()
if 'versionCode = 164' not in g or 'versionName = "8.5.64"' not in g:raise SystemExit('Gradle Stage321 identity missing')
gpath.write_text(g.replace('versionCode = 164','versionCode = 165',1).replace('versionName = "8.5.64"','versionName = "8.5.65"',1))
mpaths=[root/'BUILD_MANIFEST.json',root/'www/BUILD_MANIFEST.json',root/'android-wrapper/BUILD_MANIFEST.json',root/'android-wrapper/app/src/main/assets/BUILD_MANIFEST.json',root/'android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json',root/'android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json']
m=json.loads(mpaths[0].read_text());m.update(stage=322,version='8.5.65',phase_label='Single-owner Styles prompt and resolved Music DNA composer')
m.setdefault('android',{}).update(version_code=165,version_name='8.5.65',target_version_name='8.5.65',configured_version_name='8.5.65')
m['render_target']='Stage322 client-side Styles prompt composer only. Backend Stage254 is separate; no Render deployment.'
m.setdefault('changes',[]).extend([
 'Stage322: replace the 21-layer Styles prompt wrapper chain at runtime with one canonical Styles composer loaded after app.js.',
 'Stage322: send the resolved Styles draft plus one compact Music DNA selection snapshot and only complementary profile guidance.',
 'Stage322: exclude SmartProductionCoordinator lyric/story instructions, duplicate integrated-production prose, compatibility/audit reports and repeated manual checks from the Styles generation request.',
 'Stage322: preserve primary Music DNA, BPM, song language, vocal roles, ad-lib/effects choices, fusion, region, exclusions, selected production layers, section plan and production elements.',
 'Stage322: one existing /api/style call remains; no additional Gemini calls, backend changes or Render deployment.'
])
for p in mpaths:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
pkg=json.loads((root/'BUILD_PACKAGE_MANIFEST_STAGE321.json').read_text())
pkg.update(package_stage=322,application_version='8.5.65',android_version_code=165,base_stage=321,focus='Single-owner Styles prompt and resolved Music DNA composer')
pkg['preserved'].update({'single_styles_request':True,'primary_music_dna_authoritative':True,'selected_layers_preserved':True,'smart_production_lyrics_rules_in_styles':False,'additional_gemini_calls':0,'backend_changed':False,'render_changed':False,'render_deployed':False})
pkg['verification'].update({'node_tests':'pending CI','android_debug_apk':'pending CI','physical_device_install':'not tested','real_gemini_styles_quality':'requires live controlled generation tests'})
for d in [root,*dirs[1:],root/'android-wrapper']:(d/'BUILD_PACKAGE_MANIFEST_STAGE322.json').write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n')
for d in dirs:
 p=d/'index.html';s=p.read_text()
 if 'MelodiDNA 8.5.64 · Stage321' not in s or '8.5.64 · Stage321 · Build 164' not in s:raise SystemExit('Unexpected release identity: '+str(p))
 p.write_text(s.replace('MelodiDNA 8.5.64 · Stage321','MelodiDNA 8.5.65 · Stage322',1).replace('8.5.64 · Stage321 · Build 164','8.5.65 · Stage322 · Build 165',1))
print('Stage322 Styles prompt composer transformation completed.')
