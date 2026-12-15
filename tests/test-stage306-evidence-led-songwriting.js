'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const build=global.buildStage288CompletePromptSynthesis;

test('Stage306 prompt order is human-first and prioritizes meaning before technique',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},true);
 const items=['Follow the user brief','primary Music DNA','Originality comes from a distinctive human angle','Objects, places, weather and sensory details are allowed','Give the chorus one song-specific central thought'];
 let last=-1; for(const item of items){const at=p.indexOf(item);assert.ok(at>last,item);last=at;}
});
test('objects are allowed but never required, quota-controlled or decorative',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B',language:'Turkish'},true);
 assert.match(p,/Objects, places, weather and sensory details are allowed, but none is required/);
 assert.match(p,/decorative inventory/);assert.match(p,/satisfy a quota/);
 assert.match(p,/swap one familiar prop for another/);assert.match(p,/soft originality cue, never as a ban/);
});
test('story progression is conditional and groove-led forms are not forced into plots',()=>{
 const p=build({primaryMusicDna:'Organic Afro House',language:'Turkish'},true);
 assert.match(p,/Do not manufacture drama/);assert.match(p,/Do not force every verse to introduce a new event/);
 assert.match(p,/compact motif, repetition, call-and-response/);assert.match(p,/do not let it impose a plot on a groove-led song/);
});
test('successful genre-specific writing lenses remain active',()=>{
 const afro=build({primaryMusicDna:'Organic Afro House',language:'English'},true);
 const trap=build({primaryMusicDna:'Modern Trap / Drill',language:'English'},true);
 const melodic=build({primaryMusicDna:'Emotional Trap',language:'English'},true);
 const boom=build({primaryMusicDna:'Boom Bap / Soul Hip-Hop',language:'English'},true);
 assert.match(afro,/short, breathable, groove-led phrases/);assert.match(trap,/direct, conversational phrasing/);
 assert.match(melodic,/selective melodic imagery/);assert.match(boom,/grounded observations/);
});
test('primary Music DNA remains authoritative over secondary styles',()=>{
 const p=build({primaryMusicDna:'Modern Trap / Drill',secondaryStyles:['Organic Afro House'],language:'English'},false);
 assert.match(p,/primary Music DNA as the writing identity/);assert.match(p,/Secondary styles are layers, not replacements/);
});
test('Turkish and non-Turkish language guidance are distinct',()=>{
 const tr=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},false);
 const en=build({primaryMusicDna:'Pop',language:'English'},false);
 assert.match(tr,/TURKISH NATURALNESS/);assert.match(tr,/forced inversions/);
 assert.match(en,/LANGUAGE NATURALNESS/);assert.match(en,/Never transfer Turkish or English rules/);
});
test('custom brief remains authoritative and automatic story concept remains optional',()=>{
 const custom=build({primaryMusicDna:'Modern Trap / Drill',language:'English',userStoryRequest:'A brother and sister reconcile'},false);
 const automatic=build({primaryMusicDna:'Emotional Trap',language:'Turkish'},true);
 assert.match(custom,/USER STORY MODE/);assert.match(custom,/Do not override the request/);
 assert.match(automatic,/AUTOMATIC STORY MODE/);assert.match(automatic,/optional narrative grounding/);
});
test('calibration data preserves historical peaks and states evidence limits',()=>{
 const d=JSON.parse(fs.readFileSync(path.join(root,'test-results/STAGE306-EVIDENCE-CALIBRATION.json'),'utf8'));
 assert.equal(d.common_craft.stage270_mean,7.25);
 assert.ok(d.genre_reference_peaks.some(x=>x.music_dna==='Turkish Pop'&&x.score===7.8));
 assert.ok(d.genre_reference_peaks.some(x=>x.music_dna==='Organic Afro House'&&x.score===7.6));
 assert.ok(d.stage291_examples.some(x=>x.title==='Kahve Lekesi'&&x.score===8.1));
 assert.equal(d.stage291_examples[0].prompt_command_order_verified,false);
 assert.equal(d.motif_policy.objects_allowed,true);assert.equal(d.motif_policy.objects_required,false);
 assert.match(d.limits.join(' '),/not matched A\/B tests/);
});
test('runtime prompt copies remain byte-identical',()=>{
 const files=['stage288-complete-prompt-synthesis.js','www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets-runtime/www/stage288-complete-prompt-synthesis.js'];
 const contents=files.map(f=>fs.readFileSync(path.join(root,f),'utf8'));for(const c of contents.slice(1))assert.equal(c,contents[0]);
});
test('Stage306 package manifest preserves product boundaries',()=>{
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE306.json'),'utf8'));
 assert.equal(m.package_stage,306);assert.equal(m.application_version,'8.5.49');assert.equal(m.android_version_code,149);
 assert.equal(m.application_id,'com.songdna.studio');assert.equal(m.object_policy.quota,false);
 assert.equal(m.preserved.additional_generation_api_calls,0);assert.equal(m.preserved.low_score_delivery_gate,false);
 assert.equal(m.preserved.automatic_full_song_rewrite,false);assert.equal(m.preserved.render_deployed,false);
});
