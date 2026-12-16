'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');

const store=new Map();
global.localStorage={
 getItem:key=>store.has(key)?store.get(key):null,
 setItem:(key,value)=>store.set(key,String(value)),
 removeItem:key=>store.delete(key)
};
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage302-human-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
require(path.join(root,'stage288-complete-prompt-synthesis.js'));

function context(extra={}) {
 return {
  dna:'Emotional Trap, Melodic Rap, Cloud Rap',
  primaryMusicDna:'Emotional Trap, Melodic Rap, Cloud Rap',
  style:'Emotional Trap, Melodic Rap, Cloud Rap',
  language:'Turkish',bpm:105,
  energy:'Melancholic, intimate, high energy',
  mainVoice:'Turkish lead vocals',back:'genre-appropriate support',
  adlib:'tasteful varied ad-libs',vocalDelivery:'natural dry vocals',
  fusion:'none',theme:'Gemini-originated original human experience',
  songTheme:'MelodiDNA non-love story',userStoryRequest:'',
  editorialStory:{
   custom:false,area:'Vicdan ve zor seçim',
   storyBlueprint:{
    premise:'Yıllar önce başkasının hatasını üstlenen biri, benzer bir olay tekrarlandığında gerçeği söylemeyi seçer.',
    narrativeMode:'Ahlaki ikilem ve zor seçim',
    emotionalRegister:'İçten ve ölçülü'
   }
  },
  storyDiversityGuidance:'RECENT ACTUAL LYRIC EVIDENCE: Önceki şarkıda kardeşiyle yüzleşen bir anlatıcı vardı.',
  ...extra
 };
}

test('the packaged HTML loads story memory before app and canonical prompt owners after app',()=>{
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 const memory=html.indexOf('src="stage302-human-story-engine.js"');
 const app=html.indexOf('src="app.js"');
 const stage287=html.indexOf('src="stage287-compact-human-songwriting.js"');
 const stage288=html.indexOf('src="stage288-complete-prompt-synthesis.js"');
 assert.ok(memory>=0&&app>memory&&stage287>app&&stage288>stage287);
});

test('the actual Stage287 prompt entry point delegates editorial writing to Stage288',()=>{
 const c=context();
 const prompt=global.makeLyricsPrompt(c);
 assert.match(global.makeLyricsPrompt.toString(),/buildStage288CompletePromptSynthesis/);
 assert.ok(prompt.includes(c.editorialStory.storyBlueprint.premise));
 assert.equal(global.buildGeminiInstructionEnvelope('lyrics',c,prompt),prompt);
});

test('the actual assembled Turkish prompt has one owner for naturalness, causality, hook and final edit',()=>{
 const prompt=global.makeLyricsPrompt(context());
 for(const marker of ['3. LANGUAGE:','2. STORY CAUSE:','5. FORM AND HOOK:','6. STORY PROGRESSION:','8. FINAL CHECK:'])
  assert.equal(prompt.split(marker).length-1,1,marker);
 assert.match(prompt,/TURKISH PHRASE CHECK/);
 assert.match(prompt,/judge the complete phrase and sentence, not isolated words/);
 assert.match(prompt,/Show the chain—situation, pressure, action, result/);
 assert.match(prompt,/one specific, memorable thought that is singable/);
 assert.match(prompt,/Verse 2 must change the situation, not paraphrase/);
 assert.ok(prompt.length<7000,'unexpected prompt growth: '+prompt.length);
});

test('the selected primary genre writing lens reaches the same active prompt',()=>{
 const prompt=global.makeLyricsPrompt(context({
  dna:'Modern Trap, Drill',primaryMusicDna:'Modern Trap, Drill',style:'Modern Trap, Drill'
 }));
 assert.match(prompt,/STAGE284 — MODERN TRAP/);
 assert.match(prompt,/PRIMARY MUSIC DNA/);
});

test('user-provided story remains authoritative and suppresses automatic seed replacement',()=>{
 const brief='İki kardeş annelerinin bakımını paylaşmakta anlaşmazlık yaşıyor.';
 const prompt=global.makeLyricsPrompt(context({
  userStoryRequest:brief,theme:brief,
  editorialStory:{custom:true,area:'Kullanıcının hikâyesi',storyBlueprint:{premise:''}}
 }));
 assert.ok(prompt.includes(brief));
 assert.doesNotMatch(prompt,/DOMINANT STORY SEED/);
});

test('real successful lyric evidence from Stage327 memory reaches the next automatic prompt',()=>{
 global.MelodyDnaStage302StoryEngine.clear();
 const concept={signature:'stage330-memory-case',cardId:'family',eventId:'disclosure',
  relationship:'iki kardeş',conflict:'saklanan bir gerçeğin aileyi etkilemesi',
  choice:'gerçeği açıkça söylemek',outcome:'güvenin değişmesi',
  themeType:'non-love',theme:'Aile'};
 const lyrics='(Verse 1)\nO gün kardeşim benden gerçeği sakladı.\nHerkes başka bir şey biliyordu.\n(Chorus)\nBu kez susmayacağım.\n(Verse 2)\nAynı masada ilk kez açıkça konuştum.';
 assert.equal(global.MelodyDnaStage302StoryEngine.remember({concept,lyrics,title:'Stage330 Hafıza Testi'}),true);
 const guidance=global.MelodyDnaStage302StoryEngine.guidance();
 assert.match(guidance,/RECENT ACTUAL LYRIC EVIDENCE/);
 assert.match(guidance,/O gün kardeşim benden gerçeği sakladı/);
 const prompt=global.makeLyricsPrompt(context({storyDiversityGuidance:guidance}));
 assert.match(prompt,/Stage330 Hafıza Testi/);
 assert.match(prompt,/O gün kardeşim benden gerçeği sakladı/);
});

test('app wiring stores only successful automatic lyrics and passes semantic memory into the existing prompt',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/const stage327SemanticGuidance=automaticStoryMode\?/);
 assert.match(app,/currentContext\.storyDiversityGuidance=\[/);
 assert.match(app,/automaticStoryMode&&normalizedOutput\.text&&currentContext\.stage327StoryMemoryConcept/);
 assert.match(app,/MelodyDnaStage302StoryEngine\?\.remember\(/);
 assert.match(app,/buildGeminiInstructionEnvelope\('lyrics',currentContext,makeLyricsPrompt\(currentContext\)\)/);
});

test('quality stability guidance adds no second Gemini request, score gate or full-song rewrite',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 const engine=fs.readFileSync(path.join(root,'stage302-human-story-engine.js'),'utf8');
 assert.doesNotMatch(engine,/\bfetch\s*\(|XMLHttpRequest|generateContent|\/api\//);
 assert.match(app,/puan üretimi ve hikâye sırasını engellemez/i);
 assert.doesNotMatch(app,/qualityScore\s*<\s*|qualityTargetMet\s*&&\s*throw|automaticFullSongRewrite/i);
});
