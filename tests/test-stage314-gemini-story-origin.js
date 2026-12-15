"use strict";
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
global.localStorage={getItem:()=>null,setItem:()=>{},removeItem:()=>{}};
require('../stage288-complete-prompt-synthesis.js');
require('../stage293-lyric-language-libraries.js');
require('../stage297-turkish-melody-grammar.js');
require('../stage287-compact-human-songwriting.js');

test('Gemini originates an unprompted story inside the existing lyrics response',()=>{
 const p=global.MelodyDNAStage287.makeLyricsPrompt({dna:'Turkish Pop',language:'Turkish',userStoryRequest:''});
 assert.match(p,/AUTOMATIC STORY ORIGIN/);
 assert.match(p,/Gemini must originate the story itself inside this same response/);
 assert.match(p,/Do not rely on a supplied story seed, local story engine, separate planner, extra API call or second Gemini request/i);
 assert.doesNotMatch(p,/Stage302\/311|automaticStorySeed|storyEditorialDirective/);
});

test('a user-provided story remains authoritative and does not trigger automatic story origin',()=>{
 const brief='İki kardeş yıllar sonra barışıyor';
 const p=global.MelodyDNAStage287.makeLyricsPrompt({dna:'Melodic Rap / Hip-Hop / R&B',language:'Turkish',userStoryRequest:brief,theme:brief});
 assert.ok(p.includes(brief));
 assert.match(p,/USER STORY MODE/);
 assert.doesNotMatch(p,/AUTOMATIC STORY ORIGIN/);
});

test('the seven Stage285 primary-genre recipes remain active',()=>{
 const cases=[
  ['Organic Afro House','STAGE279 — ORGANIC AFRO HOUSE'],['Turkish Pop','STAGE274 — TURKISH POP'],
  ['Emotional Trap / Cloud Rap','STAGE274 — EMOTIONAL TRAP / CLOUD RAP'],['Modern Trap / Drill','STAGE284 — MODERN TRAP / DRILL'],
  ['Boom Bap / Soul Hip-Hop','STAGE274 — BOOM BAP / SOUL HIP-HOP'],['Melodic Rap / Hip-Hop / R&B','STAGE272 — MELODIC RAP / HIP-HOP / R&B'],
  ['Melodic Trap','STAGE284 — MELODIC TRAP']
 ];
 for(const [dna,recipe] of cases) assert.ok(global.buildStage288CompletePromptSynthesis({dna,language:'Turkish'},true).includes(recipe),dna);
});

test('the app no longer invokes a local story generator or separate story planner',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 assert.doesNotMatch(app,/MelodyDnaStage302StoryEngine|stage302StoryConcept|writerDirective:stage302Concept|activeAutoStorySeed|chooseFreshTopic/);
 assert.doesNotMatch(app,/postGemini\(['"]\/api\/story-plan/);
 assert.match(app,/postGemini\(['"]\/api\/lyrics['"],prompt\)/);
 assert.doesNotMatch(html,/stage302-human-story-engine\.js/);
 assert.equal(fs.existsSync(path.join(root,'stage302-human-story-engine.js')),false);
});

test('web and Android runtime copies stay synchronized',()=>{
 const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const file of ['app.js','index.html','stage287-compact-human-songwriting.js','stage288-complete-prompt-synthesis.js','BUILD_MANIFEST.json']){
  const base=fs.readFileSync(path.join(root,dirs[0],file));
  for(const dir of dirs.slice(1)) assert.deepEqual(fs.readFileSync(path.join(root,dir,file)),base,dir+'/'+file);
 }
});
