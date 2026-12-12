const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
const start=app.indexOf('function buildStage283HybridGenreGuidance(');
const end=app.indexOf('\nfunction buildStage276GenreAwareLyricFitProtocol(',start);
const fn=app.slice(start,end);
const build=vm.runInNewContext('('+fn+')',{buildStage281LanguageHookGenreConsistencyGuidance:()=> 'STAGE282_BASE'});

test('Stage283 selects the Stage277/278 Organic Afro House approach',()=>{
 const p=build({primaryMusicDna:'Organic Afro House'},true);
 assert.match(p,/STAGE277 \+ STAGE278/);
 assert.match(p,/cyclical vocal-writing/);
 assert.match(p,/believable human moment/);
});
test('Stage283 preserves Stage270 melodic and emotional trap writing',()=>{
 for(const dna of ['Melodic Trap','Emotional Trap','Cloud Rap']){
  const p=build({primaryMusicDna:dna},true);
  assert.match(p,/STAGE270 — MELODIC \/ EMOTIONAL TRAP/);
  assert.match(p,/melody-led/);
 }
});
test('Stage283 preserves Stage270 Modern Trap/Drill speech cadence',()=>{
 const p=build({primaryMusicDna:'Modern Trap / Drill'},false);
 assert.match(p,/STAGE270 — MODERN TRAP \/ DRILL/);
 assert.match(p,/believable spoken thought/);
});
test('Stage283 selects Stage282 Melodic Rap/Hip-Hop/R&B guidance',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B'},true);
 assert.match(p,/STAGE282 — MELODIC RAP/);
 assert.match(p,/rap-to-melody contrast/);
});
test('Stage283 selects Stage274 Turkish Pop guidance',()=>{
 const p=build({primaryMusicDna:'Turkish Pop'},true);
 assert.match(p,/STAGE274 — TURKISH POP/);
 assert.match(p,/natural contemporary Turkish/);
});
test('secondary tags cannot trigger a hybrid profile',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B',style:'Organic Afro House'},true);
 assert.match(p,/STAGE282 — MELODIC RAP/);
 assert.doesNotMatch(p,/STAGE277 \\+ STAGE278/);
});
test('unknown primary DNA remains byte-for-byte Stage282 guidance',()=>{
 assert.equal(build({primaryMusicDna:'Zeybek'},false),'STAGE282_BASE');
});
test('both production routes use Stage283 and all mirrors/version identities match',()=>{
 assert.equal((app.match(/buildStage283HybridGenreGuidance\(currentContext,/g)||[]).length,2);
 for(const f of ['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'])
  assert.equal(fs.readFileSync(path.join(root,f),'utf8'),app,f);
 const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(gradle,/versionCode = 127/);assert.match(gradle,/versionName = "8.5.27"/);
 for(const f of ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']){
  const h=fs.readFileSync(path.join(root,f),'utf8');assert.match(h,/8\.5\.27/);assert.match(h,/Stage283/);assert.match(h,/Build 127/);
 }
});
