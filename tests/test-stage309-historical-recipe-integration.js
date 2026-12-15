'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
const promptSource=fs.readFileSync(path.join(root,'stage287-compact-human-songwriting.js'),'utf8');
function promptRuntime(){const c=vm.createContext({});vm.runInContext(promptSource,c);return c;}

test('seven proven genre recipes resolve from primary Music DNA only',()=>{
 const c=promptRuntime(),lens=c.MelodyDNAStage287.genreWritingLens;
 const cases=[
  ['Organic Afro House','ORGANIC AFRO HOUSE'],['Turkish Pop','TURKISH POP'],
  ['Emotional Trap','EMOTIONAL TRAP / CLOUD RAP'],['Cloud Rap','EMOTIONAL TRAP / CLOUD RAP'],
  ['Boom Bap / Soul Hip-Hop','BOOM BAP / SOUL HIP-HOP'],
  ['Melodic Rap / Hip-Hop / R&B','MELODIC RAP / HIP-HOP / R&B'],
  ['Melodic Trap','MELODIC TRAP'],['Modern Trap / Drill','MODERN TRAP / DRILL']
 ];
 for(const [dna,expected] of cases)assert.match(lens(dna),new RegExp(expected.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')));
 assert.match(c.makeLyricsPrompt({dna:'Melodic Rap / Hip-Hop / R&B',style:'Organic Afro House'}),/MELODIC RAP \/ HIP-HOP \/ R&B/);
});
test('automatic story brief is direction, not a field-by-field checklist',()=>{
 const p=promptRuntime().makeLyricsPrompt({dna:'Turkish Pop',language:'Turkish',autoStorySeed:{storyBrief:'Two siblings reconcile after years apart.'}});
 assert.match(p,/automatic story seed as creative direction, not a checklist/);
 assert.match(p,/Two siblings reconcile after years apart/);
 assert.match(p,/MELODIC CHORUS EDITORIAL/);
});
test('active app uses one final prompt composition on both routes and never appends legacy writer directives',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.equal((app.match(/buildGeminiInstructionEnvelope\('lyrics',currentContext,makeLyricsPrompt\(currentContext\)\)/g)||[]).length,2);
 assert.doesNotMatch(app,/buildStage285BestGenreGuidance|stage302Concept\.writerDirective/);
 assert.equal((app.match(/postGemini\('\/api\/lyrics',prompt\)/g)||[]).length,1);
 assert.match(app,/storyBrief:stage302Concept.storyBrief/);
 assert.doesNotMatch(app,/fidelityEngine|buildStoryFidelityRepairPrompt|currentContext\.storyFidelity|storyFidelityStatus/);
});
test('five runtime copies of app and prompt modules are byte-identical',()=>{
 for(const f of ['app.js','stage287-compact-human-songwriting.js','stage288-complete-prompt-synthesis.js']){
  const base=fs.readFileSync(path.join(root,dirs[0],f));
  for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,f)),base,`${d}/${f}`);
 }
});
test('Stage309 release identity increments Android version without changing application ID',()=>{
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/applicationId\s*=\s*"com\.songdna\.studio"/);
 assert.match(g,/versionCode\s*=\s*152/);assert.match(g,/versionName\s*=\s*"8\.5\.52"/);
 const files=['BUILD_MANIFEST.json','www/BUILD_MANIFEST.json','android-wrapper/BUILD_MANIFEST.json','android-wrapper/app/src/main/assets/BUILD_MANIFEST.json','android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json','android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json'];
 const manifests=files.map(f=>JSON.parse(fs.readFileSync(path.join(root,f),'utf8')));
 for(const m of manifests){assert.equal(m.stage,309);assert.equal(m.version,'8.5.52');assert.equal(m.android.application_id,'com.songdna.studio');assert.equal(m.android.version_code,152);}
 for(const m of manifests.slice(1))assert.deepEqual(m,manifests[0]);
});
