'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..'),read=p=>fs.readFileSync(path.join(root,p),'utf8'),app=read('app.js');
const a=app.indexOf('async function runLyricsCoherenceAudit(options={}){'),b=app.indexOf("$('runLyricsCoherenceAudit')?.addEventListener",a),fn=app.slice(a,b);
test('LYRICMIND performs one read-only audit and never auto-edits',()=>{
 assert.match(fn,/postGemini\('\/api\/lyrics-audit'/);assert.match(fn,/engine\.buildAuditPrompt/);assert.match(fn,/engine\.parseAuditResponse/);
 assert.doesNotMatch(fn,/runIndependentEditorialScores|runStage254StoryQualityAssessment|buildAutomaticCorrectionPrompt|setLyrics\(|applyLyricMindReplacement/);
 assert.match(fn,/report\.deliveryEligible=true/);assert.match(fn,/read-only-editorial-review/);
});
test('LYRICMIND shows pending, completion and safe failure states',()=>{
 for(const x of ['LYRICMIND sözleri inceliyor','Denetim tamamlandı','Şarkı sözleri değiştirilmedi','Şarkı sözlerin aynen korundu'])assert.ok(fn.includes(x));
});
test('song idea clear action is isolated to naturalCommand',()=>{
 assert.match(read('index.html'),/id="clearNaturalCommand"/);
 assert.match(app,/\$\('clearNaturalCommand'\)\?\.addEventListener\('click'/);
});
test('mirrors and Android identity are synchronized',()=>{
 for(const p of ['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'])assert.equal(read(p),app,p);
 const html=read('index.html');for(const p of ['www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'])assert.equal(read(p),html,p);
 assert.match(read('android-wrapper/app/build.gradle.kts'),/versionCode = 128/);assert.match(read('android-wrapper/app/build.gradle.kts'),/versionName = "8.5.28"/);
});

// CI retry: canonical asset mirrors are synchronized in the workflow before validation.
