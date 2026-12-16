'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const memory=new Map();
global.localStorage={getItem:k=>memory.has(k)?memory.get(k):null,setItem:(k,v)=>memory.set(k,String(v)),removeItem:k=>memory.delete(k)};
const engine=require('../stage315-editorial-story-engine.js');
require('../stage288-complete-prompt-synthesis.js');
test.beforeEach(()=>{memory.clear();engine.reset()});

test('Stage318 adds three balanced story-loop axes with twelve options each',()=>{
  for(const key of ['narrativeMode','emotionalRegister','dramaticMovement'])assert.equal(engine.axes[key].length,12);
  assert.deepEqual(engine.storyLoopAxes,['narrativeMode','emotionalRegister','dramaticMovement']);
  assert.equal(engine.storyLoopCooldown,5);
});

test('narrative form, emotional register and dramatic movement do not repeat within five delivered selections when alternatives exist',()=>{
  const seen={narrativeMode:[],emotionalRegister:[],dramaticMovement:[]};
  for(let i=0;i<7;i++){
    const s=engine.prepare({explicitCategory:i%2?'nonLove':'love'});
    for(const k of Object.keys(seen)){
      assert.ok(!seen[k].includes(s.axes[k]),k+' repeated inside cooldown: '+s.axes[k]);
      seen[k].push(s.axes[k]);
    }
    assert.equal(engine.commit({selection:s,title:'Song '+i,lyrics:'Delivered lyric '+i}),true);
    for(const k of Object.keys(seen))if(seen[k].length>5)seen[k].shift();
  }
});

test('automatic writer brief uses the loop as optional cues and does not impose a fixed plot',()=>{
  const s=engine.prepare({});
  for(const k of ['FORM:','FEELING:','MOVEMENT:','OPTIONAL STORY LOOP','not a checklist','Do not default to silence'])assert.ok(s.writerBrief.includes(k),k);
  assert.ok(s.writerBrief.length<1800);
});

test('custom user story overrides automatic theme and narrative template',()=>{
  const s=engine.prepare({userRequest:'Bir kadın yıllar sonra kendi müzik okulunu açıyor.'});
  assert.equal(s.custom,true);
  assert.match(s.writerBrief,/USER STORY OVERRIDE/);
  assert.match(s.writerBrief,/değiştirme/);
  assert.doesNotMatch(s.writerBrief,/OPTIONAL STORY LOOP/);
});

test('recent guidance summarizes three recent directions, remains soft and stays within 480 characters',()=>{
  for(let i=0;i<4;i++){
    const s=engine.prepare({explicitCategory:i%2?'nonLove':'love'});
    engine.commit({selection:s,title:'Song '+i,lyrics:'Delivered lyric '+i});
  }
  const g=engine.guidance(engine.prepare({}));
  assert.ok(g.length<=480);
  assert.match(g,/recent selected directions/);
  assert.match(g,/lyric use unknown/);
  assert.match(g,/Soft hint/);
  assert.match(g,/Never force novelty/);
});

test('story-loop similarity weighs narrative form and emotional movement',()=>{
  const a={axes:{narrativeMode:'A',emotionalRegister:'B',dramaticMovement:'C'}};
  const b={axes:{narrativeMode:'A',emotionalRegister:'B',dramaticMovement:'C'}};
  const c={axes:{narrativeMode:'X',emotionalRegister:'Y',dramaticMovement:'Z'}};
  assert.ok(engine.similarity(a,b)>engine.similarity(a,c));
});

test('prompt keeps one story-design section and the single existing lyrics request',()=>{
  const s=engine.prepare({});
  const prompt=global.buildStage288CompletePromptSynthesis({dna:'Melodic Trap',language:'Turkish',editorialStory:s,storyDiversityGuidance:'recent directions'},true);
  assert.equal((prompt.match(/STORY EDITORIAL DESIGN/g)||[]).length,1);
  assert.ok(prompt.includes(s.writerBrief));
  assert.ok(prompt.includes('Vary narrative form and emotional movement'));
  assert.ok(prompt.includes('Meaning, grammar and believable speech outrank rhyme'));
  assert.ok(prompt.includes('Melodic Trap'));
  assert.doesNotMatch(prompt,/story-planner API|second story planner/i);
  const app=require('node:fs').readFileSync(require('node:path').resolve(__dirname,'..','app.js'),'utf8');
  assert.match(app,/postGemini\(['"]\/api\/lyrics['"],prompt\)/);
  assert.doesNotMatch(app,/await\s+postGemini\(\s*['"]\/api\/story-plan['"]/);
});

test('user story remains authoritative and primary Music DNA remains unchanged in prompt',()=>{
  const s=engine.prepare({userRequest:'İki kardeş birlikte bir iş kuruyor.'});
  const prompt=global.buildStage288CompletePromptSynthesis({dna:'Turkish Pop',language:'Turkish',editorialStory:s,storyDiversityGuidance:'recent'},false);
  assert.match(prompt,/Preserve its people, facts, relationships, requested events and intent/);
  assert.match(prompt,/Turkish Pop is the authoritative writing identity/);
  assert.match(prompt,/USER STORY OVERRIDE/);
});

test('five active runtime copies share identical story engine, composer and release identity',()=>{
  const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..');
  const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
  for(const file of ['stage315-editorial-story-engine.js','stage288-complete-prompt-synthesis.js','index.html','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE318.json']){
    const first=fs.readFileSync(path.join(root,dirs[0],file));
    for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,file)),first,d+'/'+file);
  }
  for(const d of dirs){
    const h=fs.readFileSync(path.join(root,d,'index.html'),'utf8');
    assert.match(h,/<title>MelodiDNA 8\.5\.61 · Stage318/);
    assert.match(h,/8\.5\.61 · Stage318 · Build 161/);
  }
  const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
  assert.equal(m.stage,318);assert.equal(m.version,'8.5.61');
});

test('Android release identity and backend immutability are preserved',()=>{
  const fs=require('node:fs'),path=require('node:path'),root=path.resolve(__dirname,'..');
  const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
  const pkg=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE318.json'),'utf8'));
  assert.match(gradle,/applicationId = "com\.songdna\.studio"/);
  assert.match(gradle,/versionCode = 161/);assert.match(gradle,/versionName = "8\.5\.61"/);
  assert.equal(pkg.preserved.lyrics_api_calls_added,0);
  assert.equal(pkg.preserved.backend_changed,false);
  assert.equal(pkg.preserved.render_deployed,false);
});
