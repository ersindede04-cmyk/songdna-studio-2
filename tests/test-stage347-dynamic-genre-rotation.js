'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const engine=require('../dynamic-production-intelligence-engine.js');
function memory(){const m=new Map();return {getItem:k=>m.has(k)?m.get(k):null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)};}
test('dynamic genre mode ignores a manually selected approach and follows the family rotation',()=>{
 const storage=memory(),input={dnaName:'Emotional Trap',style:'Emotional Trap'};
 const initial=engine.recommend(input,{storage});
 const manual=initial.items.at(-1);
 const dynamic=engine.recommendForMode({...input,recommendationId:manual.id},'dynamicGenre',manual.id,{storage});
 assert.equal(dynamic.selected.id,initial.selected.id);
 assert.equal(dynamic.family,'melodicTrap');
 engine.advance(dynamic.family,storage);
 const next=engine.recommendForMode(input,'dynamicGenre',manual.id,{storage});
 assert.notEqual(next.selected.id,dynamic.selected.id);
 assert.equal(next.family,'melodicTrap');
});
test('dynamic genre rotation remains isolated between selected primary genres',()=>{
 const storage=memory();
 const a=engine.recommendForMode({dnaName:'Afro House'},'dynamicGenre','DPI-DANCE-SPEED',{storage});
 assert.equal(a.family,'electronic');
 assert.notEqual(a.selected.id,'DPI-DANCE-SPEED');
 engine.advance('electronic',storage);
 const b=engine.recommendForMode({dnaName:'Emotional Trap'},'dynamicGenre','DPI-TRAP-ORGANIC',{storage});
 assert.equal(b.family,'melodicTrap');
 assert.equal(b.rotationIndex,0);
});
test('manual mode continues to respect an explicitly selected production approach',()=>{
 const input={dnaName:'Emotional Trap'};const all=engine.recommend(input);const chosen=all.items.at(-1);
 const manual=engine.recommendForMode(input,'manual',chosen.id);
 assert.equal(manual.selected.id,chosen.id);
});
test('active app context uses the mode-aware existing production intelligence API',()=>{
 const app=fs.readFileSync(path.join(__dirname,'..','app.js'),'utf8');
 assert.match(app,/recommendForMode\(dynamicProductionInput,v\('musicDnaMode'\)/);
 assert.match(app,/SongDnaDynamicProductionIntelligence\?\.advance/);
});
