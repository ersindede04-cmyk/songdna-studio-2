'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const memory=new Map();
global.localStorage={getItem:k=>memory.has(k)?memory.get(k):null,setItem:(k,v)=>memory.set(k,String(v)),removeItem:k=>memory.delete(k)};
const story=require('../stage315-editorial-story-engine.js');
require('../stage288-complete-prompt-synthesis.js');
const lyricmind=require('../lyrics-coherence-engine.js');

test('generation prompt carries all five causal checks without forcing a fixed plot',()=>{
 for(const category of ['love','nonLove']){
  const selection=story.prepare({explicitCategory:category});
  const prompt=global.buildStage288CompletePromptSynthesis({language:'Turkish',dna:'Emotional Trap, Melodic Rap',primaryMusicDna:'Emotional Trap, Melodic Rap',userStoryRequest:'',editorialStory:selection,storyDiversityGuidance:'recent story evidence'},true);
  for(const marker of ['OPENING EVENT','CONFLICT','DEVELOPMENT','DECISION REASON','OUTCOME'])assert.ok(prompt.includes(marker),category+' missing '+marker);
  assert.ok(prompt.includes('six selected story cues are optional and subordinate to the premise'));
  assert.ok(prompt.includes('Do not force plots onto portraits, dance vocals or emotional moments'));
  assert.ok(prompt.includes('avoid default reconciliation, self-liberation or new-start arcs'));
  assert.ok(prompt.includes('clear final position completes an intentional open ending'));
  assert.ok(prompt.length<5500,'unexpected prompt growth: '+prompt.length);
 }
});

test('LYRICMIND and its independent second opinion inherit the same five-point story audit',()=>{
 const lyrics=['[Verse 1]','İlk gün herkes başka bir şey söyledi.','[Chorus]','Bu kez kararımı kendim verdim.','[Verse 2]','Gerçeği öğrendim ve geri dönmedim.'].join('\n');
 const context={language:'Turkish',dna:'Melodic Rap',songTheme:'Aşk dışı bir vicdan hikâyesi'};
 const prompt=lyricmind.buildAuditPrompt(context,lyrics);
 const independent=lyricmind.buildIndependentReviewPrompt(context,lyrics);
 for(const marker of ['OPENING EVENT','CONFLICT','DEVELOPMENT','DECISION REASON','OUTCOME']){
  assert.ok(prompt.includes(marker),'LYRICMIND missing '+marker);
  assert.ok(independent.includes(marker),'independent review missing '+marker);
 }
 assert.ok(prompt.includes('Judge what the lyrics actually communicate, not what the plan merely contains'));
 assert.ok(prompt.includes('Do not require a happy ending'));
 assert.ok(prompt.includes('do not invent a plot requirement'));
 assert.ok(prompt.includes('MANDATORY LINE-BY-LINE REVIEW LEDGER'));
});

test('five-point story integrity adds no Gemini call, endpoint, engine or delivery gate',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 const prompt=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 const audit=fs.readFileSync(path.join(root,'lyrics-coherence-engine.js'),'utf8');
 assert.ok(!prompt.includes('fetch(')&&!prompt.includes('postGemini(')&&!prompt.includes('/api/'));
 assert.ok(!audit.includes('fetch(')&&!audit.includes('postGemini(')&&!audit.includes('/api/'));
 assert.ok(app.includes("postGemini('/api/lyrics',prompt)"));
 assert.ok(app.includes("postGemini('/api/lyrics-audit'"));
 assert.ok(!app.includes('storyCausalityScore <')&&!app.includes('storyIntegrityGate')&&!app.includes('automaticStoryRewrite'));
});

test('Stage333 prompt, audit and release mirrors are synchronized',()=>{
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const file of ['stage288-complete-prompt-synthesis.js','lyrics-coherence-engine.js','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE333.json','index.html']){
  const source=fs.readFileSync(path.join(root,file));
  for(const d of dirs)assert.deepEqual(fs.readFileSync(path.join(root,d,file)),source,d+'/'+file);
 }
 const manifest=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(manifest.stage,333);assert.equal(manifest.version,'8.5.74');assert.equal(manifest.android.version_code,174);
 const pkg=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE333.json'),'utf8'));
 assert.equal(pkg.package_stage,333);assert.equal(pkg.application_version,'8.5.74');assert.equal(pkg.android_version_code,174);
 const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.ok(gradle.includes('versionCode = 174'));assert.ok(gradle.includes('versionName = "8.5.74"'));
});
