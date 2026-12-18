'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');

test('Stage348 release identity is synchronized across Gradle, manifests and UI mirrors',()=>{
 const g=read('android-wrapper/app/build.gradle.kts');
 assert.match(g,/applicationId = "com\.songdna\.studio"/);
 const base=JSON.parse(read('BUILD_MANIFEST.json'));
 const isStage349=base.stage===349;
 const expected={stage:isStage349?349:348,version:isStage349?'8.5.88':'8.5.87',code:isStage349?188:187,label:isStage349?/8\.5\.88 · Stage349 · Build 188/:/8\.5\.87 · Stage348 · Build 187/};
 assert.match(g,new RegExp('versionCode = '+expected.code));
 assert.match(g,new RegExp('versionName = "'+expected.version.replaceAll('.','\\.')+'"'));
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const d of dirs){
  const m=JSON.parse(read(path.join(d,'BUILD_MANIFEST.json')));
  assert.equal(m.stage,expected.stage);assert.equal(m.version,expected.version);assert.equal(m.android.version_code,expected.code);
  assert.match(read(path.join(d,'index.html')),expected.label);
 }
});

test('Stage347 production features remain represented and no extra audit engine is declared',()=>{
 const m=JSON.parse(read('BUILD_MANIFEST.json'));
 assert.equal(m.stage348_quality_patch.stage347_features_preserved,true);
 assert.equal(m.stage348_quality_patch.story_led_causal_progression_preserved,true);
 assert.equal(m.stage348_quality_patch.groove_and_refrain_led_forms_supported,true);
 assert.equal(m.stage348_quality_patch.non_narrative_forms_allowed,true);
 assert.equal(m.stage348_quality_patch.new_audit_engine,false);
 assert.equal(m.stage348_quality_patch.additional_gemini_request,0);
 assert.equal(m.stage348_quality_patch.gemini_call_order_changed,false);
 assert.equal(m.stage348_quality_patch.backend_changed,false);
 const app=read('app.js');
 assert.match(app,/recommendForMode/);
 assert.match(app,/adlibEnabled/);
 assert.match(app,/songDurationTarget/);
 assert.match(app,/folkTraditionProfile/);
});

test('Android and web runtime application copies are byte-identical',()=>{
 const files=['app.js','stage288-complete-prompt-synthesis.js','dynamic-production-intelligence-engine.js','cultural-dna-fit-engine.js','index.html'];
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const f of files){
  const base=read(f);
  for(const d of dirs)assert.equal(read(path.join(d,f)),base, f+' differs in '+d);
 }
});

test('commercial readiness report does not claim unperformed live acceptance',()=>{
 const m=JSON.parse(read('BUILD_MANIFEST.json'));
 const q=m.stage348_quality_patch;
 assert.equal(q.live_gemini_quality_matrix_completed,false);
 assert.equal(q.physical_device_acceptance_completed,false);
 assert.equal(q.production_cost_measured,false);
 assert.equal(q.debug_apk_only,true);
});
