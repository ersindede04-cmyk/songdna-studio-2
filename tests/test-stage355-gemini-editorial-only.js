'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');

test('one explicit Gemini editorial review remains; specialist scoring chain is absent',()=>{
 const app=read('app.js');
 assert.match(app,/\$\('runGeminiEditorialReview'\)\?\.addEventListener\('click',\(\)=>runLyricsCoherenceAudit\(\)\)/);
 assert.match(app,/async function runLyricsCoherenceAudit\(options=\{\}\)/);
 assert.match(app,/postGemini\('\/api\/lyrics-audit',engine\.buildAuditPrompt\(contextSnapshot,lyrics\)\)/);
 for(const token of ['runIndependentEditorialScores','runGeminiIndependentReview','runCulturalDnaFitAudit','runMusicFitAudit','runUnifiedCreativeAudit','buildEditorialGateReport','runStage254StoryQualityAssessment']) assert.doesNotMatch(app,new RegExp(token));
 const block=app.slice(app.indexOf('async function runLyricsCoherenceAudit(options={})'),app.indexOf("$('runGeminiEditorialReview')"));
 assert.equal((block.match(/postGemini\(/g)||[]).length,1);
});

test('visible editorial UI exposes one Gemini button and one result container',()=>{
 const html=read('index.html');
 assert.match(html,/id="runGeminiEditorialReview"/);
 assert.match(html,/MelodiDNA · Gemini Editoryal Değerlendirmesi/);
 for(const id of ['runUnifiedCreativeAudit','geminiIndependentReviewResults','culturalDnaFitResults','musicFitResults','geminiFinalReviewResults','runGeminiIndependentReview','runCulturalDnaFitAudit','runMusicFitAudit']) assert.doesNotMatch(html,new RegExp('id="'+id+'"'));
 for(const file of ['cultural-dna-fit-engine.js','music-fit-engine.js','stage254-story-quality-engine.js']) assert.doesNotMatch(html,new RegExp('src="'+file+'"'));
});

test('lyric generation excludes lexical candidate phrases but retains selected folk-form guidance',()=>{
 const selector=require('../tools/lyric-language-libraries/selector.js');
 const context=vm.createContext({});
 vm.runInContext(read('stage293-lyric-language-libraries.js'),context);
 vm.runInContext(read('stage288-complete-prompt-synthesis.js'),context);
 const prompt=context.buildStage288CompletePromptSynthesis({primaryMusicDna:'Türk Halk Müziği',language:'Turkish',selectedForm:'Bozlak',userStoryRequest:'Bir insanın kendi kararını vermesi'},true);
 assert.match(prompt,/SELECTED TRADITIONAL FORM GUIDANCE/);
 assert.match(prompt,/Bozlak:/);
 assert.doesNotMatch(prompt,/LANGUAGE-SPECIFIC VOCABULARY SUPPORT|Bağlama uygun söz varlığı adayları/);
 const packet=selector.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',tradition:'Bozlak',requestText:'Bir insanın kendi kararını vermesi',limit:15});
 for(const record of packet.records) assert.equal(prompt.includes(record.expression),false,record.expression);
});

test('LYRICMIND does not publish editorial reports to the shared specialist bus',()=>{
 const engine=read('lyrics-coherence-engine.js');
 assert.doesNotMatch(engine,/SongDnaUnifiedCreativeIntelligence\?\.publish\?\.\(result\.domain/);
});

test('all web and Android runtime mirrors are byte-identical and specialist modules do not ship',()=>{
 for(const dir of ['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www']){
  for(const file of ['app.js','index.html','stage288-complete-prompt-synthesis.js','stage293-lyric-language-libraries.js','lyrics-coherence-engine.js']) assert.equal(read(dir+'/'+file),read(file),dir+'/'+file);
  for(const file of ['cultural-dna-fit-engine.js','music-fit-engine.js','stage254-story-quality-engine.js']) assert.equal(fs.existsSync(path.join(root,dir,file)),false,dir+'/'+file+' must not load in runtime');
 }
});

test('release identity is Stage355 8.5.94 / versionCode 194',()=>{
 const html=read('index.html'),gradle=read('android-wrapper/app/build.gradle.kts'),manifest=JSON.parse(read('BUILD_MANIFEST.json'));
 assert.match(html,/8\.5\.94 · Stage355 · Build 194/);
 assert.match(gradle,/versionCode = 194/);assert.match(gradle,/versionName = "8\.5\.94"/);
 assert.equal(manifest.stage,355);assert.equal(manifest.version,'8.5.94');assert.equal(manifest.android.version_code,194);
});
