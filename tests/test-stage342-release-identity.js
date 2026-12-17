'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
test('Stage342 release identity is synchronized without changing Stage341 runtime code',()=>{
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 const p=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE342.json'),'utf8'));
 assert.equal(m.stage,342);assert.equal(m.version,'8.5.83');assert.equal(m.android.version_code,183);
 assert.equal(p.package_stage,342);assert.equal(p.application_version,'8.5.83');assert.equal(p.android_version_code,183);
 assert.equal(m.stage342_release_identity_only.runtime_behavior_changed,false);
 assert.equal(p.stage342_release_identity_only.quality_engines_changed,false);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 183/);assert.match(g,/versionName = "8\.5\.83"/);
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const d of dirs){
  assert.match(fs.readFileSync(path.join(root,d,'index.html'),'utf8'),/8\.5\.83 · Stage342 · Build 183/);
  assert.deepEqual(fs.readFileSync(path.join(root,d,'BUILD_MANIFEST.json')),fs.readFileSync(path.join(root,'BUILD_MANIFEST.json')));
  assert.deepEqual(fs.readFileSync(path.join(root,d,'BUILD_PACKAGE_MANIFEST_STAGE342.json')),fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE342.json')));
 }
});
