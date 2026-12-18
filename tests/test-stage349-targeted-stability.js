'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const engine=require('../dynamic-production-intelligence-engine.js');
test('Afro House high energy does not recommend Speed Garage or DnB',()=>{
 const r=engine.recommend({dnaName:'Afro House',style:'Afro House',energy:'High energy'});
 assert.deepEqual(r.items.map(x=>x.id),['DPI-HOUSE-AFRO']);
 assert.equal(r.selected.id,'DPI-HOUSE-AFRO');
 assert.doesNotMatch(r.promptText,/Speed Garage|Breakbeat|Drum & Bass/i);
 assert.ok(r.experimentalItems.some(x=>x.id==='DPI-DANCE-SPEED'&&x.experimental&&x.compatibilityWarning));
 const experimental=engine.recommend({dnaName:'Afro House'},{selectedId:'DPI-DANCE-SPEED'});
 assert.equal(experimental.selected.id,'DPI-DANCE-SPEED');
 assert.equal(experimental.selected.experimental,true);
 assert.match(experimental.promptText,/supporting production approach/);
});
test('UK Garage keeps its own production profile',()=>{
 const r=engine.recommend({dnaName:'UK Garage'});
 assert.deepEqual(r.items.map(x=>x.id),['DPI-DANCE-SPEED']);
});
test('generic electronic and techno use neutral guidance',()=>{
 for(const dnaName of ['Electronic','Techno']){
  const r=engine.recommend({dnaName});
  assert.equal(r.selected.id,'DPI-GENERAL-IDENTITY');
  assert.doesNotMatch(r.promptText,/Speed Garage|Afro House|Drum & Bass/i);
 }
});
test('LYRICMIND and Final Gemini show phrase-only yellow suggestions and preserve source',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/lyricmind-suggestion-highlight/);
 assert.match(app,/issue\.suggested_replacement/);
 assert.match(app,/MANDATORY REPLACEMENT SAFETY GATE/);
 assert.match(app,/row\.append\(mark\);if\(issue\.suggested_replacement\)/);
 assert.match(app,/Deneysel · tür uyumsuzluğu uyarısı/);
 assert.match(app,/UYARI · Deneysel prodüksiyon/);
});
test('LYRICMIND prompt requires story and atmosphere preservation',()=>{
 const source=fs.readFileSync(path.join(root,'lyrics-coherence-engine.js'),'utf8');
 assert.match(source,/REPLACEMENT SAFETY GATE/);
 assert.match(source,/selected genre\/cultural register/);
 assert.match(source,/leave suggested_replacement empty/);
});
test('tablet workspace remains and accordion symbols are decorative',()=>{
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 assert.match(html,/@media \(min-width: 760px\) and \(max-width: 1179px\)/);
 assert.match(html,/songdna-520-tablet-workspace/);
 assert.match(html,/stage349-accordion-icons/);
 assert.match(html,/stage349-tablet-responsive-workspace/);
 assert.match(html,/\.app > #dnaPanel\.active/);
 assert.match(html,/grid-template-columns:repeat\(2,minmax\(0,1fr\)\)/);
 assert.match(html,/traditional/);
 assert.match(html,/aria-hidden/);
});
test('web and Android runtime mirrors remain synchronized',()=>{
 const files=['app.js','dynamic-production-intelligence-engine.js','lyrics-coherence-engine.js','index.html'];
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const d of dirs)for(const f of files)assert.equal(fs.readFileSync(path.join(root,f),'utf8'),fs.readFileSync(path.join(root,d,f),'utf8'),d+'/'+f);
});
