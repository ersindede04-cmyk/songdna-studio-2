'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');

test('The generator exposes one primary DNA, a searchable fusion selector and a separate energy selector',()=>{
 const html=read('index.html');
 assert.equal((html.match(/id="fusion"/g)||[]).length,1);
 assert.equal((html.match(/id="energy"/g)||[]).length,1);
 assert.match(html,/id="dna"/);
 assert.match(html,/label>Füzyon türü<\/label>/);
 assert.match(html,/label>Enerji<\/label>/);
 assert.match(html,/Müzik DNA profillerini de arayabilirsin/);
 assert.match(html,/sd-select-search/);
 assert.match(html,/<div hidden id="stage354LegacyFusionCompatibility">[\s\S]*?id="fusionSecondary"/);
 assert.doesNotMatch(html,/<label>İkincil Music DNA<\/label>/);
});

test('Fusion intensity, role, notes and optional auxiliary production remain available',()=>{
 const html=read('index.html');
 for(const id of ['fusionIntensity','fusionRole','fusionNotes','threeLayerHelper'])assert.match(html,new RegExp('id="'+id+'"'),id);
 assert.match(html,/Füzyon ve ek katmanlar/);
 assert.match(html,/Yardımcı Prodüksiyon · İsteğe bağlı/);
});

test('The visible fusion choice includes the full Music DNA catalog and feeds the existing planner',()=>{
 const app=read('app.js');
 assert.match(app,/buildFusionProfile\(d\[0\],baseContext\.fusion\|\|''/);
 assert.match(app,/fusionCatalogNames=new Set\(L\.fusion\.map/);
 assert.match(app,/L\.fusion\.push\(\[prefix\+localized,profile\.name\]\)/);
 assert.match(app,/const searchInput=id==='fusion'/);
 assert.match(app,/menu\.querySelectorAll\('\.sd-select-option'\)\.forEach/);
 assert.match(app,/const refreshHelper=\(\)=>\{const chosen=helperSelect\.value;const fusionProfile=profileByName/);
 assert.match(app,/candidate\?\.id===fusionProfile\.id/);
 assert.match(app,/candidate\?\.id===primaryProfile\.id/);
 assert.match(app,/document\.getElementById\('dna'\)\?\.addEventListener\('change',refreshHelper\)/);
 assert.match(app,/const helperProfile=profileByName\(helperSelect\.selectedOptions\?\.\[0\]\?\.textContent\)/);
 assert.match(app,/source:'visible-fusion-selector'/);
 assert.match(app,/fusionValue=en\('fusion'\)/);
});

test('The fusion planner preserves primary identity and applies the selected role and intensity',()=>{
 const app=read('app.js');
 const start=app.indexOf('function buildFusionProfile(');
 const end=app.indexOf('// Compatibility Engine',start);
 assert.ok(start>=0&&end>start);
 const sandbox={};
 vm.runInNewContext(app.slice(start,end)+';globalThis.build=buildFusionProfile;',sandbox);
 const result=sandbox.build('Organic Afro','Tech House','rhythm','bold','Keep Afro House primary');
 assert.equal(result.active,true);
 assert.equal(result.primary,'Organic Afro');
 assert.equal(result.secondary,'Tech House');
 assert.match(result.promptText,/PRIMARY GENRE \(must remain the anchor\): Organic Afro/);
 assert.match(result.promptText,/rhythmic subdivision, percussion pattern or groove accents/);
 assert.match(result.promptText,/strong hybrid identity/);
 const none=sandbox.build('Organic Afro','','balanced','balanced','');
 assert.equal(none.active,false);
 const same=sandbox.build('01 · Organic Afro','Organic Afro','balanced','balanced','');
 assert.equal(same.active,false);
});

test('English interface labels are provided while Turkish remains the source language',()=>{
 const i18n=read('interface-localization.js');
 for(const [tr,en] of [['Füzyon türü','Fusion type'],['Füzyonun etkisi','Fusion role'],['Füzyon ve ek katmanlar','Fusion and additional layers'],['Enerji','Energy'],['Füzyon veya Müzik DNA profili ara','Search fusion or Music DNA profiles'],['Ana müzik türünü korur; seçtiğin füzyon yalnızca tamamlayıcı müzikal özellikler ekler. Müzik DNA profillerini de arayabilirsin.','Keeps the primary genre intact; the selected fusion adds only complementary musical characteristics. You can also search Music DNA profiles.']]){
  assert.ok(i18n.includes("'"+tr+"':'"+en+"'"),tr+' -> '+en);
 }
});

test('Runtime mirrors stay synchronized and release identity is Stage354',()=>{
 const mirrors=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const name of ['app.js','interface-localization.js','index.html']){
  const source=read(name);
  for(const dir of mirrors)assert.equal(read(dir+'/'+name),source,dir+'/'+name);
 }
 assert.match(read('index.html'),/8\.5\.93 · Stage354 · Build 193/);
 assert.match(read('android-wrapper/app/build.gradle.kts'),/versionCode = 193/);
 assert.match(read('android-wrapper/app/build.gradle.kts'),/versionName = "8\.5\.93"/);
 const manifest=JSON.parse(read('BUILD_MANIFEST.json'));
 assert.equal(manifest.stage,354);assert.equal(manifest.version,'8.5.93');assert.equal(manifest.android.version_code,193);
});

test('Stage354 does not add a Gemini request or change the backend/API contract',()=>{
 const app=read('app.js');
 assert.doesNotMatch(app,/stage354[^\n]*(fetch\(|\/api\/|postGemini\()/i);
 assert.match(app,/buildFusionProfile\(d\[0\],baseContext\.fusion\|\|''/);
 const manifest=JSON.parse(read('BUILD_MANIFEST.json'));
 assert.equal(manifest.stage354_ui_simplification.additional_gemini_requests,0);
 assert.equal(manifest.stage354_ui_simplification.full_music_dna_catalog_available_in_fusion_selector,true);
 assert.equal(manifest.stage354_ui_simplification.fusion_selector_searchable,true);
 assert.equal(manifest.stage354_ui_simplification.backend_api_changed,false);
});
