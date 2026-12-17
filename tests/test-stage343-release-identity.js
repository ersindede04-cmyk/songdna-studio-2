'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
test('Stage343 release identity and lexical runtime mirrors are synchronized',()=>{
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 const p=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE343.json'),'utf8'));
 assert.equal(m.stage,343);assert.equal(m.version,'8.5.84');assert.equal(m.android.version_code,184);
 assert.equal(p.package_stage,343);assert.equal(p.application_version,'8.5.84');assert.equal(p.android_version_code,184);
 assert.equal(m.stage343_lexical_library_expansion.new_audit_engine,false);
 assert.equal(m.stage343_lexical_library_expansion.additional_gemini_request,false);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 184/);assert.match(g,/versionName = "8\\.5\\.84"/);
 const bundle=fs.readFileSync(path.join(root,'stage293-lyric-language-libraries.js'));
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const d of dirs){
  const index=fs.readFileSync(path.join(root,d,'index.html'),'utf8');
  assert.match(index,/8\\.5\\.84 · Stage343 · Build 184/);
  assert.deepEqual(fs.readFileSync(path.join(root,d,'stage293-lyric-language-libraries.js')),bundle);
  assert.deepEqual(fs.readFileSync(path.join(root,d,'BUILD_MANIFEST.json')),fs.readFileSync(path.join(root,'BUILD_MANIFEST.json')));
  assert.deepEqual(fs.readFileSync(path.join(root,d,'BUILD_PACKAGE_MANIFEST_STAGE343.json')),fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE343.json')));
 }
 const prompt=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.match(prompt,/library\\.retrieveLexicalPacket/);
 assert.match(prompt,/limit: 5/);
 assert.doesNotMatch(prompt,/postGemini|fetch\\(/);
});
