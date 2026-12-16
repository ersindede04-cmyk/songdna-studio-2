'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const build=global.buildStage288CompletePromptSynthesis;
const languageGuidance=global.buildStage319LanguageGenreGuidance;

test('Stage319 exposes compact language × primary-genre guidance',()=>{
  assert.equal(typeof languageGuidance,'function');
  for(const [language,dna,expected] of [
    ['Turkish','Organic Afro House','For Turkish, keep suffixes'],
    ['English','Organic Afro House','For English, let lexical stress'],
    ['Spanish','Organic Afro House','For Spanish, preserve natural lexical stress']
  ]){
    const p=languageGuidance({language,primaryMusicDna:dna});
    assert.match(p,/LANGUAGE × PRIMARY-GENRE WRITING FIT/);
    assert.ok(p.includes(expected));
    assert.match(p,/Organic Afro House, favour compact, breathable/);
  }
});

test('genre-specific phrasing changes with primary DNA, not secondary tags',()=>{
  const afro=languageGuidance({language:'Turkish',primaryMusicDna:'Organic Afro House',secondaryMusicDna:'Turkish Pop'});
  const drill=languageGuidance({language:'Turkish',primaryMusicDna:'Modern Trap / Drill',secondaryMusicDna:'Organic Afro House'});
  assert.match(afro,/compact, breathable, rhythm-ready phrases/);
  assert.match(drill,/concise contemporary speech/);
  assert.doesNotMatch(drill,/call-and-response only when natural/);
});

test('language guidance never orders literal translation, broken Turkish or fixed syllable quotas',()=>{
  const p=languageGuidance({language:'Turkish',primaryMusicDna:'Organic Afro House'});
  assert.match(p,/Never translate English line lengths or syntax literally/);
  assert.match(p,/Do not distort grammar, word order or meaning/);
  assert.match(p,/keep suffixes, case endings and natural spoken word order intact/);
  assert.match(p,/do not impose one syllable count across languages/);
});

test('all active primary DNA families retain distinct writing identities',()=>{
  const cases=[
    ['Turkish Pop','memorable'],
    ['Arabesk','emotional intensity'],
    ['Turkish Classical Music','makam'],
    ['Turkish Folk','natural oral phrasing'],
    ['Boom Bap','grounded observations'],
    ['Modern Trap / Drill','concise contemporary speech']
  ];
  for(const [dna,needle] of cases) assert.ok(languageGuidance({language:'Turkish',primaryMusicDna:dna}).toLowerCase().includes(needle.toLowerCase()),dna);
});

test('the active complete prompt includes the language and genre guidance in one request',()=>{
  const p=build({primaryMusicDna:'Organic Afro House',dna:'Organic Afro House',language:'Turkish'},true);
  assert.match(p,/LANGUAGE × PRIMARY-GENRE WRITING FIT/);
  assert.match(p,/keep suffixes, case endings/);
  assert.match(p,/compact, breathable, rhythm-ready phrases/);
  assert.equal((p.match(/LANGUAGE × PRIMARY-GENRE WRITING FIT/g)||[]).length,1);
});

test('runtime mirrors, release identity and Stage318 story engine remain synchronized',()=>{
  const dirs=['.','www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
  for(const file of ['stage288-complete-prompt-synthesis.js','stage315-editorial-story-engine.js','index.html']){
    const first=fs.readFileSync(path.join(root,dirs[0],file));
    for(const d of dirs.slice(1))assert.deepEqual(fs.readFileSync(path.join(root,d,file)),first,d+'/'+file);
  }
  const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));
  assert.equal(m.stage,319);assert.equal(m.version,'8.5.62');
  assert.equal(m.android.version_code,162);
  const gradle=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');
  assert.match(gradle,/versionCode = 162/);assert.match(gradle,/versionName = "8\.5\.62"/);
  const story=fs.readFileSync(path.join(root,'stage315-editorial-story-engine.js'),'utf8');
  assert.match(story,/melodydna_stage315_editorial_story_v1/);
  assert.match(story,/narrativeMode/);
});
