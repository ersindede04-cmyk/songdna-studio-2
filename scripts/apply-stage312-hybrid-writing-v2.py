#!/usr/bin/env python3
"""Apply Stage312 source changes and synchronize Android/web runtime copies."""
from pathlib import Path
import base64, gzip, json, shutil, subprocess, sys

root = Path(sys.argv[1]).resolve()
here = Path(__file__).resolve().parent
encoded = ''.join((here / name).read_text(encoding='ascii').strip() for name in (
    'stage312-overlay-small.part1a.b64',
    'stage312-overlay-small.part1b.b64',
    'stage312-overlay-small.part2.b64',
))
patch = gzip.decompress(base64.b64decode(encoded))
result = subprocess.run(['patch', '-p1', '--forward', '--batch'], cwd=root, input=patch,
                        stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
if result.returncode:
    print(result.stdout.decode('utf-8', 'replace'))
    raise SystemExit(result.returncode)
print(result.stdout.decode('utf-8', 'replace'))

mirrors = [root / 'www', root / 'android-wrapper/app/src/main/assets',
           root / 'android-wrapper/app/src/main/assets/www',
           root / 'android-wrapper/app/src/main/assets-runtime/www']
for directory in mirrors:
    directory.mkdir(parents=True, exist_ok=True)
    for name in ('stage287-compact-human-songwriting.js', 'stage288-complete-prompt-synthesis.js',
                 'stage302-human-story-engine.js'):
        shutil.copy2(root / name, directory / name)

manifest = json.loads((root / 'BUILD_MANIFEST.json').read_text(encoding='utf-8'))
if manifest.get('stage') != 311 or manifest.get('version') != '8.5.54' or manifest.get('android', {}).get('version_code') != 154:
    raise SystemExit('Unexpected source baseline; expected Stage311 / 8.5.54 / versionCode 154')
manifest['stage'] = 312
manifest['version'] = '8.5.55'
manifest['phase_label'] = 'Stage312 hybrid natural-writing and story-originality integration'
manifest['android'].update({'version_code': 155, 'version_name': '8.5.55',
                            'target_version_name': '8.5.55', 'configured_version_name': '8.5.55'})
manifest['render_target'] = 'Stage312 client-only lyric prompt consolidation and local story-arc variety. No backend, API route, Render service, environment, secret or deployment setting is changed.'
manifest.setdefault('changes', []).append('Stage312 activates the ordered Stage307/308 composer in the Stage287 request, restores Stage285 primary-genre recipes and Stage297 traditional grammar, removes duplicate story-brief text, balances naturalness with artistic expression, and expands coherent story arcs from 32 to 64 variants.')
manifest['stage312_hybrid_writing'] = {
    'reference_stage285_run': 49041236749, 'base_stage311_run': 49616779127,
    'active_prompt': 'Stage307 ordered composer + Stage308 conditional melodic chorus',
    'genre_recipes': 'Seven historically tested Stage285 primary-Music-DNA recipes; Stage292 fallback; Stage297 tradition-specific grammar',
    'naturalness': 'Meaning and idiomatic language first, without flattening artistic expression',
    'story_arc_variants': {'before': 32, 'after': 64},
    'preserved': ['16+16 love/non-love cycle', '48 scene actions', '90 optional detail ideas', '16-success soft cooldown', 'manual topic priority', 'single lyrics request', 'user-controlled section editing'],
    'additional_gemini_calls': 0, 'backend_changed': False, 'render_changed': False
}
canonical = json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
(root / 'BUILD_MANIFEST.json').write_text(canonical, encoding='utf-8')
for directory in [root, *mirrors, root / 'android-wrapper']:
    (directory / 'BUILD_MANIFEST.json').write_text(canonical, encoding='utf-8')

html_files = [root / 'index.html', root / 'www/index.html',
              root / 'android-wrapper/app/src/main/assets/index.html',
              root / 'android-wrapper/app/src/main/assets/www/index.html',
              root / 'android-wrapper/app/src/main/assets-runtime/www/index.html']
for file in html_files:
    content = file.read_text(encoding='utf-8').replace('8.5.54', '8.5.55').replace('Stage311', 'Stage312').replace('Build 154', 'Build 155')
    file.write_text(content, encoding='utf-8')

gradle = root / 'android-wrapper/app/build.gradle.kts'
content = gradle.read_text(encoding='utf-8')
if 'versionCode = 154' not in content or 'versionName = "8.5.54"' not in content:
    raise SystemExit('Unexpected Gradle release identity')
content = content.replace('versionCode = 154', 'versionCode = 155', 1).replace('versionName = "8.5.54"', 'versionName = "8.5.55"', 1)
gradle.write_text(content, encoding='utf-8')

package = {
    'package_stage': 312, 'application_version': '8.5.55', 'android_version_code': 155,
    'application_id': 'com.songdna.studio',
    'source_base': {'stage': 311, 'workflow_run_id': 49616779127,
        'source_zip_sha256': 'b881ba18b0288c941b9be02dd5096837becf8826cd801e3ec0244a0778691e40',
        'apk_sha256': 'd977913c4f72d2e31cc4c66532be6d5261542d87f6b7d85aee780bcb644c219c'},
    'prompt_architecture': {
        'active_composer': 'Stage307 ordered prompt + Stage308 conditional chorus editorial',
        'genre_recipes': 'Stage285 historically tested primary Music DNA recipes for seven benchmark genres',
        'naturalness': 'Stage285 native-language clarity and meaning priority, balanced with non-flat artistic expression',
        'story_engine': 'Stage302/310 coherent event arcs expanded from 32 to 64; Stage311 scene-action and soft detail cooldown preserved',
        'prompt_calls': 1, 'extra_planner': False, 'score_gate': False, 'automatic_full_song_rewrite': False},
    'preserved': {'primary_music_dna': True, 'user_story_priority': True, '32_slot_love_nonlove_cycle': True,
        'stage311_scene_actions': True, 'stage311_optional_detail_memory': True, 'user_selected_section_editing': True,
        'render_changed': False, 'backend_changed': False}
}
(root / 'BUILD_PACKAGE_MANIFEST_STAGE312.json').write_text(json.dumps(package, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('Stage312 hybrid-writing overlay, release identity and runtime mirrors applied.')
