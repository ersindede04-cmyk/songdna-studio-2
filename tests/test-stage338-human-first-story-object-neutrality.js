'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const story=require('../stage315-editorial-story-engine.js');
require('../stage287-compact-human-songwriting.js');
require('../stage288-complete-prompt-synthesis.js');
const L=require('../lyrics-coherence-engine.js');
const C=require('../score-calibration-engine.js');

test('Stage338 keeps the Stage334 causal arc and makes objects optional rather than forbidden',()=>{
 const s=story.prepare({explicitCategory:'nonLove'});const b=s.storyBlueprint;
 for(const k of ['protagonist','relationship','openingEvent','goal','obstacle','development','decision','decisionReason','consequence','pov'])assert.ok(b[k],k);
 const c={dna:'Melodic Trap',primaryMusicDna:'Melodic Trap',language:'Turkish',bpm:105,editorialStory:s,storyDiversityGuidance:'recently used object-led plot'};
 const p=global.MelodyDNAStage287.makeLyricsPrompt(c);
 assert.match(p,/HUMAN-FIRST:/);assert.match(p,/OBJECT TEST/);assert.match(p,/Objects are optional/i);
 assert.match(p,/event → goal vs obstacle → development changing the options → motivated decision → consequence/);
});

test('Independent story editor checks human agency and object-led plotting without banning meaningful objects',()=>{
 const p=L.buildIndependentReviewPrompt({language:'Turkish'},'(Verse 1)\nBir mektup geldi.\n(Verse 2)\nKardeşim kararını değiştirdi.');
 assert.match(p,/HUMAN-FIRST \/ OBJECT-NEUTRAL STORY/);assert.match(p,/neither required nor forbidden/);assert.match(p,/do not penalize them/);
});

test('Final adjudicator validates object function rather than applying a prop quota',()=>{
 const p=L.buildFinalEditorialReviewPrompt({language:'Turkish'},'(Verse 1)\nBir fotoğrafı sakladım.');
 assert.match(p,/object-led plotting that substitutes props for human action/);assert.match(p,/never recommend deleting a meaningful object merely to satisfy a quota/);
});

test('Four specialist scores remain independent and Final Gemini remains non-scoring',()=>{
 const g=C.deliveryGate([{domain:'LYRICMIND',status:'assessed',overallScore:5.4},{domain:'independentReview',status:'assessed',overallScore:6.1},{domain:'musicFit',status:'assessed',overallScore:8.4},{domain:'culturalFit',status:'not_applicable',overallScore:null}]);
 assert.equal(g.score,null);assert.equal(g.scoreAveraging,false);assert.deepEqual(g.applicable.map(x=>x.score),[5.4,6.1,8.4]);
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/await stage\('lyricMind'/);assert.match(app,/await stage\('independentReview'/);assert.match(app,/await stage\('musicFit'/);assert.match(app,/buildFinalEditorialReviewPrompt/);assert.match(app,/Final Gemini puan vermez/);
});

test('Stage338 preserves two-touch phrase correction and full post-edit re-audit',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/function attachTwoStepPhraseCorrection\(/);assert.match(app,/Promise\.resolve\(\)\.then\(\(\)=>window\.SongDnaRunUnifiedCreativeAudit\?\.\(\)\)/);
});
