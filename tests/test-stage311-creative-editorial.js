'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const store=new Map();
global.localStorage={getItem:k=>store.has(k)?store.get(k):null,setItem:(k,v)=>store.set(k,String(v)),removeItem:k=>store.delete(k)};
const story=require('../stage302-human-story-engine.js');
require('../original-story-memory-engine.js');
require('../stage287-compact-human-songwriting.js');

test('Stage270 scene-first method is retained with varied human actions, not prop substitution',()=>{
 assert.ok(story.sceneActionCount>=45);
 assert.ok(story.detailCount>=80);
 for(let i=0;i<500;i++){
  const love=i%2===1,pairIndex=i%16+1;
  const c=story.create({seed:{pairIndex,isLove:love,themeType:love?'love':'non-love'}});
  assert.equal(story.isCoherentConcept(c),true);
  assert.ok(c.sceneActionId&&c.sceneAction);
  assert.equal(c.detailIdeas.length,2);
  assert.ok(c.storyBrief.length<=1400);
  assert.match(c.storyBrief,/SAHNEDEKİ İNSAN DAVRANIŞI/);
  assert.match(c.storyBrief,/İSTEĞE BAĞLI YENİ AYRINTI FİKİRLERİ/);
 }
});

test('detail discovery recognizes Turkish inflections and does not invent unrelated matches',()=>{
 const found=story.findUsedDetails('Sahneye çıkmadan önce eski akort cihazını eline aldı. Kopmuş düğmeyi cebinde buldu.');
 assert.ok(found.includes('akort cihazı'));
 assert.ok(found.includes('kopmuş düğme'));
 assert.deepEqual(story.findUsedDetails('Bugün uzun bir gün oldu, kimse bir şey söylemedi.'),[]);
});

test('successful-song memory records used details and cools down offered details',()=>{
 for(let i=0;i<20;i++){
  const love=i%2===1,pairIndex=i%16+1;
  const c=story.create({seed:{pairIndex,isLove:love,themeType:love?'love':'non-love'}});
  const previous=story.read().slice(-16).flatMap(x=>[...(x.detailIdeas||[]),...(x.usedDetails||[])]);
  for(const d of c.detailIdeas)assert.ok(!previous.includes(d.id),'recent detail repeated: '+d.id);
  story.remember({concept:c,lyrics:'Sahneye çıkmadan önce akort cihazını aldı; kopmuş düğmeyi de cebinde buldu.',title:'Test '+i});
 }
 const last=story.read().at(-1);
 assert.ok(last.usedDetails.includes('akort cihazı'));
 assert.ok(last.usedDetails.includes('kopmuş düğme'));
 assert.equal(last.detailIdeas.length,2);
 assert.match(story.guidance(),/RECENT OBJECT COOLDOWN/);
 assert.match(story.guidance(),/RECENT SCENE ACTIONS/);
});

test('pre-Stage311 successful lyrics are scanned to seed the new detail cooldown',()=>{
 store.clear();
 story.write([{signature:'legacy-song',eventId:'decision',relation:'friends',choice:'say it',lyricsSignature:'eski akort cihazı prova listesi yanında duruyordu'}]);
 const guidance=story.guidance();
 assert.match(guidance,/akort cihazı/);
 assert.match(guidance,/prova listesi/);
});

test('detail ideas are optional, never a required object checklist',()=>{
 const c=story.create({seed:{pairIndex:3,isLove:false,themeType:'non-love'}});
 assert.match(c.writerDirective,/Choose zero or one/);
 assert.match(c.writerDirective,/If no object helps/);
 assert.match(c.writerDirective,/simple, clear, everyday language/);
 assert.match(c.writerDirective,/Rhyme is optional/);
 assert.doesNotMatch(c.writerDirective,/must include an object|always include a prop/i);
});

test('existing single lyrics prompt receives Stage311 editorial direction without another Gemini call',()=>{
 const c=story.create({seed:{pairIndex:1,isLove:true,themeType:'love'}});
 const prompt=global.MelodyDNAStage287.makeLyricsPrompt({dna:'Turkish Pop',language:'Turkish',autoStorySeed:{storyBrief:c.storyBrief,writerDirective:c.writerDirective},storyDiversityGuidance:story.guidance()});
 const selected=prompt.match(/SELECTED CREATIVE INPUT\n(\{[\s\S]*?\})\n\nReturn only/);
 assert.ok(selected);
 const input=JSON.parse(selected[1]);
 assert.equal(input.automaticStorySeed,c.storyBrief);
 assert.match(input.storyEditorialDirective,/STAGE311/);
 assert.match(input.storyEditorialDirective,/NATURAL LANGUAGE FIRST/);
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/writerDirective:stage302Concept\.writerDirective/);
 assert.equal((app.match(/postGemini\('\/api\/lyrics',prompt\)/g)||[]).length,1);
});

test('32-slot love/non-love pairing, Stage310 coherent arcs and Android identity remain intact',()=>{
 for(let i=1;i<=16;i++){
  const l=story.create({seed:{pairIndex:i,isLove:true,themeType:'love'}});
  const n=story.create({seed:{pairIndex:i,isLove:false,themeType:'non-love'}});
  assert.equal(l.themeType,'love');assert.equal(n.themeType,'non-love');
  assert.equal(story.isCoherentConcept(l),true);assert.equal(story.isCoherentConcept(n),true);
 }
 const files=['BUILD_MANIFEST.json','www/BUILD_MANIFEST.json','android-wrapper/BUILD_MANIFEST.json','android-wrapper/app/src/main/assets/BUILD_MANIFEST.json','android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json','android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json'];
 const manifests=files.map(f=>JSON.parse(fs.readFileSync(path.join(root,f),'utf8')));
 for(const m of manifests){assert.equal(m.stage,311);assert.equal(m.version,'8.5.54');assert.equal(m.android.version_code,154);assert.equal(m.android.application_id,'com.songdna.studio');}
 for(const m of manifests.slice(1))assert.deepEqual(m,manifests[0]);
 const pkg=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE311.json'),'utf8'));
 assert.equal(pkg.package_stage,311);assert.equal(pkg.android_version_code,154);assert.equal(pkg.preserved.additional_gemini_calls,0);assert.equal(pkg.preserved.render_changed,false);
});

test('all five runtime mirrors of the changed engines and app remain byte-identical',()=>{
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const f of ['app.js','stage287-compact-human-songwriting.js','stage302-human-story-engine.js']){
  const base=fs.readFileSync(path.join(root,dirs[0],f));
  for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,f)),base,d+'/'+f);
 }
});
