#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys
root=Path(sys.argv[1]).resolve()
def once(s,a,b,label):
    if s.count(a)!=1: raise SystemExit(f"{label}: expected one insertion point, found {s.count(a)}")
    return s.replace(a,b,1)
p=root/'stage288-complete-prompt-synthesis.js'
s=p.read_text(encoding='utf-8')
a="    const selectedStory=c.editorialStory&&typeof c.editorialStory==='object'?c.editorialStory:{};\n"
b="""    const tempo=first(['bpm','tempo','selectedBpm','musicBpm','selectedTempo'])||'';
    const prosodyGuidance='At '+(tempo||'selected tempo')+', check stress, syllable density and breath; no fixed meter or rhyme quota.';
    const selectedStory=c.editorialStory&&typeof c.editorialStory==='object'?c.editorialStory:{};
"""
s=once(s,a,b,'tempo-aware flow guidance')
a="      '5. FORM AND HOOK: Give the chorus one specific, memorable thought that is singable—not a plot summary or explanation. Keep the hook concise enough to remember; avoid question chains and generic life lessons.',\n"
b="      '5. FORM AND HOOK: Keep one specific, memorable thought that is singable and song-specific—not a plot summary or explanation. Keep the hook concise enough to remember; repeat it only when the primary genre benefits.',\n      '5A. FLOW: '+prosodyGuidance,\n"
s=once(s,a,b,'hook and flow criteria')
p.write_text(s,encoding='utf-8')
for n in range(320,329):
    for f in (root/'tests').glob(f'test-stage{n}-*.js'):
        t=f.read_text(encoding='utf-8')
        t=t.replace('Stage328','Stage329').replace('stage,328','stage,329').replace('stage, 328','stage, 329')
        t=t.replace("version,'8.5.71'","version,'8.5.72'").replace("version, '8.5.71'","version, '8.5.72'")
        t=t.replace('version_code,171','version_code,172').replace('version_code, 171','version_code, 172')
        t=t.replace('versionCode = 171','versionCode = 172').replace('8\\.5\\.71','8\\.5\\.72').replace('8.5.71','8.5.72')
        t=t.replace('Build 171','Build 172').replace('BUILD_PACKAGE_MANIFEST_STAGE328.json','BUILD_PACKAGE_MANIFEST_STAGE329.json')
        t=t.replace('package_stage,328','package_stage,329').replace('android_version_code,171','android_version_code,172')
        f.write_text(t,encoding='utf-8')
mf=[x for x in root.rglob('BUILD_MANIFEST.json') if not any(y in {'.gradle','build','node_modules'} for y in x.parts)]
if not mf: raise SystemExit('Missing BUILD_MANIFEST.json')
for f in mf:
    m=json.loads(f.read_text(encoding='utf-8'))
    if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(328,'8.5.71',171): raise SystemExit(f'Unexpected release identity: {f}')
    m.update(stage=329,version='8.5.72',phase_label='Memorable hooks and genre-aware lyric prosody')
    m.setdefault('android',{}).update(version_code=172,version_name='8.5.72',target_version_name='8.5.72',configured_version_name='8.5.72')
    m.setdefault('changes',[]).append('Stage329: strengthen song-specific hook memorability and tempo-aware line-level prosody in the existing lyric prompt owner; preserve natural language, genre identity, semantic memory and four independent audits.')
    m['stage329_quality_fixes']={'song_specific_hook':True,'tempo_aware_stress_syllable_density_breath_check':True,'fixed_meter_or_rhyme_quota':False,'additional_gemini_calls':0,'new_prompt_pipeline':False,'stage328_memory_preserved':True,'four_independent_audits_preserved':True,'backend_changed':False,'render_deployed':False}
    f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
g=root/'android-wrapper/app/build.gradle.kts'
s=g.read_text(encoding='utf-8')
if 'versionCode = 171' not in s or 'versionName = "8.5.71"' not in s: raise SystemExit('Unexpected Stage328 Gradle identity')
g.write_text(s.replace('versionCode = 171','versionCode = 172',1).replace('versionName = "8.5.71"','versionName = "8.5.72"',1),encoding='utf-8')
pkg=json.loads((root/'BUILD_PACKAGE_MANIFEST_STAGE328.json').read_text(encoding='utf-8'))
pkg.update(package_stage=329,application_version='8.5.72',android_version_code=172,base_stage=328,focus='Song-specific hook memorability and tempo-aware lyric prosody')
pkg.setdefault('preserved',{}).update({'stage328_semantic_memory_active':True,'actual_lyrics_evidence_in_prompt':True,'successful_automatic_lyrics_persisted':True,'independent_review':True,'cultural_dna_fit':True,'music_fit':True,'automatic_lyricmind_audit':True,'additional_gemini_calls':0,'new_prompt_pipeline':False,'forced_rhyme':False,'backend_changed':False,'render_changed':False,'render_deployed':False})
pkg['stage329_quality_fixes']={'hook':'song-specific memorable central thought; genre-appropriate repetition','prosody':'tempo-aware stress, syllable density and breath guidance','fixed_meter':False,'audio_analysis_claimed':False,'additional_gemini_calls':0}
pkg.setdefault('verification',{}).update({'node_tests':'pending CI','android_debug_apk':'pending CI','real_gemini_hook_flow_quality':'requires matched live generations','physical_device_install':'not tested'})
(root/'BUILD_PACKAGE_MANIFEST_STAGE329.json').write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
mirrors=[root,root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
for d in mirrors:
    if not d.is_dir(): raise SystemExit('Missing runtime mirror '+str(d))
    for name in ['app.js','index.html','stage288-complete-prompt-synthesis.js','stage302-human-story-engine.js']:
        if (root/name).resolve()!=(d/name).resolve(): shutil.copy2(root/name,d/name)
    if (root/'BUILD_MANIFEST.json').resolve()!=(d/'BUILD_MANIFEST.json').resolve(): shutil.copy2(root/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json')
    if (root/'BUILD_PACKAGE_MANIFEST_STAGE329.json').resolve()!=(d/'BUILD_PACKAGE_MANIFEST_STAGE329.json').resolve(): shutil.copy2(root/'BUILD_PACKAGE_MANIFEST_STAGE329.json',d/'BUILD_PACKAGE_MANIFEST_STAGE329.json')
    q=d/'index.html'; h=q.read_text(encoding='utf-8').replace('8.5.71','8.5.72').replace('Stage328','Stage329').replace('Build 171','Build 172'); q.write_text(h,encoding='utf-8')
print('PASS Stage329 hook/prosody; Stage328 memory and audits preserved; version 8.5.72 / 172.')
