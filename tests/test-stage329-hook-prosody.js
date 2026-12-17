'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
test('existing prompt owner adds song-specific memorable hook guidance',()=>{
 const p=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.match(p,/one specific, memorable thought that is singable and song-specific/);
 assert.match(p,/repeat it only when the primary genre benefits/);
});
test('existing prompt owner adds tempo-aware prosody without fixed meter',()=>{
 const p=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.match(p,/5A\\. FLOW/);assert.match(p,/check stress, syllable density and breath/);
 assert.match(p,/no fixed meter or rhyme quota/);assert.ok(p.includes("At '+(tempo||'selected tempo')+"));
});
test('Stage328 semantic memory and four independent audits remain enabled',()=>{
 const p=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE329.json'),'utf8'));
 assert.equal(p.package_stage,329);assert.equal(p.application_version,'8.5.72');assert.equal(p.android_version_code,172);
 for(const k of ['stage328_semantic_memory_active','independent_review','cultural_dna_fit','music_fit','automatic_lyricmind_audit'])assert.equal(p.preserved[k],true,k);
 assert.equal(p.preserved.additional_gemini_calls,0);assert.equal(p.preserved.forced_rhyme,false);
});
test('Stage329 release identity and five runtime mirrors are synchronized',()=>{
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const f of ['app.js','index.html','stage288-complete-prompt-synthesis.js','stage302-human-story-engine.js','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE329.json']){
  const b=fs.readFileSync(path.join(root,dirs[0],f));for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,f)),b,d+'/'+f);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));assert.equal(m.stage,329);assert.equal(m.version,'8.5.72');assert.equal(m.android.version_code,172);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');assert.match(g,/versionCode = 172/);assert.match(g,/versionName = "8\\.5\\.72"/);
});
