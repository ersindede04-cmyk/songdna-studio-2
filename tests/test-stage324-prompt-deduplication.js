'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
global.localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
require(path.join(root,'stage322-style-prompt-composer.js'));
function lyricContext(){return {dna:'Boom Bap / Soul Hip-Hop',primaryMusicDna:'Boom Bap / Soul Hip-Hop',style:'Boom Bap, Soul Hip-Hop, Organic Drums',language:'Turkish',bpm:105,energy:'high energy',mainVoice:'Turkish lead vocals',back:'genre-appropriate harmonies',adlib:'tasteful varied ad-libs',adlibPlacement:'section-aware',vocalDelivery:'natural dry vocals',fusion:'none',theme:'',userStoryRequest:'',notes:'',exclude:'',editorialStory:global.MelodyDnaEditorialStoryEngine.prepare({explicitCategory:'nonLove'}),storyDiversityGuidance:JSON.stringify({recentOriginalStories:[],recentPlannedPremises:[],repeatedMotifFamilies:[]})};}
function styleContext(){return {dna:'Melodic Trap',style:'Melodic Trap',language:'Turkish',bpm:105,energy:'high energy',mainVoice:'Turkish lead vocals',back:'supporting harmonies',adlib:'tasteful varied ad-libs',adlibPlacement:'section-aware gaps',effects:'natural dry vocals',fusion:'Anatolian texture',regionLabel:'Anatolian',introTitle:'none',exclude:'no traditional instruments unless selected',notes:'keep primary genre authoritative',productionProfile:{preset:{profileId:'melodic-trap',family:'electronic',identityTraits:['warm 808','melodic trap']}},globalProfile:{instrument_guidance:'Warm 808 bass and restrained trap drums.',arrangement_guidance:'Half-time groove with clear verse/chorus contrast.'},emotionProfile:{label:'melancholic'},atmosphereProfile:{label:'intimate nocturnal'},integratedProductionProfile:{dimensions:{groove:85,bass:90,vocal:75}},sectionArrangementProfile:{promptText:'Verse sparse, chorus opens, bridge adds contrast.'},vocalIdentityProfile:{promptText:'Focused intimate lead vocal.'},productionModelPrompt:'User model: restrained low-end saturation.',fusionProfile:{promptText:'Add Anatolian texture only as a secondary layer.'},threeLayerProduction:{layers:[{selected:true,role:'main',name:'Main Trap',family:'electronic',promptText:'Main trap groove.',elements:['808 bass'],musicalTraits:['syncopated pulse']}]},sectionLayerPlacement:{stylesGuidance:'Place secondary pad in chorus only.'}};}

test('Lyrics envelope passes the authoritative brief without a duplicate selection snapshot',()=>{
 const c=lyricContext(),base=global.MelodyDNAStage287.makeLyricsPrompt(c);
 assert.equal(global.MelodyDNAStage287.buildLyricsEnvelope(c,base),base);
 assert.doesNotMatch(base,/SINGLE LYRICS REQUEST|SHARED SELECTION SNAPSHOT/);
});
test('story premise and primary Boom Bap recipe are each included once',()=>{
 const c=lyricContext(),p=global.MelodyDNAStage287.makeLyricsPrompt(c);
 assert.ok(p.includes(c.editorialStory.storyBlueprint.premise));
 assert.equal((p.match(/DOMINANT STORY SEED/g)||[]).length,1);
 assert.equal((p.match(/STAGE274 — BOOM BAP \/ SOUL HIP-HOP:/g)||[]).length,1);
 assert.ok(p.length<5000,'prompt should be below 5,000 characters; got '+p.length);
});
test('editorial concerns have one concise owner and final check does not repeat language rules',()=>{
 const p=global.buildStage288CompletePromptSynthesis(lyricContext(),true);
 for(const marker of ['3. LANGUAGE:','4. PRIMARY MUSIC DNA:','5. FORM AND HOOK:','6. STORY AND DETAIL:','7. ARTISTRY:','8. FINAL CHECK:'])
   assert.equal(p.split(marker).length-1,1,marker);
 assert.match(p,/Meaning and emotional truth outrank rhyme/);
 assert.doesNotMatch(p,/3\. NATURAL LANGUAGE IS NON-NEGOTIABLE|8\. FINAL LINE-BY-LINE EDITORIAL PASS/);
});
test('Styles omits selection fields already stated in the resolved draft',()=>{
 const c=styleContext(),draft='Melodic Trap, warm 808, restrained drums, 105 BPM, Turkish lead vocals, supporting harmonies, natural dry vocals';
 const snap=global.MelodyDNAStage322StylePrompt.snapshot(c,draft,'');
 assert.equal(snap.primaryMusicDNA.name,undefined);assert.equal(snap.primaryMusicDNA.style,undefined);
 for(const key of ['songLanguage','bpm','leadVoice','backingVoice','vocalEffects'])assert.equal(snap.fixedSelections[key],undefined,key);
 assert.ok(snap.fixedSelections.exclusions.includes('no traditional instruments'));
 assert.ok(snap.complementaryGuidance.arrangementRules.includes('Half-time groove'));
});
test('Styles retains complementary production details and selected layers',()=>{
 const p=global.buildGeminiStylePrompt(styleContext(),'Melodic Trap, warm 808','');
 for(const value of ['Main Trap','Add Anatolian texture only as a secondary layer','Verse sparse, chorus opens','Focused intimate lead vocal','Half-time groove'])assert.ok(p.includes(value),value);
});
test('active HTML loads canonical prompt builders after app.js',()=>{
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 assert.ok(html.indexOf('stage287-compact-human-songwriting.js')>html.indexOf('app.js'));
 assert.ok(html.indexOf('stage288-complete-prompt-synthesis.js')>html.indexOf('stage287-compact-human-songwriting.js'));
 assert.ok(html.indexOf('stage322-style-prompt-composer.js')>html.indexOf('stage297-turkish-melody-grammar.js'));
});
test('prompt composers add no Gemini calls or endpoints',()=>{
 for(const file of ['stage287-compact-human-songwriting.js','stage288-complete-prompt-synthesis.js','stage322-style-prompt-composer.js']){
  const s=fs.readFileSync(path.join(root,file),'utf8');assert.doesNotMatch(s,/postGemini\s*\(|fetch\s*\(|\/api\//,file);
 }
});
test('Stage324 release identity and all runtime mirrors are synchronized',()=>{
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const file of ['stage287-compact-human-songwriting.js','stage288-complete-prompt-synthesis.js','stage322-style-prompt-composer.js','index.html','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE324.json']){
  const expected=fs.readFileSync(path.join(root,file));for(const d of dirs)assert.deepEqual(fs.readFileSync(path.join(root,d,file)),expected,d+'/'+file);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(m.stage,324);assert.equal(m.version,'8.5.67');assert.equal(m.android.version_code,167);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 167/);assert.match(g,/versionName = "8\.5\.67"/);
});
