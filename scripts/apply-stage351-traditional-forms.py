#!/usr/bin/env python3
"""Stage351: route selected Turkish folk form through the existing lexical path."""
from pathlib import Path
import json, shutil, subprocess, sys
root=Path(sys.argv[1]).resolve()
def once(s,a,b,label):
    n=s.count(a)
    if n!=1: raise SystemExit(f'{label}: expected exactly one anchor, found {n}')
    return s.replace(a,b,1)
p=root/'tools/lyric-language-libraries/selector.js'; s=p.read_text()
s=once(s,'if (reqTradition && !folkProfile && tags.length && !tags.some(tag => tag.includes(reqTradition))','if (reqTradition && !folkProfile && !folkForm && tags.length && !tags.some(tag => tag.includes(reqTradition))','folk form retrieval filter')
p.write_text(s)
p=root/'stage288-complete-prompt-synthesis.js'; s=p.read_text()
s=once(s,"const tradition = c.tradition || c.selectedTradition || '';","""const tradition = [c.tradition, c.selectedTradition, c.subgenre_or_scene, c.subgenre, c.selectedForm, c.musicForm]
      .filter(value => typeof value === 'string' && value.trim()).join(' ');""",'Stage288 selected form context')
p.write_text(s)
# Update the browser bundle builder to preserve the existing form resolver export.
builder=root/'scripts/build-stage293-lexical-runtime.py'; build_source=builder.read_text()
old_export='if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };'
new_export='if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket };'
if old_export in build_source: build_source=build_source.replace(old_export,new_export,1)
elif new_export not in build_source: raise SystemExit('Stage293 builder export anchor mismatch')
builder.write_text(build_source)
subprocess.run([sys.executable,str(builder),str(root)],check=True)
runtime_dirs=[root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
for d in runtime_dirs:
    shutil.copy2(root/'stage288-complete-prompt-synthesis.js',d/'stage288-complete-prompt-synthesis.js')
    shutil.copy2(root/'stage293-lyric-language-libraries.js',d/'stage293-lyric-language-libraries.js')
p=root/'tools/lyric-language-libraries/README.md'; s=p.read_text()
marker='## Research method and limits'
addition="""## Stage351 folk-form routing

Stage351 uses the existing folk-form guidance and curated lexical collections while passing the user's selected subgenre/form into the existing Stage288 selector. Supported forms include Bozlak, türkü, zeybek, horon, atma türkü, maya, hoyrat, Barak, halay and karşılama/Roman. A music form, a geographic region and a named ozan/deyiş tradition are separate dimensions: selecting one must not invent a regional dialect or impersonate a named tradition. Existing TSM, Arabesk and Fantezi collections remain separate. Form guidance is contextual, never mandatory lyric wording. No new audit engine or Gemini request is introduced.

"""
s=once(s,marker,addition+marker,'Stage351 library documentation');p.write_text(s)
old=(350,'8.5.89',189);new=(351,'8.5.90',190)
old_label='8.5.89 · Stage350 · Build 189';new_label='8.5.90 · Stage351 · Build 190'
for d in [root,*runtime_dirs]:
    html=d/'index.html'; t=html.read_text()
    if old_label not in t: raise SystemExit(f'Missing Stage350 release identity in {html}')
    html.write_text(t.replace(old_label,new_label,1))
gradle=root/'android-wrapper/app/build.gradle.kts';g=gradle.read_text()
if g.count('versionCode = 189')!=1 or g.count('versionName = "8.5.89"')!=1: raise SystemExit('Unexpected Gradle version identity')
gradle.write_text(g.replace('versionCode = 189','versionCode = 190',1).replace('versionName = "8.5.89"','versionName = "8.5.90"',1))
manifests=sorted(p for p in root.rglob('BUILD_MANIFEST.json') if not any(x in {'.gradle','build','node_modules','checkpoints'} for x in p.parts))
if len(manifests)<5: raise SystemExit(f'Expected mirrored build manifests, found {len(manifests)}')
for p in manifests:
    m=json.loads(p.read_text()); ident=(m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))
    if ident!=old: raise SystemExit(f'Unexpected manifest identity {ident}: {p}')
    m['stage']=351;m['version']='8.5.90';m['phase_label']='Stage351 Turkish folk form routing: selected form, region and named tradition kept distinct'
    m.setdefault('android',{}).update(version_code=190,version_name='8.5.90',target_version_name='8.5.90',configured_version_name='8.5.90')
    m.setdefault('changes',[]).append('Stage351: selected folk subgenre/form now reaches the existing lexical selector; form filtering corrected; Stage350 behavior preserved.')
    m['stage351_traditional_form_routing']={'folk_forms':['bozlak','turku','zeybek','horon','atmaTurku','maya','hoyrat','barak','halay','karsilama'],'region_is_separate_dimension':True,'existing_lexical_collections_reused':True,'new_audit_engine':False,'additional_gemini_requests':0,'api_or_backend_changed':False,'tablet_layout_changed':False,'api_key_input_changed':False}
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
p=root/'BUILD_PACKAGE_MANIFEST_STAGE350.json';pkg=json.loads(p.read_text())
if (pkg.get('package_stage'),pkg.get('application_version'),pkg.get('android_version_code'))!=old: raise SystemExit('Unexpected Stage350 package manifest')
pkg['package_stage']=351;pkg['application_version']='8.5.90';pkg['android_version_code']=190
pkg['release_change']='Stage351: selected folk form/subgenre is passed to existing lexical selector; form, region and named tradition remain distinct.'
pkg['stage351_traditional_form_routing']={'folk_forms':['bozlak','turku','zeybek','horon','atmaTurku','maya','hoyrat','barak','halay','karsilama'],'new_audit_engine':False,'additional_gemini_requests':0,'api_or_backend_changed':False,'tablet_layout_changed':False,'api_key_input_changed':False}
newpkg=root/'BUILD_PACKAGE_MANIFEST_STAGE351.json';newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n')
for d in [*runtime_dirs,root/'android-wrapper']:
    shutil.copy2(root/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json');shutil.copy2(newpkg,d/newpkg.name)
for d in [root,*runtime_dirs]:
    m=json.loads((d/'BUILD_MANIFEST.json').read_text())
    if (m['stage'],m['version'],m['android']['version_code'])!=new: raise SystemExit(f'Manifest mirror mismatch: {d}')
    if new_label not in (d/'index.html').read_text(): raise SystemExit(f'Release identity mismatch: {d}')
if 'applicationId = "com.songdna.studio"' not in gradle.read_text(): raise SystemExit('Application ID changed')
print('PASS Stage351 patch: existing lexical selector, Stage288 context, mirrored release identity 8.5.90 / 190')
