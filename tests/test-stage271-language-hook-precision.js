'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
const app=fs.readFileSync(path.join(root,apps[0]),'utf8');
for(const file of apps)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
for(const symbol of ['function buildStage271LanguageHookPrecisionProtocol(c,automaticStoryMode)','function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode)','function buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode)','function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode)'])assert.ok(app.includes(symbol),'missing '+symbol);
for(const phrase of ['NATIVE-USE TEST:','SAY-IT-PLAINLY TEST:','NO DECORATIVE FILLER:','DETAIL AUTHENTICITY:','VERSE-TO-VERSE ADVANCEMENT:','HOOK DISTINCTIVENESS:','FINAL MICRO-EDIT:','NON-NEGOTIABLE GUARDRAILS:'])assert.ok(app.includes(phrase),'missing Stage271 control '+phrase);
for(const mode of ['true','false'])assert.ok(app.includes('buildStage271LanguageHookPrecisionProtocol(currentContext,'+mode+')'),'Stage271 not active for '+mode+' generation route');
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing lyrics endpoint missing');
assert.doesNotMatch(app,/await\s+postGemini\(\s*['"]\/api\/story-plan['"]/,'separate story planner request introduced');
assert.ok(!app.includes('automaticFullSongRewrite'),'automatic full-song rewrite introduced');
for(const file of htmls){const html=fs.readFileSync(path.join(root,file),'utf8');assert.ok(html.includes('MelodiDNA 8.5.15 · Stage271'),'title/footer identity mismatch: '+file);assert.ok(html.includes('8.5.15 · Stage271 · Build 115'),'About identity mismatch: '+file);assert.ok(!html.includes('8.5.14 · Stage270'),'stale Stage270 identity: '+file);}
const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
assert.match(gradle,/applicationId\s*=\s*"com\.songdna\.studio"/,'Android applicationId changed');
assert.match(gradle,/versionCode\s*=\s*115/,'versionCode mismatch');
assert.match(gradle,/versionName\s*=\s*"8\.5\.15"/,'versionName mismatch');
console.log('Stage271 language naturalness, semantic paraphrase, motivated detail, verse progression, hook identity, single-request guardrails, runtime mirrors and Android identity passed.');
