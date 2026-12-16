'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path'),vm=require('node:vm');
const root=path.resolve(__dirname,'..');
function runtime(){const c={};vm.runInNewContext(fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8'),c);return c;}
test('Organic Rap routes before Boom Bap and Melodic Rap broad matches',()=>{
 const r=runtime(),profile='Boom Bap, Soul Hip-Hop, Organic Drums, Warm Bass, Melodic Rap';
 const p=r.buildStage285BestGenreGuidance({primaryMusicDna:profile,language:'Turkish'},false);
 assert.match(p,/STAGE329 — ORGANIC RAP/);assert.doesNotMatch(p,/STAGE274 — BOOM BAP/);
 assert.equal(r.classifyStage292PrimaryMusicDna(profile),'organicRap');
});
test('neighbouring genre presets remain distinct',()=>{
 const r=runtime(),cases=[['Boom Bap, Soul Hip-Hop','STAGE274 — BOOM BAP'],['Melodic Trap','STAGE284 — MELODIC TRAP'],['Emotional Trap, Cloud Rap','STAGE274 — EMOTIONAL TRAP'],['Modern Trap, Drill','STAGE284 — MODERN TRAP'],['Organic Afro House','STAGE279 — ORGANIC AFRO HOUSE'],['Turkish Pop','STAGE274 — TURKISH POP'],['Melodic Rap, Hip-Hop, R&B','STAGE272 — MELODIC RAP']];
 for(const [dna,expected] of cases)assert.ok(r.buildStage285BestGenreGuidance({primaryMusicDna:dna},false).includes(expected),dna);
});
test('repair changes lyric writing identity only, not calls or audio settings',()=>{
 const p=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.match(p,/STAGE329 — ORGANIC RAP/);assert.match(p,/Secondary tags remain layers and cannot replace the primary genre/);
 assert.doesNotMatch(p,/fetch\s*\(|\/api\/|postGemini\s*\(/);
});
test('Stage329 runtime mirrors and version are synchronized',()=>{
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const f of ['stage288-complete-prompt-synthesis.js','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE329.json']){
  const base=fs.readFileSync(path.join(root,dirs[0],f));for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,f)),base,d+'/'+f);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));assert.equal(m.stage,329);assert.equal(m.version,'8.5.72');assert.equal(m.android.version_code,172);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');assert.match(g,/versionCode = 172/);assert.match(g,/versionName = "8\.5\.72"/);
});
