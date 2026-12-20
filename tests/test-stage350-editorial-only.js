'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');

test('lyrics generation does not start LYRICMIND automatically',()=>{
 const app=read('app.js');
 const start=app.indexOf("$('aiGenerate').onclick=async(event)=>");
 const end=app.indexOf("$('styleGenerate').onclick=async()=>",start);
 assert.ok(start>=0&&end>start,'generation handler must be present');
 const generation=app.slice(start,end);
 assert.doesNotMatch(generation,/SongDnaRunLyricsCoherenceAudit|runLyricsCoherenceAudit|runUnifiedCreativeAudit/);
 assert.match(generation,/activateScreen\('resultsPanel'\)/);
});

test('the explicit LYRICMIND button remains the user-triggered entry point',()=>{
 const app=read('app.js');
 assert.match(app,/\$\('runUnifiedCreativeAudit'\)\?\.addEventListener\('click',runUnifiedCreativeAudit\)/);
 assert.match(app,/window\.SongDnaRunUnifiedCreativeAudit=runUnifiedCreativeAudit/);
 const html=read('index.html');
 assert.match(html,/id="runUnifiedCreativeAudit"[^>]*>[\s\S]*?LYRICMIND · Tüm Motorlarla Denetimi Başlat/);
 for(const id of ['runLyricsCoherenceAudit','runGeminiIndependentReview','runCulturalDnaFitAudit','runMusicFitAudit']) assert.doesNotMatch(html,new RegExp('id="'+id+'"'));
});

test('one master button runs four specialists sequentially, then invokes Gemini final editor',()=>{
 const app=read('app.js');
 const start=app.indexOf('async function runUnifiedCreativeAudit()');
 const end=app.indexOf("window.SongDnaLastUnifiedAudit=summary",start);
 assert.ok(start>=0&&end>start,'unified audit implementation must remain present');
 const audit=app.slice(start,end);
 for(const domain of ['lyricMind','independentReview','culturalFit','musicFit','finalGemini']) assert.ok(audit.includes(domain),domain+' stage missing');
 const ordered=[
  "else await stage('lyricMind'",
  "await stage('independentReview'",
  "await stage('culturalFit'",
  "await stage('musicFit'",
  "const prompt=L.buildFinalEditorialReviewPrompt",
  "const response=await postGemini('/api/lyrics-audit',prompt)",
  "renderFinalGeminiEditorialReport(finalReport,lyrics)"
 ];
 let cursor=-1;
 for(const marker of ordered){const next=audit.indexOf(marker);assert.ok(next>cursor,'expected ordered editorial stage: '+marker);cursor=next;}
 assert.match(audit,/renderFinalGeminiEditorialReport\(finalReport,lyrics\)/);
 assert.match(audit,/lyricsUnchanged:true/);
 assert.match(audit,/autoCorrection:false/);
});

test('existing one-tap acceptance and second-tap manual phrase editing remain intact',()=>{
 const app=read('app.js');
 assert.match(app,/function applyLyricMindReplacement\(issue,replacement,sourceText\)/);
 assert.match(app,/function attachTwoStepPhraseCorrection\(button,issue,sourceText\)/);
 assert.match(app,/applyLyricMindReplacement\(activeIssue,activeIssue\.suggested_replacement,activeSource\)/);
 assert.match(app,/Uygulandı · kendi kelimeni düzenle/);
 assert.match(app,/Kendi kelimeni yaz/);
 assert.match(app,/save\.addEventListener\('click'/);
 assert.match(app,/attachTwoStepPhraseCorrection\(apply,safeIssue/);
});

test('the patch does not modify lyric generation prompts or backend endpoints',()=>{
 const app=read('app.js'),backend=read('backend/server.js');
 assert.match(app,/postGemini\('\/api\/lyrics',prompt\)/);
 assert.match(app,/buildGeminiInstructionEnvelope\('lyrics'/);
 assert.match(backend,/\/api\/lyrics-audit/);
 assert.match(backend,/\/api\/lyrics/);
});

test('web and Android app.js runtime mirrors remain synchronized',()=>{
 for(const dir of ['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www']){
  assert.equal(read(dir+'/app.js'),read('app.js'),dir+'/app.js differs');
 }
});
