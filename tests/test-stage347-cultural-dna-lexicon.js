'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
globalThis.MelodyDNALexicalLibraries={
 RAW_LIBRARIES:{
  'turk-halk-asik-veysel-soz-varligi.json':{description:'Research-guided Âşık Veysel vocabulary profile.',researchBasis:['Research source A'],records:[{expression:'gönül gözü',meaning:'inner insight',usageGuidance:'Use only when meaningful',themes:['irfan'],provenance:'research-guided-original-lexicon'}]},
  'turk-halk-alevi-bektasi-deyis.json':{description:'Alevi-Bektaşi deyiş vocabulary profile.',researchBasis:['Research source B'],records:[{expression:'ikrar',meaning:'commitment',usageGuidance:'Use only in selected tradition',themes:['yol'],provenance:'research-guided-original-lexicon'}]}
 }
};
const engine=require('../cultural-dna-fit-engine.js');
test('Cultural DNA Fit resolves explicitly selected Âşık Veysel lexicon',()=>{
 const profile=engine.selectedProfile({dna:'Türk Halk Müziği',tradition:'Âşık Veysel'});
 assert.equal(profile.id,'asik_veysel');
 assert.ok(profile.sources.includes('Research source A'));
 const prompt=engine.buildAuditPrompt({dna:'Türk Halk Müziği',tradition:'Âşık Veysel'},'Bir gönül gözü yeter.');
 assert.match(prompt,/gönül gözü/);
 assert.match(prompt,/optional research-guided vocabulary/);
});
test('Cultural DNA Fit keeps generic Turkish Folk Music unprofiled',()=>{
 assert.equal(engine.selectedProfile({dna:'Türk Halk Müziği'}),null);
});
test('Alevi-Bektaşi vocabulary is isolated to explicitly selected deyiş context',()=>{
 const profile=engine.selectedProfile({dna:'Türk Halk Müziği',tradition:'Alevi-Bektaşi deyiş'});
 assert.equal(profile.id,'alevi_bektasi');
 assert.ok(profile.sources.includes('Research source B'));
});
