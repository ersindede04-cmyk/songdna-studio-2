'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const engine=require(path.join(root,'stage254-story-quality-engine.js'));
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
const appMirrors=[
 'www/app.js',
 'android-wrapper/app/src/main/assets/app.js',
 'android-wrapper/app/src/main/assets/www/app.js',
 'android-wrapper/app/src/main/assets-runtime/www/app.js'
];
const htmlMirrors=[
 'www/index.html',
 'android-wrapper/app/src/main/assets/index.html',
 'android-wrapper/app/src/main/assets/www/index.html',
 'android-wrapper/app/src/main/assets-runtime/www/index.html'
];
const engineMirrors=[
 'www/stage254-story-quality-engine.js',
 'android-wrapper/app/src/main/assets/stage254-story-quality-engine.js',
 'android-wrapper/app/src/main/assets/www/stage254-story-quality-engine.js',
 'android-wrapper/app/src/main/assets-runtime/www/stage254-story-quality-engine.js'
];

const lyrics='[Verse 1]\nEski mektup çekmecede\n[Chorus]\nAnne aldı ellerine';
const verified={verified:true,score:91};
const noPlan=engine.parseAssessment({
 story_plan:{status:'insufficient_source'},
 lyrics:{status:'assessed',overall_score:8,issues:[]},
 fidelity:{status:'insufficient_source'}
},{storyPlan:null,lyrics,fidelityReport:verified});
assert.equal(noPlan.storyPlan.status,'insufficient_source');
assert.equal(noPlan.storyPlan.score,null);
assert.equal(noPlan.fidelity.status,'assessed');
assert.equal(noPlan.fidelity.score,9.1,'verified Stage252 score must be reused from context.score');
assert.equal(noPlan.advisoryOnly,true);
assert.equal(noPlan.aggregation,'independent-domains-no-cross-domain-average');

const unverified=engine.parseAssessment({
 story_plan:{status:'insufficient_source'},
 lyrics:{status:'assessed',overall_score:8,issues:[]},
 fidelity:{status:'insufficient_source'}
},{storyPlan:null,lyrics,fidelityReport:{verified:false,score:91}});
assert.equal(unverified.fidelity.status,'insufficient');
assert.equal(unverified.fidelity.score,null);

const prompt=engine.buildAssessmentPrompt({storyPlan:null,lyrics});
assert.match(prompt,/No approved Story Plan is supplied/);
assert.match(prompt,/Return story_plan and fidelity as insufficient_source/i);

assert.match(app,/void runStage254StoryQualityAssessment\(contextSnapshot,finalLyrics,request,contextRevision\)/);
assert.match(app,/storyQualityAssessment=assessment/);
assert.match(app,/stage254StoryQualityRequest/);
assert.match(app,/lyricsCoherenceContextRevision===contextRevision/);
assert.match(app,/deliveryDecision='delivered-rating-advisory'/);
assert.ok(app.indexOf('renderLyricsCoherenceReport(report,finalLyrics)')<app.indexOf('void runStage254StoryQualityAssessment('));
assert.ok(app.indexOf('void runStage254StoryQualityAssessment(')<app.indexOf('const scoreRows='));
const helperStart=app.indexOf('async function runStage254StoryQualityAssessment');
const helperEnd=app.indexOf('async function runLyricsCoherenceAudit',helperStart);
const helper=app.slice(helperStart,helperEnd);
assert.match(helper,/catch\(error\)/,'Stage254 request failure must be isolated');
assert.match(helper,/auditRequest===lyricsCoherenceState\.request/,'stale audit requests must be discarded');
assert.match(helper,/contextRevision===lyricsCoherenceContextRevision/,'stale context revisions must be discarded');
assert.doesNotMatch(helper,/qualityTargetMet|deliveryEligible|deliveryDecision|commitSongThemeCycle|rememberStory/,'Stage254 must not modify delivery or memory decisions');

for(const rel of appMirrors)assert.equal(fs.readFileSync(path.join(root,rel),'utf8'),app,rel+' app mirror mismatch');
for(const rel of htmlMirrors){
 const html=fs.readFileSync(path.join(root,rel),'utf8');
 const stage=html.indexOf('stage254-story-quality-engine.js');
 const appAt=html.indexOf('app.js');
 assert.ok(stage>=0&&stage<appAt,rel+' must load Stage254 before app.js');
 assert.equal(html,fs.readFileSync(path.join(root,'index.html'),'utf8'),rel+' HTML mirror mismatch');
}
const engineText=fs.readFileSync(path.join(root,'stage254-story-quality-engine.js'),'utf8');
for(const rel of engineMirrors)assert.equal(fs.readFileSync(path.join(root,rel),'utf8'),engineText,rel+' engine mirror mismatch');
console.log('PASS Stage254 advisory runtime integration: verified fidelity reuse, no-plan fallback, stale guards, script order and 5-way mirrors');
