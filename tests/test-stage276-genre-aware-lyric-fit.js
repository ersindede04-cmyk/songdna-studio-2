'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const htmls=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
const app=fs.readFileSync(path.join(root,apps[0]),'utf8');
for(const file of apps)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
for(const token of [
 'function buildStage276GenreAwareLyricFitProtocol(c,automaticStoryMode)',
 'STAGE276 — GENRE-AWARE LYRIC FIT:',
 'TURKISH NATURALNESS AND PROSODY:',
 'SELECTED-LANGUAGE NATURALNESS AND PROSODY:',
 'ORGANIC AFRO HOUSE LYRIC ADAPTATION (WORDS ONLY):',
 'MELODIC RAP / MELODIC TRAP LYRIC ADAPTATION (WORDS ONLY):',
 'MODERN TRAP / DRILL LYRIC ADAPTATION (WORDS ONLY):',
 'NON-NEGOTIABLE SCOPE:',
 'Do not alter the existing Music DNA profile, Styles prompt',
 'ACTIVE MUSIC DNA FOR THIS REQUEST:'
])assert.ok(app.includes(token),'missing Stage276 behavior: '+token);
for(const mode of ['true','false']){
 assert.ok(app.includes("buildStage275EvidenceLedLyricCraftProtocol(currentContext,"+mode+")+'\\n\\n'+buildStage276GenreAwareLyricFitProtocol(currentContext,"+mode+")"),'Stage276 not appended to '+mode+' route');
}
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing single lyrics endpoint missing');
assert.doesNotMatch(app,/await\\s+postGemini\\(\\s*['"]\\/api\\/story-plan['"]/,'new story planner request introduced');
assert.doesNotMatch(app,/buildGeminiInstructionEnvelope\\(['"]styles['"],currentContext/,'separate Styles generation route unexpectedly introduced');
assert.ok(!app.includes('STAGE276_SCORE_GATE'),'score gate introduced');
assert.ok(!app.includes('automaticFullSongRewrite'),'automatic full-song rewrite introduced');
for(const file of htmls){const html=fs.readFileSync(path.join(root,file),'utf8');assert.ok(html.includes('MelodiDNA 8.5.20 · Stage276'),'title identity mismatch: '+file);assert.ok(html.includes('8.5.20 · Stage276 · Build 120'),'About identity mismatch: '+file);}
const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
assert.match(gradle,/applicationId\\s*=\\s*"com\\.songdna\\.studio"/);
assert.match(gradle,/versionCode\\s*=\\s*120/);
assert.match(gradle,/versionName\\s*=\\s*"8\\.5\\.20"/);
console.log('Stage276 genre-specific lyric adaptation, Turkish prosody, existing production preservation, one-request guardrails, runtime mirrors and Android identity checks passed.');
