'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const store=new Map();
const sandbox={localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,String(v))},Math};
sandbox.globalThis=sandbox;
vm.runInNewContext(fs.readFileSync(path.join(root,'story-diversity-engine.js'),'utf8'),sandbox);
const engine=sandbox.SongDnaStoryDiversityEngine;
assert.equal(typeof engine.scoreCoherence,'function','engine exposes a deterministic coherence score for synthetic QA');
const coherent={theme:'Spor ve takım ruhu',isLove:false,role:'mahalle takımının gönüllü antrenörü',place:'amatör bir spor salonunda',trigger:'bir takımın en az konuşan oyuncusunun maç planını değiştirmesi',conflict:'rekabet ederken adil kalabilmek',turn:'rekabetin iki tarafı da geliştirdiğinin anlaşılması',ending:'yarışın sonucu değişmese de iki tarafın birbirini takdir etmesiyle',emotionalMode:'rekabet ve hırs',outcomeType:'mizahi ve hafif',narrativeForm:'iki karakter arasında diyalog'};
const incoherent={...coherent,role:'bir okul yemekhanesinde yıllardır çalışan aşçı',place:'bir radyo stüdyosunun kayıt odasında',conflict:'bir dili korumak ile yeni kuşağa ulaşmak arasında yol bulmak',turn:'bir karakterin kendi hatasını başkasına yüklediğini kabul etmesi',ending:'bir karakterin sahneden alkış beklemeden ayrılmasıyla'};
const strong=engine.scoreCoherence(coherent),weak=engine.scoreCoherence(incoherent);
assert.ok(strong>=70,'causally aligned sports seed scores at least 70');
assert.ok(strong>weak+20,'unrelated role, setting and conflict materially lower coherence');
const generated=[];
for(let i=0;i<32;i++){
 const seed=engine.generate();
 assert.ok(Number.isFinite(seed.coherenceScore),'generated seed reports its coherence score');
 assert.ok(seed.coherenceScore>=55,'automatic seed selection avoids very weak combinations');
 if(i===0){assert.equal(engine.readCycleCount(),0,'seed selection alone never advances the successful-production cycle');assert.equal(engine.read().length,0,'seed selection alone never writes story history');}
 generated.push(seed);engine.remember(seed.topic,'synthetic delivered lyrics '+i,seed);
}
assert.deepEqual(generated.map((s,i)=>s.isLove?i+1:null).filter(Boolean),Array.from({length:16},(_,i)=>(i+1)*2));
for(let i=8;i<generated.length;i++){const recent=generated.slice(i-8,i);for(const key of ['role','place','trigger','conflict','turn','ending','emotionalMode','outcomeType','narrativeForm'])assert(!recent.some(x=>x[key]===generated[i][key]),key+' keeps the eight-success cooldown');}
assert.equal(engine.readCycleCount(),32,'only remembered successful productions advance the cycle');
console.log('PASS Stage252 story coherence: causal alignment, weak-combination rejection, 32-slot pairing and eight-success cooldown');
