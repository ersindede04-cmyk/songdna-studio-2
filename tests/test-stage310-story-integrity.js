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

test('all 16 paired love cards carry a real story-centre description',()=>{
 for(let pairIndex=1;pairIndex<=16;pairIndex++){
  const c=story.create({seed:{pairIndex,isLove:true,themeType:'love'}});
  assert.ok(c.cardBrief&&c.cardBrief!=='undefined','love card '+pairIndex+' has a card brief');
  assert.doesNotMatch(c.storyBrief,/HİKÂYE MERKEZİ:\s*(undefined|null)/);
  assert.match(c.storyBrief,/AŞK KURALI/);
  assert.equal(story.isCoherentConcept(c),true);
 }
});
test('non-love concepts never select a romantic relationship and remain category-aligned',()=>{
 for(let pairIndex=1;pairIndex<=16;pairIndex++)for(let n=0;n<4;n++){
  const c=story.create({seed:{pairIndex,isLove:false,themeType:'non-love'}});
  assert.doesNotMatch(c.relationship,/romantik|aşka dönüşen/i);
  assert.match(c.storyBrief,/AŞK DIŞI KURAL/);
  assert.equal(story.isCoherentConcept(c),true);
 }
});
test('event, conflict, choice and consequence are selected from one coherent arc bundle',()=>{
 for(let n=0;n<48;n++){
  const love=n%2===1,pairIndex=(n%16)+1;
  const c=story.create({seed:{pairIndex,isLove:love,themeType:love?'love':'non-love'}});
  assert.equal(story.isCoherentConcept(c),true,JSON.stringify(c));
 }
 assert.equal(story.arcCount,16);
});
test('500 generated concepts keep a complete brief and pass the coherence validator',()=>{
 for(let i=0;i<500;i++){
  const love=i%2===1,pairIndex=(i%16)+1;
  const c=story.create({seed:{pairIndex,isLove:love,themeType:love?'love':'non-love'}});
  assert.equal(story.isCoherentConcept(c),true);
  assert.ok(c.storyBrief.length<=1400,'story brief length='+c.storyBrief.length);
  assert.doesNotMatch(c.storyBrief,/HİKÂYE MERKEZİ:\s*(undefined|null)/);
 }
});
test('full story brief and prioritized story memory survive the active Stage287 prompt limits',()=>{
 const c=story.create({seed:{pairIndex:1,isLove:true,themeType:'love'}});
 const guidance=[story.guidance(),global.MelodyDnaOriginalStoryMemory.guidance({})].join('\n\n');
 const prompt=global.MelodyDNAStage287.makeLyricsPrompt({dna:'Turkish Pop',language:'Turkish',autoStorySeed:{storyBrief:c.storyBrief},storyDiversityGuidance:guidance});
 assert.ok(c.storyBrief.length>700);
 const selected=prompt.match(/SELECTED CREATIVE INPUT\n(\{[\s\S]*?\})\n\nReturn only/);
 assert.ok(selected,'structured creative input is present');
 assert.equal(JSON.parse(selected[1]).automaticStorySeed,c.storyBrief,'complete Stage302 story brief reaches the writer prompt');
 assert.match(prompt,/STAGE302 MEMORY/);
 assert.match(prompt,/RECENT STORY ANCHORS/);
 assert.ok(guidance.length<=1200,'compact guidance length='+guidance.length);
});
test('full recent history still fits the 1,200-character priority budget',()=>{
 for(let i=0;i<24;i++){
  const love=i%2===1,pairIndex=(i%16)+1;
  const concept=story.create({seed:{pairIndex,isLove:love,themeType:love?'love':'non-love'}});
  story.remember({concept,lyrics:'A different human situation '+i+' with a decision and consequence.'.repeat(4),title:'Story '+i});
  global.MelodyDnaOriginalStoryMemory.remember({title:'Memory '+i,domain:'modern',storyBrief:'Distinct premise '+i,lyrics:'A person makes a difficult choice in story '+i+'.'});
 }
 const guidance=[story.guidance(),global.MelodyDnaOriginalStoryMemory.guidance({})].join('\n\n');
 assert.ok(guidance.length<=1200,'full-history guidance length='+guidance.length);
 assert.match(guidance,/STAGE302 MEMORY/);
 assert.match(guidance,/CROSS-SONG MEMORY/);
 const prompt=global.MelodyDNAStage287.makeLyricsPrompt({dna:'Turkish Pop',language:'Turkish',autoStorySeed:{storyBrief:story.create({seed:{pairIndex:1,isLove:true,themeType:'love'}}).storyBrief},storyDiversityGuidance:guidance});
 const selected=prompt.match(/SELECTED CREATIVE INPUT\n(\{[\s\S]*?\})\n\nReturn only/);
 assert.ok(selected);
 assert.ok(JSON.parse(selected[1]).recentRepetitionHints.includes('STAGE302 MEMORY'));
 assert.ok(JSON.parse(selected[1]).recentRepetitionHints.includes('CROSS-SONG MEMORY'));
});
test('automatic route gives Stage302 and original-story memory priority without adding API calls',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/currentContext\.storyDiversityGuidance=\[stage302StoryEngine\.guidance\(\),currentContext\.storyDiversityGuidance\|\|''\]/);
 assert.doesNotMatch(app,/SongDnaStoryDiversityEngine\?\.guidance\(activeAutoStorySeed/);
 assert.equal((app.match(/postGemini\('\/api\/lyrics',prompt\)/g)||[]).length,1);
});
test('all five runtime mirrors of changed prompt and story engines are byte-identical',()=>{
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const f of ['app.js','stage287-compact-human-songwriting.js','stage302-human-story-engine.js','original-story-memory-engine.js']){
  const base=fs.readFileSync(path.join(root,dirs[0],f));
  for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,f)),base,d+'/'+f);
 }
});