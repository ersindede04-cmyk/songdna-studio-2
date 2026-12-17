'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
const L=require(path.join(root,'lyrics-coherence-engine.js'));
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const sample='[Verse 1]\nKapıya kilit vuruldu, ortak alan kapandı.\n[Verse 2]\nMahalleli dilekçeyi belediyeye sundu.\n[Outro]\nKilit açıldı, herkes yeniden bir arada.';
test('active Gemini Lyrics prompt receives Stage340 language and causal gates',()=>{
 const p=global.MelodyDNAStage287.makeLyricsPrompt({dna:'Emotional Trap, Melodic Rap, Cloud Rap',primaryMusicDna:'Emotional Trap, Melodic Rap, Cloud Rap',language:'Turkish',bpm:105,userStoryRequest:'A community tries to protect its shared space'});
 assert.match(p,/STAGE340 WRITER GATE/);
 assert.match(p,/A request is not approval/);
 assert.match(p,/Keep the chorus specific, not a generic slogan/);
});
test('LYRICMIND checks idiomatic phrases and unsupported outcome claims',()=>{
 const p=L.buildAuditPrompt({language:'Turkish',editorialStory:{storyBlueprint:{storyMode:'story'}}},sample);
 assert.match(p,/IDIOMATIC LANGUAGE EVIDENCE/);
 assert.match(p,/natural spoken word order/);
 assert.match(p,/Rhyme never validates unnatural wording/);
 assert.match(p,/STORY MAP EVIDENCE CONTRACT/);
});
test('independent story reviewer distinguishes request from approval',()=>{
 const p=L.buildIndependentReviewPrompt({language:'Turkish'},sample);
 assert.match(p,/OUTCOME EVIDENCE/);
 assert.match(p,/submitted request\/proposal from approval/);
 assert.match(p,/Require lyric evidence/);
});
test('Final Gemini checks causal bridges and cannot invent institutional success',()=>{
 const p=L.buildFinalEditorialReviewPrompt({language:'Turkish'},sample,{});
 assert.match(p,/submitted file\/request is not approval/);
 assert.match(p,/Do not invent an institutional response/);
 assert.match(p,/DO NOT SCORE/);
});
test('no extra generation endpoint, score layer or automatic rewrite was introduced',()=>{
 const prompt=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.doesNotMatch(prompt,/postGemini\s*\(|fetch\s*\(|\/api\//);
 assert.equal((fs.readFileSync(path.join(root,'app.js'),'utf8').match(/postGemini\('\/api\/lyrics',prompt\)/g)||[]).length,1);
});
test('runtime mirrors, build identity and independent score policy are synchronized',()=>{
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const file of ['stage288-complete-prompt-synthesis.js','lyrics-coherence-engine.js','index.html','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE340.json']){
  const b=fs.readFileSync(path.join(root,file));
  for(const d of dirs) assert.deepEqual(fs.readFileSync(path.join(root,d,file)),b,d+'/'+file);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(m.stage,340);assert.equal(m.version,'8.5.81');assert.equal(m.android.version_code,181);
 const pkg=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE340.json'),'utf8'));
 assert.equal(pkg.package_stage,340);assert.equal(pkg.score_policy.score_averaging,false);assert.equal(pkg.score_policy.final_gemini_scoring,false);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 181/);assert.match(g,/versionName = "8\.5\.81"/);
});
