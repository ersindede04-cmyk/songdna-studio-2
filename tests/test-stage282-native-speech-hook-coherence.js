const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..'),app=fs.readFileSync(path.join(root,'app.js'),'utf8');
const start=app.indexOf('function buildStage281LanguageHookGenreConsistencyGuidance('),end=app.indexOf('\nfunction buildStage276GenreAwareLyricFitProtocol(',start);
const fn=app.slice(start,end);
test('Stage282 natural speech checks exact idiom and spoken plausibility',()=>{
 assert.ok(start>=0);assert.match(fn,/STAGE282 — NATURAL SPEECH AND SECTION PURPOSE/);
 assert.match(fn,/verb-object relation/);assert.match(fn,/Grammatical wording is not automatically natural/);
 assert.match(fn,/rebuild the thought rather than decorating it/);
});
test('Stage282 makes hooks song-specific and gives sections distinct jobs',()=>{
 assert.match(fn,/hook that could transfer unchanged to unrelated songs/);
 assert.match(fn,/A bridge changes perspective, decision or emotional position/);
 assert.match(fn,/do not force plot or conventional section functions/);
});
test('Stage281 genre identity and safeguards remain intact',()=>{
 for(const x of ['GENRE FINGERPRINT — ORGANIC AFRO HOUSE','GENRE FINGERPRINT — MODERN TRAP / DRILL','GENRE FINGERPRINT — TURKISH POP / SLOW','Secondary tags may add layers but never switch the primary genre.']) assert.ok(app.includes(x),x);
 assert.match(fn,/No forced rhyme, equal line lengths, extra API call, score gate, blocking, automatic full-song rewrite or third output/);
});
test('all five app mirrors and Android identity are synchronized',()=>{
 for(const f of ['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']) assert.equal(fs.readFileSync(path.join(root,f),'utf8'),app,f);
 const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(gradle,/versionCode = 126/);assert.match(gradle,/versionName = "8.5.26"/);
 for(const f of ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']){
  const h=fs.readFileSync(path.join(root,f),'utf8');assert.match(h,/8\.5\.26/);assert.match(h,/Stage282/);assert.match(h,/Build 126/);
 }
});
