'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const build=global.buildStage288CompletePromptSynthesis;
test('Stage305 hybrid core restores Stage270 naturalness, simplicity and meaning-before-rhyme principles',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},false);
 for(const phrase of ['simple, living, idiomatic voice','Never distort meaning','natural unrhymed line','TURKISH NATURALNESS','forced inversions','smallest effective change'])assert.ok(p.includes(phrase),phrase);
});
test('Stage305 selects a narrative entry point without imposing a fixed plot template',()=>{
 const p=build({primaryMusicDna:'Emotional Trap',language:'Turkish'},true);
 assert.match(p,/Choose the most effective narrative entry point for THIS song/);
 assert.match(p,/These are options, not a mandatory checklist/);
 assert.match(p,/do not force a twist or a plot/);
 assert.match(p,/AUTOMATIC STORY MODE/);
});
test('custom story requests remain authoritative and are not overridden by automatic themes',()=>{
 const p=build({primaryMusicDna:'Modern Trap / Drill',language:'English',userStoryRequest:'A brother and sister reconcile'},false);
 assert.match(p,/USER STORY MODE/);
 assert.match(p,/do not override the request/);
 assert.match(p,/direct, conversational phrasing/);
 assert.match(p,/Never distort meaning/);
});
test('genre-specific poetic intensity and primary Music DNA remain intact',()=>{
 const trap=build({primaryMusicDna:'Modern Trap / Drill',language:'Turkish'},true);
 const melodic=build({primaryMusicDna:'Emotional Trap',language:'Turkish'},true);
 assert.match(trap,/direct, conversational phrasing/);
 assert.match(melodic,/selective melodic imagery/);
 assert.match(trap,/do not flatten the primary Music DNA/);
});
test('successful references teach craft principles only and are never copied',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},true);
 assert.match(p,/Extract only high-level craft principles/);
 assert.match(p,/Never copy or closely imitate/);
});
test('Stage305 baseline data preserves historic samples and means',()=>{
 const d=JSON.parse(fs.readFileSync(path.join(root,'test-results/stage270-and-latest-seven-song-score-baseline.json'),'utf8'));
 assert.equal(d.stage270.sample_count,6);assert.equal(d.stage270.mean,7.25);
 assert.equal(d.latest_seven_song_series.sample_count,7);assert.equal(d.latest_seven_song_series.mean,6.84);
 assert.equal(d.earlier_five_song_series.mean,7.06);
 const mean=d.latest_seven_song_series.scores.reduce((s,x)=>s+x.overall,0)/7;
 assert.ok(Math.abs(mean-d.latest_seven_song_series.mean)<0.01);
 assert.match(d.scoring_provenance,/not application-generated/);
});
test('all Stage288 runtime copies stay byte-identical',()=>{
 const files=['stage288-complete-prompt-synthesis.js','www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets-runtime/www/stage288-complete-prompt-synthesis.js'];
 const contents=files.map(f=>fs.readFileSync(path.join(root,f),'utf8'));
 for(const c of contents.slice(1))assert.equal(c,contents[0]);
});
test('Stage305 release identity and preserved policy are recorded',()=>{
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE305.json'),'utf8'));
 assert.equal(m.package_stage,305);assert.equal(m.application_version,'8.5.48');assert.equal(m.android_version_code,148);
 assert.equal(m.application_id,'com.songdna.studio');assert.equal(m.preserved.stage304_multilingual_editorial,true);
 assert.equal(m.preserved.low_score_delivery_gate,false);assert.equal(m.preserved.automatic_full_song_rewrite,false);assert.equal(m.preserved.render_changed,false);
});
console.log('PASS Stage305 hybrid songwriting tests.');
