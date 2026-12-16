'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
global.localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
function context(){return {dna:'Turkish Pop',primaryMusicDna:'Turkish Pop',style:'Turkish Pop',language:'Turkish',bpm:105,energy:'emotional and accessible',mainVoice:'Turkish lead vocals',back:'male-female call-and-response backing vocals',adlib:'tasteful varied ad-libs',adlibPlacement:'section-aware',vocalDelivery:'natural dry vocals',fusion:'none',theme:'',userStoryRequest:'',notes:'',exclude:'',editorialStory:global.MelodyDnaEditorialStoryEngine.prepare({explicitCategory:'nonLove'}),storyDiversityGuidance:JSON.stringify({recentOriginalStories:[],recentPlannedPremises:[],repeatedMotifFamilies:[]})};}
test('Stage325 strengthens the existing language owner with phrase-level naturalness',()=>{
 const p=global.MelodyDNAStage287.makeLyricsPrompt(context());
 assert.equal((p.match(/3\\. LANGUAGE:/g)||[]).length,1);
 assert.match(p,/grammatically possible line can still be unnatural/);
 assert.match(p,/judge the complete phrase and sentence, not isolated words/);
 assert.match(p,/rewrite the whole phrase or sentence rather than patching one word/);
 assert.match(p,/Keep poetic imagery when its meaning is clear and earned/);
});
test('naturalness guidance preserves poetic freedom and does not force plain speech',()=>{
 const p=global.MelodyDNAStage287.makeLyricsPrompt(context());
 assert.match(p,/vivid and adult, not flat or simplistic/);
 assert.doesNotMatch(p,/ban metaphor|ban poetic language|plain conversational language only/i);
});
test('selected language, primary Music DNA and story seed remain in the same prompt',()=>{
 const c=context(),p=global.MelodyDNAStage287.makeLyricsPrompt(c);
 assert.match(p,/Turkish Pop/);assert.match(p,/Turkish/);
 assert.ok(p.includes(c.editorialStory.storyBlueprint.premise));
 assert.equal((p.match(/DOMINANT STORY SEED/g)||[]).length,1);
});
test('Stage325 adds no Gemini call, endpoint or separate delivery gate',()=>{
 const s=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
 assert.doesNotMatch(s,/postGemini\\s*\\(|fetch\\s*\\(|\\/api\\//);
 assert.doesNotMatch(s,/new Gemini call|additional Gemini call|delivery gate/i);
});
test('Stage325 release identity and all runtime mirrors are synchronized',()=>{
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const file of ['stage288-complete-prompt-synthesis.js','index.html','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE325.json']){
  const expected=fs.readFileSync(path.join(root,file));for(const d of dirs)assert.deepEqual(fs.readFileSync(path.join(root,d,file)),expected,d+'/'+file);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
 assert.equal(m.stage,325);assert.equal(m.version,'8.5.68');assert.equal(m.android.version_code,168);
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
 assert.match(g,/versionCode = 168/);assert.match(g,/versionName = "8\\.5\\.68"/);
});
