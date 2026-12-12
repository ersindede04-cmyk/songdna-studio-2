const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
const start=app.indexOf('function buildStage281LanguageHookGenreConsistencyGuidance(');
assert.notEqual(start,-1,'Stage281 helper must exist');
const end=app.indexOf('\nfunction ',start+10);
const source=app.slice(start,end<0?app.length:end);
const calls=[];
const build=vm.runInNewContext('('+source+')',{
 buildStage280GenreExperimentGuidance:(c,auto,variant)=>{calls.push({dna:c.primaryMusicDna||c.dna,auto,variant});return 'STAGE280_BASE';}
});
test('Turkish language receives natural grammar, idiom and spoken voice checks',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},false);
 assert.match(p,/NATIVE TURKISH CHECK/);assert.match(p,/case suffixes, possessives/);
 assert.match(p,/real Turkish speaker could naturally say/);
});
test('other languages use native idiom without Turkish syntax transfer',()=>{
 const p=build({primaryMusicDna:'Pop',language:'Italian'},true);
 assert.match(p,/NATIVE-LANGUAGE CHECK/);assert.match(p,/Italian/);assert.doesNotMatch(p,/NATIVE TURKISH CHECK/);
});
test('chorus is tested for song-specific identity, standalone clarity and transferability',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},true);
 assert.match(p,/SONG-SPECIFIC CHORUS/);assert.match(p,/transfer unchanged to many unrelated songs/);
 assert.match(p,/Do not force the title/);assert.match(p,/Repetition may deepen/);
});
test('Organic Afro House keeps concise cyclical phrasing and meaningful repetition',()=>{
 const p=build({primaryMusicDna:'Organic Afro House',style:'Turkish Pop',language:'Turkish'},true);
 assert.match(p,/GENRE FINGERPRINT — ORGANIC AFRO HOUSE/);assert.match(p,/concise, breathable, earthy and cyclical/);
 assert.doesNotMatch(p,/GENRE FINGERPRINT — TURKISH POP/);
});
test('Modern Trap/Drill retains Stage280 speech cadence',()=>{
 const p=build({primaryMusicDna:'Modern Trap / Drill',style:'Turkish Pop',language:'Turkish'},false);
 assert.match(p,/GENRE FINGERPRINT — MODERN TRAP \/ DRILL/);assert.match(p,/Stage280 speech cadence/);
 assert.doesNotMatch(p,/GENRE FINGERPRINT — TURKISH POP/);
});
test('Melodic and Emotional Trap/Cloud Rap keep melody-led emotional phrasing',()=>{
 const p=build({primaryMusicDna:'Emotional Trap / Cloud Rap',language:'Turkish'},true);
 assert.match(p,/GENRE FINGERPRINT — MELODIC \/ EMOTIONAL TRAP \/ CLOUD RAP/);
 assert.match(p,/melody-led vocal contour/);assert.match(p,/generic heartbreak slogans/);
});
test('Melodic Rap/Hip-Hop/R&B keeps conversational cadence and hook contrast',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B',language:'Turkish'},true);
 assert.match(p,/GENRE FINGERPRINT — MELODIC RAP/);assert.match(p,/Vary line density/);
 assert.match(p,/without borrowing Drill aggression/);
});
test('Turkish Pop does not inherit rap defaults from a secondary tag',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',style:'Modern Trap / Drill',language:'Turkish'},true);
 assert.match(p,/GENRE FINGERPRINT — TURKISH POP/);assert.match(p,/Do not add rap density/);
});
test('traditional Turkish classical and folk keep separate identities',()=>{
 const t=build({primaryMusicDna:'Turkish Classical Art Music',language:'Turkish'},true);
 const f=build({primaryMusicDna:'Anatolian Folk / Zeybek',language:'Turkish'},true);
 assert.match(t,/TURKISH CLASSICAL ART MUSIC/);assert.match(t,/makam character/);
 assert.match(f,/TRADITIONAL \/ ANATOLIAN FOLK/);assert.match(f,/natural oral phrasing/);
});
test('Arabesk, electronic dance and rock keep distinct fingerprints',()=>{
 assert.match(build({primaryMusicDna:'Arabesk / Fantezi',language:'Turkish'},true),/ARABESK \/ FANTEZI/);
 assert.match(build({primaryMusicDna:'Deep House',language:'Turkish'},true),/ELECTRONIC DANCE/);
 assert.match(build({primaryMusicDna:'Alternative Rock',language:'Turkish'},true),/ROCK \/ ALTERNATIVE/);
});
test('secondary style tags cannot replace the primary Music DNA',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B',style:'Modern Trap / Drill',language:'Turkish'},false);
 assert.match(p,/GENRE FINGERPRINT — MELODIC RAP/);assert.doesNotMatch(p,/GENRE FINGERPRINT — MODERN TRAP/);
});
test('Stage281 wraps Stage280 once and adds no planner/API request',()=>{
 calls.length=0;const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},true);
 assert.equal(calls.length,1);assert.equal(calls[0].variant,'B');assert.match(p,/^STAGE280_BASE/);
 assert.match(p,/Do not add a planner, API request/);assert.deepEqual(calls.map(x=>x.auto),[true]);
});
test('both lyrics routes use Stage281 and Stage280 remains its base',()=>{
 assert.equal((app.match(/buildStage281LanguageHookGenreConsistencyGuidance\(currentContext,/g)||[]).length,2);
 assert.equal((app.match(/buildStage280GenreExperimentGuidance\(c,automaticStoryMode,'B'\)/g)||[]).length,1);
});
test('runtime mirrors, HTML identities and Android version stay synchronized',()=>{
 for(const f of ['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'])
  assert.equal(fs.readFileSync(path.join(root,f),'utf8'),app,f);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 125/);assert.match(g,/versionName = "8.5.25"/);
 for(const f of ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']){
  const h=fs.readFileSync(path.join(root,f),'utf8');assert.match(h,/8\.5\.25/);assert.match(h,/Stage281/);assert.match(h,/Build 125/);
 }
});
