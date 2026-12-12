'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
const app=fs.readFileSync(path.join(root,apps[0]),'utf8');
for(const file of apps)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
for(const phrase of [
 'STAGE275 — EVIDENCE-LED LYRIC CRAFT:',
 'MEANING TEST BEFORE POETRY:',
 'NATIVE VOICE AND IDIOM:',
 'NO DECORATION WITHOUT PURPOSE:',
 'CHARACTER IS MORE THAN A ROLE:',
 'STORY CAUSALITY AND FORM:',
 'CHORUS IDENTITY:',
 'RHYME IS A SERVANT:',
 'GENRE AND MUSIC DNA:',
 'DUET AND VOICE CONTINUITY:',
 'SELECTIVE EDITORIAL PASS:',
 'INDEPENDENT QUALITY JUDGEMENT:',
 'PRODUCT GUARDRAILS:'
])assert.ok(app.includes(phrase),'missing Stage275 control '+phrase);
for(const mode of ['true','false'])assert.ok(app.includes('buildStage275EvidenceLedLyricCraftProtocol(currentContext,'+mode+')'),'Stage275 not active for '+mode+' generation route');
assert.ok(!app.includes('buildStage274EightPlusCreativeProductionProtocol(currentContext,'),'Stage274 route still active');
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing lyrics endpoint missing');
assert.doesNotMatch(app,/await\s+postGemini\(\s*['"]\/api\/story-plan['"]/,'separate story planner request introduced');
assert.ok(!app.includes('automaticFullSongRewrite'),'automatic full-song rewrite introduced');
assert.ok(!app.includes('STAGE275_SCORE_GATE'),'score gate introduced');
for(const file of htmls){const html=fs.readFileSync(path.join(root,file),'utf8');assert.ok(html.includes('MelodiDNA 8.5.19 · Stage275'),'title/footer identity mismatch: '+file);assert.ok(html.includes('8.5.19 · Stage275 · Build 119'),'About identity mismatch: '+file);assert.ok(!html.includes('8.5.18 · Stage274'),'stale Stage274 identity: '+file);}
const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
assert.match(gradle,/applicationId\s*=\s*"com\.songdna\.studio"/,'Android applicationId changed');
assert.match(gradle,/versionCode\s*=\s*119/,'versionCode mismatch');
assert.match(gradle,/versionName\s*=\s*"8\.5\.19"/,'versionName mismatch');
console.log('Stage275 semantic, idiom, character, imagery, hook, rhyme, form, DNA, duet, selective-edit, one-call, runtime mirror and Android identity checks passed.');