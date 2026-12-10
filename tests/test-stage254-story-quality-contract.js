'use strict';
const assert=require('node:assert/strict');
const engine=require('../stage254-story-quality-engine.js');

assert.equal(typeof engine.parseAssessment,'function','Stage254 exposes a deterministic assessment parser');
assert.equal(typeof engine.buildAssessmentPrompt,'function','Stage254 exposes a constrained assessment prompt');

const plan={
  theme:'Kuşak çatışması ve takım ruhu',
  topic:'Eski kalecinin genç takıma dönmesi',
  setting:'Mahalle futbol sahası',
  characters:'Eski kaleci ve genç takım',
  mainEvent:'Eski kaleci antrenmana katılır',
  conflict:'Gençler onun yöntemlerine güvenmez',
  turningPoint:'Eski kaleci kritik anda genç oyuncuya alan açar',
  ending:'Takım birlikte yeni bir oyun kurar'
};
const lyrics='[Verse 1]\nEski eldiven durur duvarda\nGenç takım bekler aynı sahada\n[Chorus]\nBirlikte oynarız, birlikte kazanırız';
const fidelity={overallScore:91,verified:true,checks:[]};
const assessment={
  story_plan:{status:'assessed',overall_score:7.4,dimensions:{causal_logic:8,character_motivation:7,setting_timeline:9},issues:[
    {code:'MOTIVATION_GAP',severity:'medium',confidence:0.91,source:'story_plan',quote:'Gençler onun yöntemlerine güvenmez',finding:'Güvensizliğin önceki olayla gerekçesi açıklanmıyor.'},
    {code:'CAUSAL_GAP',severity:'high',confidence:0.88,source:'story_plan',quote:'Bu ifade kaynak planda yok',finding:'Kanıtsız bulgu'}
  ]},
  lyrics:{status:'assessed',overall_score:6.8,dimensions:{semantic_integrity:8,turkish_naturalness:7,section_function:5,originality:7},issues:[
    {code:'SLOGAN_CHORUS',severity:'medium',confidence:0.86,source:'lyrics',quote:'Birlikte oynarız, birlikte kazanırız',finding:'Nakarat genel slogan düzeyinde kalıyor.'}
  ]},
  fidelity:{status:'assessed',overall_score:9.1,dimensions:{event:9,characters:9,conflict:9,turning_point:9,ending:10,chronology:9},issues:[]}
};
const parsed=engine.parseAssessment(assessment,{storyPlan:plan,lyrics,fidelityReport:fidelity});
assert.equal(parsed.storyPlan.status,'assessed');
assert.equal(parsed.storyPlan.score,7.4);
assert.equal(parsed.lyrics.score,6.8);
assert.equal(parsed.fidelity.score,9.1);
assert.notEqual(parsed.storyPlan.score,parsed.lyrics.score,'three domains must not be collapsed into one average');
assert.equal(parsed.storyPlan.issues.length,1,'unverifiable source-plan quote is rejected');
assert.equal(parsed.lyrics.issues.length,1,'lyrics evidence must be present verbatim');
assert.equal(parsed.storyPlan.issues[0].code,'MOTIVATION_GAP');
assert.equal(parsed.storyPlan.issues[0].evidenceVerified,true);
assert.equal(parsed.lyrics.issues[0].evidenceVerified,true);
assert.equal(parsed.storyPlan.dimensions.causal_logic,8);

const noPlan=engine.parseAssessment(assessment,{storyPlan:null,lyrics,fidelityReport:fidelity});
assert.equal(noPlan.storyPlan.status,'insufficient_source');
assert.equal(noPlan.storyPlan.score,null,'no story-plan score may be fabricated from a short brief');
assert.equal(noPlan.lyrics.status,'assessed');
assert.equal(noPlan.fidelity.status,'assessed');

const bounded=engine.parseAssessment({
 story_plan:{status:'assessed',overall_score:14,dimensions:{causal_logic:-3},issues:[]},
 lyrics:{status:'assessed',overall_score:-2,dimensions:{semantic_integrity:14},issues:[]},
 fidelity:{status:'assessed',overall_score:12,dimensions:{event:12},issues:[]}
},{storyPlan:plan,lyrics,fidelityReport:fidelity});
assert.equal(bounded.storyPlan.score,10);
assert.equal(bounded.storyPlan.dimensions.causal_logic,0);
assert.equal(bounded.lyrics.score,0);
assert.equal(bounded.lyrics.dimensions.semantic_integrity,10);
assert.equal(bounded.fidelity.score,10);

const prompt=engine.buildAssessmentPrompt({storyPlan:plan,lyrics,genre:'Melodik Rap'});
for(const marker of ['story_plan','lyrics','fidelity','natural Turkish','causal logic','character motivation','evidence quote'])assert(prompt.toLowerCase().includes(marker.toLowerCase()),'prompt missing '+marker);
assert(prompt.includes('Do not invent missing source details'));
assert(prompt.includes('Do not merge the three scores'));

console.log('PASS Stage254 Story Quality contract: independent scores, insufficient-source handling, bounded dimensions and source-verified findings');
