'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const L=require('../lyrics-coherence-engine.js');
const lyrics='(Verse 1)\nGece değil, gerçeği sakladın benden.\n(Verse 2)\nŞimdi neden sustuğunu anlamaya çalışıyorum.\n(Chorus)\nBana başka bir hikâye anlatma.';
const context={language:'Turkish',languageLabel:'Turkish',dna:'Emotional Trap',style:'Melodic Rap',userStoryRequest:'Bir arkadaşın gerçeği saklaması yüzünden güveni sorgulayan anlatıcı.',songTheme:'güven ve dürüstlük',creativeTopic:'saklanan gerçek',creativeStory:'Arkadaşın önemli bir gerçeği gizlemesi ve bunun güveni sarsması',narrativeForm:'birinci tekil anlatım',creativeMood:'kırgınlık',narrator:'gerçeği öğrenen arkadaş',editorialStory:{storyBlueprint:{storyMode:'story',conflict:'dürüstlük ve dostluk arasında seçim'}}};
const issue={line_number:2,section:'Verse 1',exact_quote:'gerçeği sakladın',reason:'İfade bağlamda doğal değil.',severity:'medium',confidence:'high'};

test('focused correction receives the full song and approved story anchors',()=>{
 const p=L.buildFocusedCorrectionPrompt(context,lyrics,issue);
 for(const x of ['AUTHORITATIVE STORY ANCHORS','COMPLETE SONG CONTEXT','saklanan gerçek','gerçeği sakladın','REPLACEMENT RELEVANCE CONTRACT','Do not introduce unrelated'])assert.ok(p.includes(x),x);
});
test('focused and independent suggestions must stay on-topic and may abstain',()=>{
 const focused=L.buildFocusedCorrectionPrompt(context,lyrics,issue);
 const independent=L.buildIndependentReviewPrompt(context,lyrics);
 const audit=L.buildAuditPrompt(context,lyrics);
 for(const p of [focused,independent,audit]){
  assert.match(p,/same story|same subject|complete song topic|approved story anchors|approved premise/i);
  assert.match(p,/leave suggested_replacement empty|return the original phrase unchanged|leave it empty/i);
 }
});
test('automatic correction sees full-song context but can edit target lines only',()=>{
 const p=L.buildAutomaticCorrectionPrompt(context,lyrics,[issue]);
 for(const x of ['COMPLETE SONG CONTEXT','saklanan gerçek','target lines may be changed','omit that edit','approved story plan'])assert.ok(p.includes(x),x);
});
