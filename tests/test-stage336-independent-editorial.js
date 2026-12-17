const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const L=require('../lyrics-coherence-engine.js');
const C=require('../score-calibration-engine.js');
const M=require('../music-fit-engine.js');
const CULT=require('../cultural-dna-fit-engine.js');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
const lyrics='(Verse 1)\nA choice changes everything.\n(Verse 2)\nThe road is now different.';
const ctx={language:'Turkish',editorialStory:{storyBlueprint:{storyMode:true}}};
const storyKeys=['causal_coherence','event_progression','conflict_development','character_motivation','emotional_arc','resolution_strength','originality_cliche_resistance'];

test('independent story reviewer uses a separate seven-dimension narrative rubric',()=>{
 const prompt=L.buildIndependentReviewPrompt(ctx,lyrics);
 for(const key of storyKeys)assert(prompt.includes(key),key);
 assert(!prompt.includes('language_naturalness'));
 assert(prompt.includes('You have NOT seen LYRICMIND'));
 assert(prompt.includes('OPENING EVENT'));
 assert(prompt.includes('A wish, promise or request to talk is not automatically a decision'));
});

test('independent story scores are parsed and calibrated only against their own rubric',()=>{
 const line_reviews=[
  {line_number:1,exact_line:'(Verse 1)',status:'structural',note:'Section label'},
  {line_number:2,exact_line:'A choice changes everything.',status:'clean',note:'Narrative line'},
  {line_number:3,exact_line:'(Verse 2)',status:'structural',note:'Section label'},
  {line_number:4,exact_line:'The road is now different.',status:'clean',note:'Narrative line'}
 ];
 const checks=['opening_event','conflict','development','decision_reason','outcome'].map(key=>({key,status:'clear',evidence:[{line_number:key==='opening_event'||key==='conflict'?2:4,quote:key==='opening_event'||key==='conflict'?'A choice changes everything.':'The road is now different.'}],finding:'Evidence-backed story check.'}));
 const raw={overall:'good',overall_score:8.4,scores:Object.fromEntries(storyKeys.map(k=>[k,8.4])),summary:'Story-specific review.',line_reviews,story_map:{checks},issues:[]};
 const result=L.parseAuditResponse(JSON.stringify(raw),lyrics,ctx,{domain:'independentReview',calibrationDomain:'independentReview',scoreKeys:storyKeys});
 assert.equal(result.domain,'independentReview');assert.equal(result.scoreDomain,'independentReview');assert.equal(result.status,'assessed');assert.equal(result.overallScore,8.4);
 assert.equal(result.calibration.independentDomain,'independentReview');
});


test('all specialist ledgers recognize Suno parenthesized section labels as structural',()=>{
 const line_reviews=[
  {line_number:1,exact_line:'(Verse 1)',status:'structural',note:'Section label'},
  {line_number:2,exact_line:'A choice changes everything.',status:'compatible',note:'Phrase fits the selected groove'},
  {line_number:3,exact_line:'(Verse 2)',status:'structural',note:'Section label'},
  {line_number:4,exact_line:'The road is now different.',status:'compatible',note:'Phrase fits the selected groove'}
 ];
 const musicScores={lyrics_to_dna:8.2,tempo_and_phrase_flow:8.1,vocal_delivery_fit:8.0,section_and_hook_structure:8.2,transition_and_energy_fit:8.0,arrangement_role_fit:8.1};
 const music=M.parseAuditResponse(JSON.stringify({status:'assessed',overall_score:8.1,scores:musicScores,summary:'Musical review',line_reviews,issues:[]}),lyrics);
 assert.equal(music.reviewCoverage.complete,true);assert.equal(music.reviewCoverage.structuralLines,2);
 const cultureLines=line_reviews.map(x=>({...x,status:x.status==='structural'?'structural':'neutral'}));
 const cultureScores={tradition_identity:8.2,regional_accuracy:8.1,poetic_form:8.0,language_register:8.2,imagery_theme:8.0,performability:8.1,cultural_consistency:8.1};
 const source=CULT.PROFILES.bozlak.sources[0];
 const culture=CULT.parseAuditResponse(JSON.stringify({status:'assessed',profile_id:'bozlak',overall_score:8.1,scores:cultureScores,summary:'Cultural review',evidence:[{claim:'Source-backed profile reference',source}],line_reviews:cultureLines,issues:[]}),lyrics,{dna:'Bozlak',style:'Bozlak'});
 assert.equal(culture.reviewCoverage.complete,true);assert.equal(culture.reviewCoverage.structuralLines,2);
});

test('delivery gate never averages or changes specialist scores',()=>{
 const gate=C.deliveryGate([{domain:'LYRICMIND',status:'assessed',overallScore:5.6},{domain:'independentReview',status:'assessed',overallScore:9.2},{domain:'musicFit',status:'assessed',overallScore:8.1},{domain:'culturalFit',status:'not_applicable',overallScore:null}]);
 assert.equal(gate.score,null);assert.equal(gate.scoreAveraging,false);assert.equal(gate.aggregation,'none-independent-domain-scores-only');
 assert.deepEqual(gate.applicable.map(x=>x.score),[5.6,9.2,8.1]);assert.deepEqual(gate.below,['LYRICMIND']);
 assert.equal(gate.advisoryOnly,true);
});

