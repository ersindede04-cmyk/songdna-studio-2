'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const read=p=>fs.readFileSync(path.join(root,p),'utf8');
const memory=new Map();
global.localStorage={getItem:k=>memory.has(k)?memory.get(k):null,setItem:(k,v)=>memory.set(k,String(v)),removeItem:k=>memory.delete(k)};
require('../stage315-editorial-story-engine.js');
require('../stage287-compact-human-songwriting.js');
require('../stage288-complete-prompt-synthesis.js');

test('Stage348 preserves story causality for narrative-led songs',()=>{
 const selection=global.MelodyDnaEditorialStoryEngine.prepare({explicitCategory:'nonLove'});
 const prompt=global.buildStage307OrderedPrompt({language:'Turkish',dna:'Melodic Trap',primaryMusicDna:'Melodic Trap',editorialStory:selection},true);
 assert.ok(prompt.includes(selection.storyBlueprint.premise));
 assert.match(prompt,/DOMINANT STORY SEED/);
 assert.match(prompt,/event → goal vs obstacle → development changing the options → motivated decision → consequence/);
 assert.match(prompt,/motivated decision/);
});

test('Stage348 allows groove-led, refrain-led and non-narrative forms without forcing pop story structure',()=>{
 const prompt=global.buildStage307OrderedPrompt({language:'Turkish',dna:'Organic Afro House',primaryMusicDna:'Organic Afro House',style:'Organic Afro House, 105 BPM',bpm:105},true);
 assert.match(prompt,/GENRE-AWARE FORM GOVERNANCE/);
 assert.equal((prompt.match(/GENRE-AWARE FORM GOVERNANCE/g)||[]).length,1);
 assert.match(prompt,/Afro House, Organic\/Deep House/);
 assert.match(prompt,/do not force a pop plot/);
 assert.match(prompt,/purposeful musical repetition/);
 assert.match(prompt,/Non-narrative emotional portraits are valid/);
 assert.match(prompt,/selected primary Music DNA/);
});

test('Stage348 universal lyric standard no longer forces every section into a new plot event',()=>{
 const app=read('app.js');
 assert.match(app,/when the brief or selected form is story-led/);
 assert.match(app,/groove-led, refrain-led, dance, chant or non-narrative forms/);
 assert.match(app,/without inventing a plot/);
 assert.match(app,/rhythmic\/vocal variation, call-and-response/);
});

test('Stage348 does not add Gemini requests or replace existing audit engines',()=>{
 const app=read('app.js');
 const prompt=read('stage288-complete-prompt-synthesis.js');
 assert.match(app,/postGemini\('\/api\/lyrics',prompt\)/);
 assert.match(app,/SongDnaRunLyricsCoherenceAudit/);
 assert.match(app,/SongDnaDynamicProductionIntelligence/);
 assert.match(app,/adlibEnabled/);
 assert.match(prompt,/No automatic seed/);
 assert.match(prompt,/The selected primary Music DNA/);
});

test('Stage348 songwriting runtime copies remain byte-identical',()=>{
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const file of ['app.js','stage288-complete-prompt-synthesis.js']){
  const base=read(file);
  for(const dir of dirs)assert.equal(read(path.join(dir,file)),base,`${dir}/${file}`);
 }
});
