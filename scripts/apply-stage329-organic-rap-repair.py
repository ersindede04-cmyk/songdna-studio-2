#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys
root=Path(sys.argv[1]).resolve()
p=root/'stage288-complete-prompt-synthesis.js'
s=p.read_text(encoding='utf-8')
old="""    }else if(/boom bap|soul hip.?hop/.test(key)){
      selected='STAGE274 — BOOM BAP / SOUL HIP-HOP:"""
new="""    }else if(/organic rap/.test(key)||(/boom bap/.test(key)&&/soul hip.?hop/.test(key)&&/organic drums/.test(key)&&/warm bass/.test(key)&&/melodic rap/.test(key))){
      selected='STAGE329 — ORGANIC RAP: Write with a grounded, conversational rap voice over the selected organic Boom Bap / Soul Hip-Hop identity. Keep the flow rhythmically alive but unforced; use natural spoken phrasing, purposeful internal rhythm and clear thought progression. Let observations, choices and human tensions carry the verse. Keep the vocal writing rap-led and warm, not automatically sung or emotionally inflated. Do not drift into Drill aggression, trap bravado, cloud-rap abstraction or dense melodic-trap phrasing unless the user explicitly selects those elements. Rhyme must never bend grammar or meaning.';
    }else if(/boom bap|soul hip.?hop/.test(key)){
      selected='STAGE274 — BOOM BAP / SOUL HIP-HOP:"""
if s.count(old)!=1: raise SystemExit('Organic Rap recipe insertion anchor mismatch')
s=s.replace(old,new,1)
old="""    if (/boom bap|soul hip hop/.test(p)) return 'boomBap';
    if (/melodic rap|organic rap|dark rap|turkish rap|hip hop|hiphop|turkish r b|r b/.test(p)) return 'rap';"""
new="""    if (/organic rap/.test(p)||(/boom bap/.test(p)&&/soul hip hop/.test(p)&&/organic drums/.test(p)&&/warm bass/.test(p)&&/melodic rap/.test(p))) return 'organicRap';
    if (/boom bap|soul hip hop/.test(p)) return 'boomBap';
    if (/melodic rap|dark rap|turkish rap|hip hop|hiphop|turkish r b|r b/.test(p)) return 'rap';"""
if s.count(old)!=1: raise SystemExit('Classifier insertion anchor mismatch')
s=s.replace(old,new,1)
old="""    rap: 'Use an individual conversational voice, varied cadence and purposeful internal rhythm. Ground the verse in meaningful observations; let wordplay serve the thought, not become a rhyme display.',
    boomBap:"""
new="""    organicRap: 'Use a warm, organic, rap-led conversational voice with natural cadence, purposeful internal rhythm and clear thought progression. Keep the performance grounded and human; do not default to trap aggression, cloud-rap abstraction or a highly sung melodic delivery.',
    rap: 'Use an individual conversational voice, varied cadence and purposeful internal rhythm. Ground the verse in meaningful observations; let wordplay serve the thought, not become a rhyme display.',
    boomBap:"""
if s.count(old)!=1: raise SystemExit('Lens insertion anchor mismatch')
s=s.replace(old,new,1)
p.write_text(s,encoding='utf-8')

manifest_files=[x for x in root.rglob('BUILD_MANIFEST.json') if not any(z in {'.gradle','build','node_modules'} for z in x.parts)]
m0=json.loads((root/'BUILD_MANIFEST.json').read_text(encoding='utf-8'))
if (m0.get('stage'),m0.get('version'),m0.get('android',{}).get('version_code'))!=(328,'8.5.71',171): raise SystemExit('Unexpected Stage328 base')
for f in manifest_files:
 m=json.loads(f.read_text(encoding='utf-8'))
 if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(328,'8.5.71',171): raise SystemExit('Unexpected release identity: '+str(f))
 m['stage']=329; m['version']='8.5.72'; m['phase_label']='Organic Rap identity repair'
 m.setdefault('android',{}).update(version_code=172,version_name='8.5.72',target_version_name='8.5.72',configured_version_name='8.5.72')
 m['render_target']='Stage329 client-side primary Music DNA routing repair only. Backend unchanged; no Render deployment.'
 m.setdefault('changes',[]).append('Stage329: route Organic Rap to its own lyric-writing preset before Boom Bap/Soul Hip-Hop matching; preserve all other genre presets and Gemini request count.')
 m['stage329_quality_fixes']={'organic_rap_has_distinct_preset':True,'organic_rap_precedes_boom_bap_match':True,'boom_bap_preset_preserved':True,'other_genre_presets_preserved':True,'additional_gemini_calls':0,'new_prompt_layers':0,'new_validator_or_filter':False,'music_dna_audio_parameters_changed':False,'backend_changed':False,'render_deployed':False}
 f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
