'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];

test('all 79 Music DNA profiles have Turkish display labels and retain technical names',()=>{
 const c=JSON.parse(fs.readFileSync(path.join(root,'data/music_dna_global_v1_1.json'),'utf8'));
 assert.equal(c.music_dna_profiles.length,79);
 assert.equal(new Set(c.music_dna_profiles.map(x=>x.id)).size,79);
 for(const p of c.music_dna_profiles){assert.ok(p.name);assert.ok(p.display_name_tr,p.id);}
});

test('active app and catalog mirrors remain synchronized',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'));
 for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,'app.js')),app);
 const data=fs.readFileSync(path.join(root,'data/music_dna_global_v1_1.json'));
 for(const d of dirs.slice(1,4))assert.deepEqual(fs.readFileSync(path.join(root,d,'data/music_dna_global_v1_1.json')),data);
});

test('Turkish validation ignores ambiguous shared tokens but detects clear Hindi',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 const a=app.indexOf('function validateGeminiLyricsOutput('),b=app.indexOf('\nfunction auditSunoStyle',a);
 assert.ok(a>=0&&b>a);
 const c=vm.createContext({SUNO_LYRICS_PLANNING_LIMIT:12000});
 vm.runInContext(app.slice(a,b)+';globalThis.validateGeminiLyricsOutput=validateGeminiLyricsOutput;',c);
 const ordinary='Bu dil benim, kendi yolumdan geçerim.\n[Chorus]\nİçimde kalan sesi bugün yeniden duyarım.';
 assert.equal(c.validateGeminiLyricsOutput(ordinary,{language:'Turkish'}).valid,true);
 const hindi=c.validateGeminiLyricsOutput('Mera dil hai, tumhe chahiye, nahi mujhe jaana.',{language:'Turkish'});
 assert.equal(hindi.valid,false);
 assert.match(hindi.errors.join(' '),/Hintçe\/Devanagari/);
 assert.equal(c.validateGeminiLyricsOutput('मेरा दिल है',{language:'Turkish'}).valid,false);
});

test('Stage320 historical patch accepts Stage321 heading without throwing',()=>{
 const s=fs.readFileSync(path.join(root,'scripts/apply-stage320-editorial-reliability.py'),'utf8');
 assert.match(s,/const anchors = \['8\. FINAL CHECK:', '8\. FINAL LINE-BY-LINE EDITORIAL PASS:'\]/);
 assert.doesNotMatch(s,/Stage320 final editorial insertion anchor missing/);
});

test('LYRICS validation errors identify the failing stage',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/LYRICS doğrulama kontrolü başarısız:/);
});

test('Turkish Pop Slow aliases complete the existing prompt path',()=>{
 const source=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 const c=vm.createContext({});vm.runInContext(source,c);
 for(const dna of ['Turkish Pop Slow','Turkish Slow Pop','Turkish Pop','13 · Turkish Pop']){
  const prompt=c.buildStage288CompletePromptSynthesis({primaryMusicDna:dna,dna,language:'Turkish'},true);
  assert.match(prompt,/STAGE274 — TURKISH POP/);
  assert.match(prompt,/STAGE321 SINGLE-OWNER SONGWRITING EDITORIAL/);
 }
});

test('Stage359 Android release identity is synchronized',()=>{
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.ok(g.includes('versionCode = 198'));
 assert.ok(g.includes('versionName = "8.5.98"'));
 assert.equal(m.stage,359);assert.equal(m.version,'8.5.98');assert.equal(m.android.version_code,198);
});
