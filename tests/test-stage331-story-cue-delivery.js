'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const memory=new Map();
global.localStorage={getItem:k=>memory.has(k)?memory.get(k):null,setItem:(k,v)=>memory.set(k,String(v)),removeItem:k=>memory.delete(k)};
const engine=require('../stage315-editorial-story-engine.js');
require('../stage288-complete-prompt-synthesis.js');

test('automatic story axes reach the existing Stage288 STORY CAUSE seed',()=>{
 const selection=engine.prepare({explicitCategory:'nonLove'});
 const context={language:'Turkish',dna:'Emotional Trap, Melodic Rap, Cloud Rap',
  primaryMusicDna:'Emotional Trap, Melodic Rap, Cloud Rap',userStoryRequest:'',
  editorialStory:selection,storyDiversityGuidance:'recent confirmed story memory'};
 const prompt=global.buildStage288CompletePromptSynthesis(context,true);
 for(const key of ['event','relation','conflict','choice','pov','arc','dramaticMovement','ending'])
  assert.ok(selection.axes[key]&&prompt.includes(selection.axes[key]),key+' was selected but not sent to Gemini');
 assert.ok(prompt.includes(selection.storyBlueprint.premise));
 assert.match(prompt,/DOMINANT STORY SEED/);
 assert.match(prompt,/optional and subordinate to the dominant premise/);
 assert.match(prompt,/ignore any mismatch/);
 assert.match(prompt,/what the protagonist wants/);
 assert.match(prompt,/situation, pressure, action, result/);
 assert.equal((prompt.match(/2\. STORY CAUSE:/g)||[]).length,1);
});

test('selected cues remain optional and do not replace the dominant story premise',()=>{
 const selection=engine.prepare({explicitCategory:'nonLove'});
 const prompt=global.buildStage288CompletePromptSynthesis({language:'Turkish',dna:'Boom Bap, Soul Hip-Hop',
  userStoryRequest:'',editorialStory:selection},true);
 const seed=prompt.match(/DOMINANT STORY SEED: (\{[^\n]+\})/);
 assert.ok(seed,'automatic story seed missing');
 const parsed=JSON.parse(seed[1]);
 assert.equal(parsed.premise,selection.storyBlueprint.premise);
 assert.equal(parsed.event,selection.axes.event);
 assert.equal(parsed.relationship,selection.axes.relation);
 assert.equal(parsed.conflict,selection.axes.conflict);
 assert.equal(parsed.choice,selection.axes.choice);
 assert.equal(parsed.pointOfView,selection.axes.pov);
 assert.equal(parsed.characterArc,selection.axes.arc);
 assert.equal(parsed.dramaticMovement,selection.axes.dramaticMovement);
 assert.equal(parsed.ending,selection.axes.ending);
});

test('user-provided story remains authoritative and receives no automatic story seed',()=>{
 const request='İki kardeş annelerinin bakımını paylaşmakta anlaşmazlık yaşıyor.';
 const selection=engine.prepare({userRequest:request});
 const prompt=global.buildStage288CompletePromptSynthesis({language:'Turkish',dna:'Turkish Pop',
  userStoryRequest:request,editorialStory:selection},false);
 assert.match(prompt,/No automatic seed/);
 assert.doesNotMatch(prompt,/DOMINANT STORY SEED/);
});

test('Stage331 changes only the existing prompt owner and makes no extra request',()=>{
 const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..');
 const source=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.match(source,/const selectedAxes=selectedStory\.axes/);
 assert.match(source,/optional and subordinate to the dominant premise/);
 assert.doesNotMatch(source,/fetch\s*\(|postGemini\s*\(|\/api\//);
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/postGemini\('\/api\/lyrics',prompt\)/);
 assert.doesNotMatch(app,/postGemini\('\/api\/lyrics',.*storyBlueprint/);
});

test('Stage331 release identity and all five runtime prompt mirrors agree',()=>{
 const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..');
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 const first=fs.readFileSync(path.join(root,dirs[0],'stage288-complete-prompt-synthesis.js'));
 for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,'stage288-complete-prompt-synthesis.js')),first,d);
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(m.stage,331);assert.equal(m.version,'8.5.73');assert.equal(m.android.version_code,173);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 173/);assert.match(g,/versionName = "8\.5\.73"/);
});
