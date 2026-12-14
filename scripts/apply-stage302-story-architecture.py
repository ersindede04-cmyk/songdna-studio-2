#!/usr/bin/env python3
import json,pathlib,shutil,sys
R=pathlib.Path(sys.argv[1]).resolve();E='stage302-human-story-engine.js'
def once(s,a,b,n):
 c=s.count(a)
 if c!=1: raise SystemExit(f'{n}: expected 1 insertion point, found {c}')
 return s.replace(a,b,1)
def main():
 ap=R/'app.js';ip=R/'index.html';app=ap.read_text(encoding='utf-8')
 app=once(app,"currentContext.storyDomain=currentContext.storyDomain||'modern';\n currentContext.approvedStoryPlan=null;","""currentContext.storyDomain=currentContext.storyDomain||'modern';
 const stage302StoryEngine=globalThis.MelodyDnaStage302StoryEngine;
 if(!stage302StoryEngine?.create)throw new Error('Stage302 insan odaklı hikâye motoru yüklenemedi.');
 const stage302Concept=stage302StoryEngine.create({seed,domain:currentContext.storyDomain});
 currentContext.stage302StoryConcept=stage302Concept;
 currentContext.storyDiversityGuidance=[currentContext.storyDiversityGuidance||'',stage302StoryEngine.guidance()].filter(Boolean).join('\\n\\n');
 currentContext.approvedStoryPlan=null;""",'concept injection')
 old="currentContext.autoStorySeed={...seed,creativeAuthorship:'gemini',storyBrief:seed.storyBrief||('CREATIVE TERRITORY ONLY: '+String(seed.theme||seed.category||'original human story')+'. Gemini must invent a coherent story from scratch; do not force unrelated scene components.')};\n prompt=buildGeminiInstructionEnvelope('lyrics',currentContext,makeLyricsPrompt(currentContext)+'\\n\\n'+buildStage285BestGenreGuidance(currentContext,true));"
 neu="currentContext.autoStorySeed={...seed,creativeAuthorship:'gemini',storyBrief:stage302Concept.storyBrief};\n prompt=buildGeminiInstructionEnvelope('lyrics',currentContext,makeLyricsPrompt(currentContext)+'\\n\\n'+buildStage285BestGenreGuidance(currentContext,true)+'\\n\\n'+stage302Concept.writerDirective);"
 app=once(app,old,neu,'concept prompt binding')
 old="globalThis.SongDnaStoryDiversityEngine?.remember((last.context||{}).theme||'',String($('lyricsResult')?.value||normalizedOutput.text),(last.context||{}).autoStorySeed||activeAutoStorySeed,currentContext.storyDomain||'modern');}"
 neu="globalThis.SongDnaStoryDiversityEngine?.remember((last.context||{}).theme||'',String($('lyricsResult')?.value||normalizedOutput.text),(last.context||{}).autoStorySeed||activeAutoStorySeed,currentContext.storyDomain||'modern');globalThis.MelodyDnaStage302StoryEngine?.remember({concept:currentContext.stage302StoryConcept,lyrics:String($('lyricsResult')?.value||normalizedOutput.text),title:last?.title||titleMatch?.[1]||''});}"
 app=once(app,old,neu,'successful concept memory');ap.write_text(app,encoding='utf-8')
 html=ip.read_text(encoding='utf-8')
 html=once(html,'<script src="story-dna-engine.js" defer></script>','<script src="story-dna-engine.js" defer></script><script src="stage302-human-story-engine.js" defer></script>','engine registration')
 ip.write_text(html,encoding='utf-8')
 dirs=[R,R/'www',R/'android-wrapper/app/src/main/assets',R/'android-wrapper/app/src/main/assets/www',R/'android-wrapper/app/src/main/assets-runtime/www']
 for d in dirs:
  if not d.is_dir():raise SystemExit('Missing runtime mirror: '+str(d))
  for s,t in [(ap,d/'app.js'),(ip,d/'index.html'),(R/E,d/E)]:
   if s.resolve()!=t.resolve():shutil.copy2(s,t)
 mpaths=[R/'BUILD_MANIFEST.json',R/'www/BUILD_MANIFEST.json',R/'android-wrapper/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json']
 m=json.loads(mpaths[0].read_text(encoding='utf-8'))
 if m.get('stage')!=301 or m.get('version')!='8.5.43' or m.get('android',{}).get('version_code')!=143 or m.get('android',{}).get('application_id')!='com.songdna.studio':raise SystemExit('Canonical Stage301 manifest or Android identity mismatch')
 m['stage']=302;m['version']='8.5.44';a=m['android'];a.update({'version_code':144,'version_name':'8.5.44','target_version_name':'8.5.44','configured_version_name':'8.5.44'})
 gp=R/'android-wrapper/app/build.gradle.kts';g=gp.read_text(encoding='utf-8')
 if 'versionCode = 143' not in g or 'versionName = "8.5.43"' not in g:raise SystemExit('Android Gradle source is not Stage301 / 143')
 g=g.replace('versionCode = 143','versionCode = 144',1).replace('versionName = "8.5.43"','versionName = "8.5.44"',1);gp.write_text(g,encoding='utf-8')
 m['render_target']='Stage302 changes lyric story planning only. No Render service, branch, environment variable, backend, API or deployment setting is changed.'
 m.setdefault('changes',[]).append('Stage302: automatic stories now begin with a distinct human event, motive, relationship, stakes, narrator perspective and consequence; retain the existing 16 non-love / 16 paired-love rotation.')
 m['stage302_story_architecture']={'engine':E,'version':1,'cycle_source':'existing Stage237 32-production paired rotation','memory_key':'melodydna_stage302_story_concepts_v1','automatic_only':True,'custom_user_story_preserved':True,'generation_api_calls_added':0}
 for p in mpaths:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 package={'package_stage':302,'application_version':'8.5.44','android_version_code':144,'application_id':'com.songdna.studio','source_base':{'stage':301,'workflow_run_id':49282851515,'source_zip_sha256':'47fbb5fd7c6548a979f34652c1e8573d6439cebf9d6c44559b2f1c542474423b','apk_sha256':'17580934449bb464b897daeacb7cc7715d0dbf5deaa5e94a35d29362cb0bafd6'},'story_architecture':{'engine':E,'version':1,'theme_rotation':'16 non-love categories, each followed by paired love theme','focus':['central human event','character motive','relationship dynamics','human stakes','narrative perspective','consequence'],'decorative_object_selection':'not used as a story starting point','custom_user_story':'preserved','additional_generation_api_calls':0},'render_deployment':{'changed':False,'deployed':False,'note':'No Render service, branch, environment, backend or API configuration was changed.'}}
 (R/'BUILD_PACKAGE_MANIFEST_STAGE302.json').write_text(json.dumps(package,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 for d in dirs:
  p=d/'index.html';s=p.read_text(encoding='utf-8').replace('8.5.43','8.5.44').replace('Stage301','Stage302').replace('Build 143','Build 144');p.write_text(s,encoding='utf-8')
 print('PASS Stage302 applied; five runtime mirrors synchronized.')
if __name__=='__main__':main()
