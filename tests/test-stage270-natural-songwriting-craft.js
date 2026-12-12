'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
const app=fs.readFileSync(path.join(root,apps[0]),'utf8');
for(const file of apps)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
for(const symbol of ['function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode)','function buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode)','function buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode)','function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode)'])assert.ok(app.includes(symbol),'missing '+symbol);
for(const phrase of ['NATIVE SENTENCE BEFORE LYRIC:','COLLOCATION AND GRAMMAR:','MEANING-TO-SOUND ORDER:','CAUSE AND REFERENCE TRACE:','SECTION PROGRESSION:','CHORUS ANCHOR:','TITLE AND IDENTITY:','VOICE AND DUET LOGIC:','SINGABLE LANGUAGE:','IMAGE DISCIPLINE:','ONE SILENT EDITORIAL PASS:','HARD GUARDRAILS:'])assert.ok(app.includes(phrase),'missing Stage270 control '+phrase);
for(const mode of ['true','false'])assert.ok(app.includes('buildStage270NaturalSongwritingCraftProtocol(currentContext,'+mode+')'),'Stage270 not active for '+mode+' generation route');
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing lyrics endpoint missing');
assert.doesNotMatch(app,/await\s+postGemini\(\s*['"]\/api\/story-plan['"]/,'separate story planner request introduced');
assert.ok(!app.includes('automaticFullSongRewrite'),'automatic full-song rewrite introduced');
for(const file of htmls){const html=fs.readFileSync(path.join(root,file),'utf8');assert.ok(html.includes('MelodiDNA 8.5.14 · Stage270'),'title/footer identity mismatch: '+file);assert.ok(html.includes('8.5.14 · Stage270 · Build 114'),'About identity mismatch: '+file);assert.ok(!html.includes('8.5.13 · Stage269 A'),'stale Stage269 A identity: '+file);}
const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
assert.match(gradle,/applicationId\s*=\s*"com\.songdna\.studio"/,'Android applicationId changed');
assert.match(gradle,/versionCode\s*=\s*114/,'versionCode mismatch');
assert.match(gradle,/versionName\s*=\s*"8\.5\.14"/,'versionName mismatch');
console.log('Stage270 natural language, semantic trace, section progression, chorus/title craft, vocal logic, single-request guardrails, app mirrors and Android identity passed.');
