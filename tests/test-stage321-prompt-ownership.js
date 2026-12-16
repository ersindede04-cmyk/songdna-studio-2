'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
global.localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
function context(extra={}){return {dna:'Melodic Trap',primaryMusicDna:'Melodic Trap',style:'Melodic Trap',language:'Turkish',userStoryRequest:'',theme:'Gemini-originated original human experience',songTheme:'MelodiDNA non-love story',editorialStory:global.MelodyDnaEditorialStoryEngine.prepare({explicitCategory:'nonLove'}),storyDiversityGuidance:JSON.stringify({recentOriginalStories:[],recentPlannedPremises:[],repeatedMotifFamilies:[]}),...extra};}

test('selected dominant story premise reaches the active Lyrics prompt once',()=>{
 const c=context(),premise=c.editorialStory.storyBlueprint.premise,p=global.MelodyDNAStage287.makeLyricsPrompt(c);
 assert.ok(p.includes(premise));assert.equal((p.match(/DOMINANT STORY SEED/g)||[]).length,1);
});
test('user story overrides the automatic story seed',()=>{
 const request='İki kardeş annelerinin bakımını paylaşmakta anlaşmazlık yaşıyor.';
 const c=context({userStoryRequest:request,editorialStory:global.MelodyDnaEditorialStoryEngine.prepare({userRequest:request})});
 const p=global.MelodyDNAStage287.makeLyricsPrompt(c);
 assert.ok(p.includes(request));assert.equal((p.match(/DOMINANT STORY SEED/g)||[]).length,0);
});
test('Lyrics receives vocal choices but not production-only profile instructions',()=>{
 const c=context({selectedInstruments:'PRODUCTION_ONLY_INSTRUMENT',technique:{name:'PRODUCTION_ONLY_TECHNIQUE'},globalProfile:{lyrics_guidance:'DUPLICATED_GENRE_LYRICS_PROFILE',arrangement_guidance:'PRODUCTION_ONLY_ARRANGEMENT'},productionProfile:{promptText:'PRODUCTION_ONLY_PROFILE'},sectionArrangementProfile:{promptText:'PRODUCTION_ONLY_SECTION'},fusionProfile:{promptText:'PRODUCTION_ONLY_FUSION'},vocalProfile:{promptText:'KEEP_VOCAL_PERFORMANCE_GUIDANCE'},adlibPlacement:'section-aware gaps'});
 const p=global.MelodyDNAStage287.makeLyricsPrompt(c);
 for(const x of ['PRODUCTION_ONLY_INSTRUMENT','PRODUCTION_ONLY_TECHNIQUE','DUPLICATED_GENRE_LYRICS_PROFILE','PRODUCTION_ONLY_ARRANGEMENT','PRODUCTION_ONLY_PROFILE','PRODUCTION_ONLY_SECTION','PRODUCTION_ONLY_FUSION'])assert.ok(!p.includes(x),x+' leaked into Lyrics');
 assert.ok(p.includes('KEEP_VOCAL_PERFORMANCE_GUIDANCE'));assert.ok(p.includes('section-aware gaps'));
});
test('language guidance contains language-specific prosody only; genre recipe owns genre fit',()=>{
 const language=global.buildStage319LanguageGenreGuidance({language:'Turkish',dna:'Melodic Trap'});
 assert.match(language,/suffix harmony/);assert.doesNotMatch(language,/Melodic Trap|verses|chorus|genre/i);
 assert.match(global.buildStage285BestGenreGuidance({dna:'Melodic Trap',primaryMusicDna:'Melodic Trap'}),/MELODIC TRAP/i);
});
test('conditional chorus guidance adds only a unique delivery contrast',()=>{
 assert.equal(global.buildStage308MelodicChorusGuidance({dna:'Melodic Trap'}),'');
 const arabesk=global.buildStage308MelodicChorusGuidance({dna:'Arabesk'});
 assert.match(arabesk,/MELODIC DELIVERY CONTRAST/);assert.doesNotMatch(arabesk,/rhyme|hook|story|singable|grammar/i);
});
test('story memory is passed as compact evidence data, not duplicated instructions',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/recentOriginalStories/);assert.match(app,/recentPlannedPremises/);assert.match(app,/repeatedMotifFamilies/);
 assert.doesNotMatch(app,/currentContext\.storyDiversityGuidance=\[globalThis\.MelodyDnaOriginalStoryMemory\?\.guidance/);
});
test('all five runtime copies of app and active prompt files are identical',()=>{
 const mirrors=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const name of ['app.js','stage287-compact-human-songwriting.js','stage288-complete-prompt-synthesis.js','stage322-style-prompt-composer.js']){
  const expected=fs.readFileSync(path.join(root,name),'utf8');
  for(const dir of mirrors)assert.equal(fs.readFileSync(path.join(root,dir,name),'utf8'),expected,dir+'/'+name);
 }
});
test('Stage324 release identity is synchronized',()=>{
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(m.stage,324);assert.equal(m.version,'8.5.67');assert.equal(m.android.version_code,167);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 167/);assert.match(g,/versionName = "8\.5\.67"/);
});