test('Final Gemini receives line-level positions and must reconcile disagreements without scoring',()=>{
 const prompt=L.buildFinalEditorialReviewPrompt(lyrics,{lyricMind:{status:'assessed',overallScore:5.6,lineReviews:[{line_number:2,exact_line:'A choice changes everything.',status:'issue',note:'Language problem'}],issues:[]},independent:{status:'assessed',overallScore:9.2,lineReviews:[{line_number:2,exact_line:'A choice changes everything.',status:'clean',note:'Story line is coherent'}],issues:[]}});
 assert(prompt.includes('CONFLICT RESOLUTION IS REQUIRED'));assert(prompt.includes('silence or a missing line-review entry is NOT approval'));
 assert(prompt.includes('DO NOT SCORE'));assert(prompt.includes('conflict_review_complete'));
 assert(!prompt.includes('"overall_score":'));assert(!prompt.includes('"scores":{'));
});

test('Final Gemini parser returns verified conflicts but no score',()=>{
 const line_reviews=[
  {line_number:1,exact_line:'(Verse 1)',status:'structural',note:'Section label'},
  {line_number:2,exact_line:'This line is disputed.',status:'clean',note:'The narrative function is valid; the wording is resolved by a separate language finding.'},
  {line_number:3,exact_line:'(Verse 2)',status:'structural',note:'Section label'},
  {line_number:4,exact_line:'This line resolves.',status:'clean',note:'No verified issue'}
 ];
 const raw={summary:'One conflict was resolved by comparing criteria.',conflict_review_complete:true,conflicts:[{line_number:2,exact_quote:'This line is disputed.',conflict_type:'different_domain_scope',positions:[{engine:'LYRICMIND',position:'criticizes',criterion:'language naturalness',reason:'The collocation is unnatural.'},{engine:'independentReview',position:'supports',criterion:'story causality',reason:'The line advances the narrative.'}],resolution:'Both can be true: the narrative function works but the wording is unnatural.',confidence:'high'}],line_reviews,issues:[],limitations:[]};
 const result=L.parseFinalEditorialReview(JSON.stringify(raw),'(Verse 1)\nThis line is disputed.\n(Verse 2)\nThis line resolves.',ctx);
 assert.equal(result.status,'assessed');assert.equal(result.overallScore,null);assert.equal(result.scoreAuthority,false);
 assert.equal(result.conflicts.length,1);assert.match(result.conflicts[0].resolution,/Both can be true/);
});

test('Final Gemini cannot mark conflict review complete with missing engine positions',()=>{
 const line_reviews=[{line_number:1,exact_line:'Line one.',status:'clean',note:'ok'}];
 const raw={summary:'Incomplete conflict ledger.',conflict_review_complete:true,conflicts:[{line_number:1,exact_quote:'Line one.',conflict_type:'unresolved',positions:[{engine:'LYRICMIND',position:'criticizes',criterion:'language',reason:'flagged'}],resolution:'Only one engine position.'}],line_reviews,issues:[]};
 const result=L.parseFinalEditorialReview(JSON.stringify(raw),'Line one.',ctx);
 assert.equal(result.status,'incomplete_review');assert.equal(result.conflictReviewComplete,false);
});

test('P1/P2 criteria reach the language and music reviewers',()=>{
 const lyricPrompt=L.buildAuditPrompt(ctx,lyrics),musicPrompt=M.buildAuditPrompt(ctx,lyrics);
 for(const phrase of ['P1/P2 SONGWRITING QUALITY CHECKS','new event','central conflict','ready-made poetic formulas','LONG-LINE VOCAL FLOW','THEMATIC UNITY','AD-LIB / MELODIC SPACE'])assert(lyricPrompt.includes(phrase),phrase);
 for(const phrase of ['P1 LONG-LINE FLOW','P1 CHORUS HOOK','P2 AD-LIB / MELODIC EMPHASIS'])assert(musicPrompt.includes(phrase),phrase);
});


test('BAŞKA ŞEHİR regression phrases are included in every relevant review context',()=>{
 const fixture=JSON.parse(fs.readFileSync(path.join(__dirname,'fixtures/stage336-baska-sehir-regression.json'),'utf8'));
 const regressionLyrics=fixture.phrases.map(x=>'('+x+')').join('\n');
 const language=L.buildAuditPrompt(ctx,regressionLyrics),story=L.buildIndependentReviewPrompt(ctx,regressionLyrics),final=L.buildFinalEditorialReviewPrompt(ctx,regressionLyrics,{lyricMind:{status:'assessed',issues:[]},independent:{status:'assessed',issues:[]}});
 for(const phrase of fixture.phrases){assert(language.includes(phrase),phrase+' missing from LYRICMIND context');assert(story.includes(phrase),phrase+' missing from story-editor context');assert(final.includes(phrase),phrase+' missing from final context');}
});

test('accepted phrase edits trigger a complete new unified audit and no composite score is displayed',()=>{
 assert.match(app,/Promise\.resolve\(\)\.then\(\(\)=>window\.SongDnaRunUnifiedCreativeAudit\?\.\(\)\)/);
 assert.match(app,/Final Gemini puan vermez/);assert.doesNotMatch(app,/editorialScoreSpread/);
 assert.match(app,/specialistScores/);assert.match(app,/aggregation:'none'/);
 assert.match(app,/x\.domain\+'\|'/);
});
