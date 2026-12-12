'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
const app=fs.readFileSync(path.join(root,apps[0]),'utf8');
for(const file of apps)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
for(const symbol of ['function buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode)','function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode)','function buildStage268SelectiveEditorialStandard(c,automaticStoryMode)'])assert.ok(app.includes(symbol),'missing '+symbol);
for(const phrase of ['PLAIN-MEANING TEST:','IDIOM TEST:','HUMAN VOICE TEST:','SCENE CAUSALITY:','SECTION DELTA:','IMAGE ORIGINALITY:','HOOK SPECIFICITY:','PROSODY:','ONE SILENT REVISION:','GUARDRAILS:'])assert.ok(app.includes(phrase),'missing Stage269 control '+phrase);
for(const mode of ['true','false']){
 const route='buildStage268HumanTruthSceneArchitecture(currentContext,'+mode+")+'\\n\\n'+buildStage268SelectiveEditorialStandard(currentContext,"+mode+")+'\\n\\n'+buildStage269NaturalLanguageOriginalityProtocol(currentContext,"+mode+')';
 assert.ok(app.includes(route),'Stage269 protocol not active for '+mode+' route');
}
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing lyrics endpoint missing');
assert.doesNotMatch(app,/await\\s+postGemini\\(\\s*['"]\\/api\\/story-plan['"]/,'separate story planner request introduced');
assert.ok(!app.includes('automaticFullSongRewrite'),'automatic full-song rewrite must not be introduced');
for(const file of htmls){
 const html=fs.readFileSync(path.join(root,file),'utf8');
 assert.ok(html.includes('MelodiDNA 8.5.13 · Stage269'),'title/footer version mismatch: '+file);
 assert.ok(html.includes('8.5.13 · Stage269 · Build 112'),'About version mismatch: '+file);
 assert.ok(!html.includes('8.5.12 · Stage268'),'stale Stage268 identity: '+file);
}
console.log('Stage269 language precision, originality, section progression, one-call route, compatibility and runtime mirrors passed.');
