#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys

R=Path(sys.argv[1]).resolve()
OLD_VERSION='8.5.82'; NEW_VERSION='8.5.3'
OLD_STAGE=341; NEW_STAGE=342
OLD_CODE=182; NEW_CODE=183
# Release metadata only: do not modify writer prompts, engines, API behavior or scoring.
manifest_paths=[p for p in R.rglob('BUILD_MANIFEST.json') if not any(x in {'.gradle','build','node_modules'} for x in p.parts)]
if not manifest_paths: raise SystemExit('BUILD_MANIFEST.json not found')
for p in manifest_paths:
    m=json.loads(p.read_text(encoding='utf-8'))
    if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(OLD_STAGE,OLD_VERSION,OLD_CODE):
        raise SystemExit(f'Unexpected base release identity in {p}')
    m['stage']=NEW_STAGE; m['version']=NEW_VERSION
    m['phase_label']='Stage342 release identity update only; preserve all Stage341 functionality'
    m.setdefault('android',{}).update(version_code=NEW_CODE,version_name=NEW_VERSION,target_version_name=NEW_VERSION,configured_version_name=NEW_VERSION)
    m.setdefault('changes',[]).append('Stage342: release metadata only; all Stage341 runtime behavior and quality gains preserved unchanged.')
    m['stage342_release_identity_only']={'runtime_behavior_changed':False,'writer_prompt_changed':False,'quality_engines_changed':False,'api_behavior_changed':False,'base_stage':341,'base_version':'8.5.82'}
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

gradle=R/'android-wrapper/app/build.gradle.kts'
g=gradle.read_text(encoding='utf-8')
if g.count('versionCode = 182')!=1 or g.count('versionName = "8.5.82"')!=1: raise SystemExit('Unexpected Gradle base identity')
g=g.replace('versionCode = 182','versionCode = 183',1).replace('versionName = "8.5.82"','versionName = "8.5.3"',1)
gradle.write_text(g,encoding='utf-8')

old=R/'BUILD_PACKAGE_MANIFEST_STAGE341.json'
pkg=json.loads(old.read_text(encoding='utf-8'))
if (pkg.get('package_stage'),pkg.get('application_version'),pkg.get('android_version_code'))!=(OLD_STAGE,OLD_VERSION,OLD_CODE):
    raise SystemExit('Unexpected Stage341 package manifest identity')
pkg['package_stage']=NEW_STAGE; pkg['application_version']=NEW_VERSION; pkg['android_version_code']=NEW_CODE
pkg['release_change']='Stage342 release identity update only; preserves Stage341 runtime behavior and quality gains unchanged.'
pkg['stage342_release_identity_only']={'runtime_behavior_changed':False,'writer_prompt_changed':False,'quality_engines_changed':False,'api_behavior_changed':False,'base_stage':341,'base_version':'8.5.82'}
payload=json.dumps(pkg,ensure_ascii=False,indent=2)+'\n'
old.write_text(payload,encoding='utf-8')
new=R/'BUILD_PACKAGE_MANIFEST_STAGE342.json'; new.write_text(payload,encoding='utf-8')

# Update only release assertions in tests; no production logic is changed.
for f in (R/'tests').glob('test-*.js'):
    t=f.read_text(encoding='utf-8')
    t=t.replace('manifest.stage,341','manifest.stage,342').replace('m.stage,341','m.stage,342').replace('pkg.package_stage,341','pkg.package_stage,342')
    t=t.replace("version,'8.5.82'","version,'8.5.3'").replace("version, '8.5.82'","version, '8.5.3'")
    t=t.replace("application_version,'8.5.82'","application_version,'8.5.3'")
    t=t.replace('version_code,182','version_code,183').replace('version_code, 182','version_code, 183')
    t=t.replace('versionCode = 182','versionCode = 183').replace('versionName = "8.5.82"','versionName = "8.5.3"')
    t=t.replace('8\\.5\\.82','8\\.5\\.3').replace('8.5.82','8.5.3')
    t=t.replace('Stage341 · Build 182','Stage342 · Build 183').replace('Stage341','Stage342')
    f.write_text(t,encoding='utf-8')

label='8.5.82 · Stage341 · Build 182'; replacement='8.5.3 · Stage342 · Build 183'
for rel in ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']:
    p=R/rel; s=p.read_text(encoding='utf-8')
    if label not in s: raise SystemExit(f'Release label missing from {rel}')
    p.write_text(s.replace(label,replacement),encoding='utf-8')

# Synchronize manifests into every shipped runtime mirror.
for d in [R/'www',R/'android-wrapper/app/src/main/assets',R/'android-wrapper/app/src/main/assets/www',R/'android-wrapper/app/src/main/assets-runtime/www']:
    shutil.copy2(R/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json')
    shutil.copy2(old,d/'BUILD_PACKAGE_MANIFEST_STAGE341.json')
    shutil.copy2(new,d/'BUILD_PACKAGE_MANIFEST_STAGE342.json')
shutil.copy2(R/'BUILD_MANIFEST.json',R/'android-wrapper/BUILD_MANIFEST.json')
shutil.copy2(new,R/'android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE342.json')
print('PASS Stage342 metadata-only patch: 8.5.3 / Stage342 / versionCode 183')
