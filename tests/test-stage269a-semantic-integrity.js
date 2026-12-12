'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
const app=fs.readFileSync(path.join(root,apps[0]),'utf8');
for(const file of apps)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
for(const symbol of ['function buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode)','function buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode)','function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode)'])assert.ok(app.includes(symbol),'missing '+symbol);
for(const phrase of ['THOUGHT-TO-LINE INTEGRITY:','SPEAKER CONTINUITY:','DETAIL WITH PURPOSE:','REPETITION WITH DEVELOPMENT:','HOOK MEMORY:','IMAGE AND LOGIC COHERENCE:','FINAL PRIORITY ORDER:','SMALLEST-CHANGE REVIEW:','PRESERVE ALL GUARDRAILS:'])assert.ok(app.includes(phrase),'missing Stage269 A quality control '+phrase);
for(const mode of ['true','false'])assert.ok(app.includes('buildStage269ASemanticIntegrityProtocol(currentContext,'+mode+')'),'Stage269 A not active for '+mode+' route');
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing lyrics endpoint missing');
assert.doesNotMatch(app,/await\s+postGemini\(\s*['"]\/api\/story-plan['"]/,'separate story planner call introduced');
assert.ok(!app.includes('automaticFullSongRewrite'),'automatic full-song rewrite introduced');
for(const file of htmls){const html=fs.readFileSync(path.join(root,file),'utf8');assert.ok(html.includes('MelodiDNA 8.5.13 · Stage269 A'),'title/footer identity mismatch: '+file);assert.ok(html.includes('8.5.13 · Stage269 A · Build 113'),'About identity mismatch: '+file);assert.ok(!html.includes('8.5.13 · Stage269 · Build 112'),'stale Stage269 identity: '+file);}
console.log('Stage269 A semantic integrity, speaker continuity, purposeful detail, repetition development, hook memory, single API, compatibility and runtime mirrors passed.');
