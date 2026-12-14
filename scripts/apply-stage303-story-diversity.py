#!/usr/bin/env python3
import json,pathlib,shutil,sys
R=pathlib.Path(sys.argv[1]).resolve()
ENGINE='stage302-human-story-engine.js'
DIRS=[R,R/'www',R/'android-wrapper/app/src/main/assets',R/'android-wrapper/app/src/main/assets/www',R/'android-wrapper/app/src/main/assets-runtime/www']
MANIFESTS=[R/'BUILD_MANIFEST.json',R/'www/BUILD_MANIFEST.json',R/'android-wrapper/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json']
def main():
 e=R/ENGINE
 if not e.is_file(): raise SystemExit('Stage303 story engine missing')
 for d in DIRS:
  if not d.is_dir(): raise SystemExit('Missing runtime mirror: '+str(d))
  if d!=R: shutil.copy2(e,d/ENGINE)
 m=json.loads(MANIFESTS[0].read_text(encoding='utf-8'))
 if m.get('stage')!=302 or m.get('version')!='8.5.44' or m.get('android',{}).get('version_code')!=144 or m.get('android',{}).get('application_id')!='com.songdna.studio':
  raise SystemExit('Expected verified Stage302 release identity')
 m['stage']=303;m['version']='8.5.45'
 a=m['android'];a.update({'version_code':145,'version_name':'8.5.45','target_version_name':'8.5.45','configured_version_name':'8.5.45'})
 m['render_target']='Stage303 refines local story diversity memory and lyric prompt guidance only. No Render service, branch, environment, backend, API or deployment setting is changed.'
 m.setdefault('changes',[]).append('Stage303: add semantic event/relationship/conflict/choice/outcome diversity scoring and soft cooldowns for repeated concrete motifs found in successfully delivered automatic lyrics.')
 m['stage303_story_diversity']={'engine':ENGINE,'engine_version':2,'memory_key':'melodydna_stage302_story_concepts_v1','semantic_dimensions':['human event','relationship dynamic','conflict mechanism','character choice','outcome','narrative lens','human stakes','point of view'],'motif_cooldown':'advisory; only repeated motifs in recent delivered automatic lyrics','custom_user_story_preserved':True,'generation_api_calls_added':0}
 for p in MANIFESTS:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\\n',encoding='utf-8')
 gp=R/'android-wrapper/app/build.gradle.kts';g=gp.read_text(encoding='utf-8')
 if 'versionCode = 144' not in g or 'versionName = "8.5.44"' not in g:raise SystemExit('Expected Stage302 Gradle identity')
 g=g.replace('versionCode = 144','versionCode = 145',1).replace('versionName = "8.5.44"','versionName = "8.5.45"',1);gp.write_text(g,encoding='utf-8')
 for d in DIRS:
  p=d/'index.html';t=p.read_text(encoding='utf-8').replace('8.5.44','8.5.45').replace('Stage302','Stage303').replace('Build 144','Build 145');p.write_text(t,encoding='utf-8')
 package={'package_stage':303,'application_version':'8.5.45','android_version_code':145,'application_id':'com.songdna.studio','source_base':{'stage':301,'workflow_run_id':49282851515,'source_zip_sha256':'47fbb5fd7c6548a979f34652c1e8573d6439cebf9d6c44559b2f1c542474423b'},'story_diversity':{'engine_file':ENGINE,'engine_version':2,'semantic_dimensions':['event','relationship','conflict','choice','outcome','lens','stakes','point of view'],'recent_motif_cooldown':'soft/advisory, based on successful automatic lyrics only','custom_story_route':'preserved','additional_generation_api_calls':0},'render_deployment':{'changed':False,'deployed':False}}
 (R/'BUILD_PACKAGE_MANIFEST_STAGE303.json').write_text(json.dumps(package,ensure_ascii=False,indent=2)+'\\n',encoding='utf-8')
 print('PASS Stage303 semantic story diversity overlay; five runtime mirrors synchronized.')
if __name__=='__main__':main()
