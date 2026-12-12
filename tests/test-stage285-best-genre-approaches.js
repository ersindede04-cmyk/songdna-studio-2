'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
const start=app.indexOf('function buildStage285BestGenreGuidance(');
const end=app.indexOf('\nfunction buildStage275EvidenceLedLyricCraftProtocol(',start);
assert.ok(start>=0&&end>start,'Stage285 helper must exist');
const fn=app.slice(start,end);
const build=vm.runInNewContext('('+fn+')',{buildStage281LanguageHookGenreConsistencyGuidance:()=>{throw new Error('fallback must not run for mapped genre');}});

test('Organic Afro House selects the Stage279 concise cyclical vocal approach',()=>{
 const p=build({primaryMusicDna:'Organic Afro House',style:'Turkish Pop'},true);
 assert.match(p,/STAGE279 — ORGANIC AFRO HOUSE/);
 assert.match(p,/cyclical groove/);
 assert.match(p,/call-and-response should exchange meaning/);
 assert.doesNotMatch(p,/STAGE281 —/);
});
test('Melodic Trap selects its best tested melody-led conversational approach',()=>{
 const p=build({primaryMusicDna:'Melodic Trap'},true);
 assert.match(p,/STAGE284 — MELODIC TRAP/);
 assert.match(p,/real person speaking or thinking in rhythm/);
});
test('Emotional Trap and Cloud Rap use the Stage274 intimate everyday-story approach',()=>{
 for(const dna of ['Emotional Trap','Cloud Rap']){
  const p=build({primaryMusicDna:dna},true);
  assert.match(p,/STAGE274 — EMOTIONAL TRAP \/ CLOUD RAP/);
  assert.match(p,/ordinary shared moments/);
 }
});
test('Modern Trap/Drill keeps direct spoken-thought cadence without stereotypes',()=>{
 const p=build({primaryMusicDna:'Modern Trap / Drill'},false);
 assert.match(p,/STAGE284 — MODERN TRAP \/ DRILL/);
 assert.match(p,/believable spoken thought/);
 assert.match(p,/Do not manufacture criminal identity/);
});
test('Boom Bap/Soul Hip-Hop selects reflective narrative and swung cadence',()=>{
 const p=build({primaryMusicDna:'Boom Bap / Soul Hip-Hop'},true);
 assert.match(p,/STAGE274 — BOOM BAP \/ SOUL HIP-HOP/);
 assert.match(p,/swung, head-nod feel/);
});
test('Melodic Rap/Hip-Hop/R&B keeps clear rap-to-melody contrast',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B'},true);
 assert.match(p,/STAGE272 — MELODIC RAP/);
 assert.match(p,/refrain open into a more melodic phrase/);
});
test('Turkish Pop selects the Stage274 natural melodic-pop approach',()=>{
 const p=build({primaryMusicDna:'Turkish Pop'},true);
 assert.match(p,/STAGE274 — TURKISH POP/);
 assert.match(p,/clear, accessible melodic topline/);
});
test('Secondary genre tags cannot override primary DNA; unknown genres remain unchanged',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B',style:'Organic Afro House'},false);
 assert.match(p,/STAGE272 — MELODIC RAP/);
 assert.doesNotMatch(p,/STAGE279 — ORGANIC AFRO HOUSE/);
 const fallback=vm.runInNewContext('('+fn+')',{buildStage281LanguageHookGenreConsistencyGuidance:()=> 'STAGE282_EXISTING_FALLBACK'});
 assert.equal(fallback({primaryMusicDna:'Anatolian Folk / Zeybek'},true),'STAGE282_EXISTING_FALLBACK');
});
test('Both existing lyric routes use Stage285 and no new API/planner route is introduced',()=>{
 assert.equal((app.match(/buildStage285BestGenreGuidance\(currentContext,/g)||[]).length,2);
 assert.doesNotMatch(app,/postGemini\(['"]\/api\/(story-plan|lyrics-audit)['"].*Stage285/);
});
test('All runtime mirrors and Android identity are synchronized',()=>{
 for(const p of ['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'])
  assert.equal(fs.readFileSync(path.join(root,p),'utf8'),app,p);
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 for(const p of ['www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'])
  assert.equal(fs.readFileSync(path.join(root,p),'utf8'),html,p);
 const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(gradle,/applicationId\s*=\s*"com\.songdna\.studio"/);
 assert.match(gradle,/versionCode\s*=\s*129/);
 assert.match(gradle,/versionName\s*=\s*"8\.5\.29"/);
 for(const p of ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']){
  const h=fs.readFileSync(path.join(root,p),'utf8');
  assert.match(h,/8\.5\.29/);assert.match(h,/Stage285/);assert.match(h,/Build 129/);
 }
});
