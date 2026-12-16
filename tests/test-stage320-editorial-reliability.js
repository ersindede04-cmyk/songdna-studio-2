'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const store=new Map();
global.localStorage={getItem:k=>store.has(k)?store.get(k):null,setItem:(k,v)=>store.set(k,String(v)),removeItem:k=>store.delete(k)};
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const story=global.MelodyDnaEditorialStoryEngine;

test('automatic story brief uses one dominant causal premise, not unrelated cue stacking',()=>{
  const selection=story.prepare({explicitCategory:'nonLove'});
  assert.ok(selection.storyBlueprint?.premise);
  assert.match(selection.writerBrief,/DOMINANT COHERENT STORY PREMISE/);
  assert.match(selection.writerBrief,/one connected human situation/i);
  assert.match(selection.writerBrief,/what specific event changes the situation/i);
  assert.match(selection.writerBrief,/consequence makes the ending earned/i);
  assert.match(selection.writerBrief,/Ignore any other random cue that conflicts with it/i);
});

test('user-provided premise remains authoritative',()=>{
  const selection=story.prepare({userRequest:'İki kardeş yıllar sonra annelerinin bakımını paylaşmak için anlaşır.'});
  assert.equal(selection.custom,true);
  assert.match(selection.writerBrief,/USER STORY OVERRIDE/);
  assert.match(selection.writerBrief,/Kullanıcının verdiği hikâye/);
  assert.doesNotMatch(selection.writerBrief,/DOMINANT COHERENT STORY PREMISE/);
});

test('story memory stores an excerpt from delivered lyrics as well as the selected premise',()=>{
  const selection=story.prepare({explicitCategory:'love'});
  assert.equal(story.commit({selection,title:'Alan Açmak',lyrics:'[Verse 1]\nEşyaların yerini değiştirdim yine bu sabah\nSenin masan biraz daha gün ışığına baksın diye\n[Chorus]\nBirbirimizin hayallerine alan açıyoruz artık'}),true);
  const saved=story.read().items.at(-1);
  assert.equal(saved.title,'Alan Açmak');
  assert.match(saved.lyricOpening,/Eşyaların yerini değiştirdim/);
  assert.match(story.guidance(selection),/actual lyric openings/i);
  assert.match(story.guidance(selection),/changing only names, objects or setting is not a new story/i);
});

test('the active Stage287-to-Stage288 prompt orders story, natural language, genre and hook',()=>{
  const context={dna:'Melodic Trap',primaryMusicDna:'Melodic Trap',language:'Turkish',
    editorialStory:story.prepare({explicitCategory:'love'}),
    storyDiversityGuidance:'Recent planned premises and actual lyric openings: none'};
  const prompt=global.MelodyDNAStage287.makeLyricsPrompt(context);
  const storyAt=prompt.indexOf('2. COHERENT STORY BEFORE LYRICS');
  const naturalAt=prompt.indexOf('3. NATURAL LANGUAGE IS NON-NEGOTIABLE');
  const genreAt=prompt.indexOf('4. PRIMARY MUSIC DNA AND VERIFIED GENRE RECIPE');
  const hookAt=prompt.indexOf('5. SONG FORM AND HOOK');
  const finalAt=prompt.indexOf('8. FINAL LINE-BY-LINE EDITORIAL PASS');
  assert.ok(storyAt>0&&naturalAt>storyAt&&genreAt>naturalAt&&hookAt>genreAt&&finalAt>hookAt);
  assert.match(prompt,/Meaning, grammar, idiom and emotional truth outrank rhyme/);
  assert.match(prompt,/Never use inverted syntax, artificial suffixes/);
  assert.match(prompt,/one specific, memorable central thought/);
  assert.match(prompt,/different nouns do not make a different story/);
  assert.match(prompt,/Silently read every line as both ordinary language and a sung line/);
  assert.equal((prompt.match(/LANGUAGE-SPECIFIC PROSODY/g)||[]).length,1);
  assert.ok(prompt.includes(context.editorialStory.storyBlueprint.premise));
  assert.equal((prompt.match(/DOMINANT STORY SEED/g)||[]).length,1);
  const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
  assert.match(app,/postGemini\(['"]\/api\/lyrics['"],prompt\)/);
  assert.doesNotMatch(app,/postGemini\(\s*['"]\/api\/story-plan['"]/);
});

test('verified genre recipes remain active for different primary Music DNA selections',()=>{
  for(const [dna,needle] of [
    ['Organic Afro House','concise, rhythmic and breathable'],
    ['Melodic Trap','clear melodic opening in the refrain'],
    ['Modern Trap / Drill','believable spoken thought'],
    ['Turkish Pop','clear, accessible melodic topline']
  ]){
    const prompt=global.buildStage288CompletePromptSynthesis({dna,primaryMusicDna:dna,language:'Turkish'},true);
    assert.ok(prompt.includes(needle),dna);
  }
});

test('Stage322 release identity and five active runtime mirrors are synchronized',()=>{
  const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
  for(const file of ['app.js','stage287-compact-human-songwriting.js','stage315-editorial-story-engine.js','stage288-complete-prompt-synthesis.js','stage322-style-prompt-composer.js','index.html','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE322.json']){
    const first=fs.readFileSync(path.join(root,dirs[0],file));
    for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,file)),first,d+'/'+file);
  }
  const manifest=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
  const pkg=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE321.json'),'utf8'));
  const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
  assert.equal(manifest.stage,322);assert.equal(manifest.version,'8.5.65');assert.equal(manifest.android.version_code,165);
  assert.equal(pkg.package_stage,322);assert.equal(pkg.android_version_code,165);
  assert.match(gradle,/versionCode = 165/);assert.match(gradle,/versionName = "8\.5\.65"/);
  for(const d of dirs){const html=fs.readFileSync(path.join(root,d,'index.html'),'utf8');assert.match(html,/8\.5\.65 · Stage322 · Build 165/);}
});