gradle=root/'android-wrapper/app/build.gradle.kts'; g=gradle.read_text(encoding='utf-8')
if 'versionCode = 171' not in g or 'versionName = "8.5.71"' not in g: raise SystemExit('Unexpected Gradle base')
gradle.write_text(g.replace('versionCode = 171','versionCode = 172',1).replace('versionName = "8.5.71"','versionName = "8.5.72"',1),encoding='utf-8')
pkg=json.loads((root/'BUILD_PACKAGE_MANIFEST_STAGE328.json').read_text(encoding='utf-8'))
pkg.update(package_stage=329,application_version='8.5.72',android_version_code=172,base_stage=328,focus='Give Organic Rap a distinct writing preset and prevent accidental Boom Bap preset capture')
pkg.setdefault('preserved',{}).update({'stage328_semantic_memory_active':True,'stage328_natural_language_guidance_preserved':True,'all_non_organic_rap_genre_presets_preserved':True,'additional_gemini_calls':0,'new_prompt_layers':0,'new_validator_or_filter':False,'backend_changed':False,'render_changed':False,'render_deployed':False})
pkg.setdefault('verification',{}).update({'genre_routing_tests':'pending CI','android_debug_apk':'pending CI','real_gemini_quality':'requires matched live Organic Rap / Boom Bap generations','physical_device_install':'not tested'})
(root/'BUILD_PACKAGE_MANIFEST_STAGE329.json').write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Retarget inherited release-identity assertions while preserving their behavioural coverage.
for f in (root/'tests').glob('test-stage*.js'):
    t=f.read_text(encoding='utf-8')
    if not any(marker in t.lower() for marker in ['release identity','runtime mirrors','runtime copies']):
        continue
    t=t.replace('Stage328 release identity','Stage329 release identity')
    t=t.replace('Stage328 is synchronized','Stage329 is synchronized')
    t=t.replace('Stage328 release','Stage329 release')
    t=t.replace('Stage328 · Build','Stage329 · Build')
    t=t.replace('stage,328','stage,329').replace('stage, 328','stage, 329')
    t=t.replace("version,'8.5.71'", "version,'8.5.72'")
    t=t.replace('version_code,171','version_code,172').replace('version_code, 171','version_code, 172')
    t=t.replace('versionCode = 171','versionCode = 172')
    t=t.replace('8'+chr(92)+'.5'+chr(92)+'.71','8'+chr(92)+'.5'+chr(92)+'.72')
    t=t.replace('8.5.71','8.5.72').replace('Build 171','Build 172')
    t=t.replace('BUILD_PACKAGE_MANIFEST_STAGE328.json','BUILD_PACKAGE_MANIFEST_STAGE329.json')
    t=t.replace('package_stage,328','package_stage,329').replace('android_version_code,171','android_version_code,172')
    f.write_text(t,encoding='utf-8')
mirrors=[root,root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
for d in mirrors:
 if not d.is_dir(): raise SystemExit('Missing runtime mirror '+str(d))
 if (root/'stage288-complete-prompt-synthesis.js').resolve()!=(d/'stage288-complete-prompt-synthesis.js').resolve(): shutil.copy2(root/'stage288-complete-prompt-synthesis.js',d/'stage288-complete-prompt-synthesis.js')
 if (root/'BUILD_MANIFEST.json').resolve()!=(d/'BUILD_MANIFEST.json').resolve(): shutil.copy2(root/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json')
 if (root/'BUILD_PACKAGE_MANIFEST_STAGE329.json').resolve()!=(d/'BUILD_PACKAGE_MANIFEST_STAGE329.json').resolve(): shutil.copy2(root/'BUILD_PACKAGE_MANIFEST_STAGE329.json',d/'BUILD_PACKAGE_MANIFEST_STAGE329.json')
 h=(d/'index.html').read_text(encoding='utf-8').replace('8.5.71','8.5.72').replace('Stage328','Stage329').replace('Build 171','Build 172')
 (d/'index.html').write_text(h,encoding='utf-8')
print('PASS Stage329 Organic Rap routing and release identity 8.5.72 / 172')
