'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
const app=fs.readFileSync(path.join(root,apps[0]),'utf8');
for(const file of apps)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
for(const symbol of ['function buildStage267HumanTruthDirective(','function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode)','function buildStage268SelectiveEditorialStandard(c,automaticStoryMode)'])assert.ok(app.includes(symbol),'missing '+symbol);
for(const phrase of ['HUMAN TRUTH → CARRIER SCENE → MEANINGFUL CHANGE → SONG','HUMAN TRUTH:','CARRIER SCENE:','MEANINGFUL CHANGE:','NATURAL LANGUAGE FIRST:','SONG IDENTITY:','CONSISTENCY:','MUSIC:','NATURALNESS:','SECTION FUNCTION:','CHORUS:','BRIDGE:','PROSODY:','SELECTIVE REPAIR ONLY:'])assert.ok(app.includes(phrase),'missing Stage268 standard: '+phrase);
assert.ok(app.includes('buildStage268HumanTruthSceneArchitecture(currentContext,true)'),'automatic route not updated');
assert.ok(app.includes('buildStage268HumanTruthSceneArchitecture(currentContext,false)'),'manual route not updated');
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing lyrics endpoint missing');
assert.doesNotMatch(app,/await\s+postGemini\(\s*['"]\/api\/story-plan['"]/,'separate story planner call introduced');
for(const file of htmls){const html=fs.readFileSync(path.join(root,file),'utf8');assert.ok(html.includes('MelodiDNA 8.5.12 · Stage268'),'title/footer version mismatch: '+file);assert.ok(html.includes('8.5.12 · Stage268 · Build 111'),'About version mismatch: '+file);assert.ok(!html.includes('8.5.11 · Stage267'),'stale Stage267 identity: '+file);}
console.log('Stage268 writing method, automatic/manual routing, single lyrics endpoint, selective-edit guardrails and ten runtime mirrors passed.');