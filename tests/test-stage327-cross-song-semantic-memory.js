'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const store=new Map();
global.localStorage={
 getItem:key=>store.has(key)?store.get(key):null,
 setItem:(key,value)=>store.set(key,String(value)),
 removeItem:key=>store.delete(key)
};
const engine=require('../stage302-human-story-engine.js');

test('engine upgrades its memory schema without changing the existing storage key',()=>{
 assert.equal(engine.version,2);
 assert.equal(engine.key,'melodydna_stage302_story_concepts_v1');
});

test('successful lyrics save compact evidence from Verse 1, Verse 2 and chorus',()=>{
 engine.clear();
 const concept={signature:'family|decision|siblings|truth|accountability',cardId:'family',eventId:'decision',relationship:'kardeşler',conflict:'aile içi karar',choice:'gerçeği söylemek',outcome:'sorumluluk',themeType:'non-love',theme:'Aile'};
 const lyrics='Başlık: Bir Karar\n\n(Verse 1)\nKardeşim o gün kimseye bakmadı.\nHerkes onun kararını bekliyordu.\n\n(Chorus)\nBu kez gerçeği saklamayacağım.\n\n(Verse 2)\nToplantıda ilk ben ayağa kalktım.\nOlanları başından sonuna anlattım.\n\n(Bridge)\nYarın ne olur bilmiyorum.';
 assert.equal(engine.remember({concept,lyrics,title:'Bir Karar'}),true);
 const saved=engine.read()[0];
 assert.match(saved.storyEvidence,/Kardeşim o gün kimseye bakmadı/);
 assert.match(saved.storyEvidence,/Toplantıda ilk ben ayağa kalktım/);
 assert.match(saved.storyEvidence,/Bu kez gerçeği saklamayacağım/);
 assert.ok(saved.storyEvidence.length<=460);
 assert.ok(saved.lyricsSignature.length<=1800);
});

test('cross-song guidance includes real lyric evidence, not only concept labels',()=>{
 engine.clear();
 const concept={signature:'x1',cardId:'family',eventId:'decision',relationship:'kardeşler',conflict:'aile kararı',choice:'gerçeği söylemek',outcome:'yüzleşme'};
 engine.remember({concept,title:'Bir Karar',lyrics:'(Verse 1)\nKardeşim o gün kimseye bakmadı.\nHerkes onun kararını bekliyordu.\n(Chorus)\nBu kez gerçeği saklamayacağım.\n(Verse 2)\nToplantıda ilk ben ayağa kalktım.'});
 const guidance=engine.guidance();
 assert.match(guidance,/RECENT ACTUAL LYRIC EVIDENCE/);
 assert.match(guidance,/Bir Karar/);
 assert.match(guidance,/Kardeşim o gün kimseye bakmadı/);
 assert.match(guidance,/Compare the meaning and event sequence/);
});

test('guidance remains bounded to five short recent story excerpts',()=>{
 engine.clear();
 for(let i=0;i<9;i++){
  const concept={signature:'sig-'+i,cardId:'family',eventId:'decision-'+i,relationship:'relation-'+i,conflict:'conflict-'+i,choice:'choice-'+i,outcome:'outcome-'+i};
  engine.remember({concept,title:'Song '+i,lyrics:'(Verse 1)\n'+('Unique story line '+i+' ').repeat(12)+'\n(Chorus)\nA different hook '+i+'\n(Verse 2)\nA consequence '+i});
 }
 const guidance=engine.guidance();
 assert.ok(guidance.includes('Song 8'));
 assert.ok(guidance.includes('Song 4'));
 assert.ok(!guidance.includes('Song 3'));
 assert.ok(guidance.length<5000);
});

test('legacy memory entries without storyEvidence remain readable',()=>{
 engine.clear();
 engine.write([{signature:'legacy',eventId:'decision',relation:'friends',conflict:'trust',choice:'speak',lyricsSignature:'legacy lyric memory'}]);
 const guidance=engine.guidance();
 assert.match(guidance,/legacy lyric memory/);
});

test('the story-memory module adds no network call or Gemini request',()=>{
 const fs=require('node:fs');
 const source=fs.readFileSync(require.resolve('../stage302-human-story-engine.js'),'utf8');
 assert.doesNotMatch(source,/\bfetch\s*\(|XMLHttpRequest|\/api\/|generateContent/);
});
