'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');

test('Stage327 actual-lyric memory is loaded before the app and connected to automatic generation',()=>{
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 const engine=fs.readFileSync(path.join(root,'stage302-human-story-engine.js'),'utf8');
 const memoryScript=html.indexOf('stage302-human-story-engine.js');
 const appScript=html.indexOf('src="app.js"');
 assert.ok(memoryScript>=0&&appScript>memoryScript,'memory engine must load before app.js');
 assert.match(app,/stage327StoryMemory=globalThis\.MelodyDnaStage302StoryEngine/);
 assert.match(app,/stage327StoryMemory\?\.guidance\?\.\(\)/);
 assert.match(app,/stage327StoryMemoryConcept=automaticStoryMode\?/);
 assert.match(app,/automaticStoryMode&&normalizedOutput\.text&&currentContext\.stage327StoryMemoryConcept/);
 assert.match(app,/MelodyDnaStage302StoryEngine\?\.remember\(/);
 assert.match(engine,/RECENT ACTUAL LYRIC EVIDENCE/);
});

test('semantic avoidance compares the underlying story arc, not only props or titles',()=>{
 const engine=fs.readFileSync(path.join(root,'stage302-human-story-engine.js'),'utf8');
 assert.match(engine,/role structure, pressure-to-decision sequence or emotional resolution/);
 assert.match(engine,/different human conflict rather than another version of that arc/);
});

test('existing prompt owner enforces phrase-level naturalness, story progress and concise hooks',()=>{
 const p=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.match(p,/TURKISH PHRASE CHECK/);
 assert.match(p,/invented collocations, broken idioms, dangling phrases/);
 assert.match(p,/rewrite the whole defective line/);
 assert.match(p,/Verse 2 must change the situation/);
 assert.match(p,/not a generic moral/);
 assert.match(p,/Keep the hook concise enough to remember/);
 assert.match(p,/A different object or setting is not a different story/);
 assert.doesNotMatch(p,/postGemini\s*\(|fetch\s*\(|\/api\//);
});

test('Stage328 is synchronized across five runtime mirrors with the new release identity',()=>{
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const file of ['app.js','index.html','stage288-complete-prompt-synthesis.js','stage302-human-story-engine.js','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE328.json']){
  const base=fs.readFileSync(path.join(root,dirs[0],file));
  for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,file)),base,d+'/'+file);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(m.stage,328);assert.equal(m.version,'8.5.71');assert.equal(m.android.version_code,171);
 const pkg=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE328.json'),'utf8'));
 assert.equal(pkg.package_stage,328);assert.equal(pkg.application_version,'8.5.71');assert.equal(pkg.android_version_code,171);
 const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(gradle,/versionCode = 171/);assert.match(gradle,/versionName = "8\.5\.71"/);
});
