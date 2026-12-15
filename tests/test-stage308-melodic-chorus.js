'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const build=global.buildStage288CompletePromptSynthesis;
const guidance=global.buildStage308MelodicChorusGuidance;

test('melodic chorus editorial applies to melodic and pop primary DNA profiles',()=>{
 for(const dna of ['Melodic Trap','Emotional Trap','Cloud Rap','Melodic Rap / Hip-Hop / R&B','Turkish Pop','Arabesk','Turkish Arabesk Rap']){
  const p=build({primaryMusicDna:dna,language:'Turkish'},false);
  assert.match(p,/6A\. MELODIC CHORUS EDITORIAL/,dna);
  assert.match(p,/song-specific, memorable and singable hook/i,dna);
  assert.match(p,/When a title exists and naturally carries the central thought/);
 }
});

test('forced rhyme is explicitly subordinate to meaning and natural language',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},false);
 assert.match(p,/Rhyme is optional craft, never a requirement/);
 assert.match(p,/do not force end-rhyme pairs, a fixed rhyme scheme or a rhyme quota/i);
 assert.match(p,/Meaning, natural grammar, idiom, emotional truth and natural word stress outrank rhyme/);
 assert.match(p,/discard the rhyme and write the honest line/);
});

test('artistic language is encouraged selectively without forced metaphors',()=>{
 const p=build({primaryMusicDna:'Emotional Trap',language:'Turkish'},false);
 assert.match(p,/selective image or metaphor/);
 assert.match(p,/Do not decorate every line/);
 assert.match(p,/do not.*sound poetic/i);
});

test('chorus repetition must deepen or turn meaning rather than paraphrase',()=>{
 const p=build({primaryMusicDna:'Melodic Rap / Hip-Hop / R&B',language:'English'},false);
 assert.match(p,/recognisable lyrical anchor/);
 assert.match(p,/deepen, turn or sharpen the central thought/);
});

test('melodic chorus layer is inserted after form and before prosody',()=>{
 const p=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},false);
 assert.ok(p.indexOf('6. SONG FORM AND HOOK:')<p.indexOf('6A. MELODIC CHORUS EDITORIAL'));
 assert.ok(p.indexOf('6A. MELODIC CHORUS EDITORIAL')<p.indexOf('7. PROSODY AND DELIVERY:'));
});

test('non-melodic profiles retain Stage307 genre guidance without melodic chorus template',()=>{
 for(const dna of ['Modern Trap / Drill','Boom Bap / Soul Hip-Hop','Organic Afro House','Zeybek / Turkish Folk']){
  const p=build({primaryMusicDna:dna,language:'Turkish'},false);
  assert.doesNotMatch(p,/6A\. MELODIC CHORUS EDITORIAL/,dna);
 }
 assert.match(build({primaryMusicDna:'Organic Afro House'},false),/short, breathable, groove-led phrases/);
});

test('primary DNA selection determines routing; secondary tags do not activate a different template',()=>{
 const p=build({primaryMusicDna:'Modern Trap / Drill',secondaryMusicDna:'Turkish Pop',language:'Turkish'},false);
 assert.doesNotMatch(p,/6A\. MELODIC CHORUS EDITORIAL/);
});

test('Stage307 story modes and prompt contract remain intact',()=>{
 const auto=build({primaryMusicDna:'Emotional Trap',language:'Turkish'},true);
 const custom=build({primaryMusicDna:'Melodic Rap',language:'Turkish',userStoryRequest:'A personal turning point'},false);
 assert.match(auto,/AUTOMATIC STORY MODE/);
 assert.match(custom,/USER STORY MODE/);
 assert.match(custom,/Do not override the user’s request with an automatic theme/);
});

test('five runtime mirrors are byte-identical and Stage308 package identity is correct',()=>{
 const files=[
 'stage288-complete-prompt-synthesis.js',
 'www/stage288-complete-prompt-synthesis.js',
 'android-wrapper/app/src/main/assets/stage288-complete-prompt-synthesis.js',
 'android-wrapper/app/src/main/assets/www/stage288-complete-prompt-synthesis.js',
 'android-wrapper/app/src/main/assets-runtime/www/stage288-complete-prompt-synthesis.js'
 ];
 const contents=files.map(f=>fs.readFileSync(path.join(root,f)));
 for(const c of contents.slice(1))assert.deepEqual(c,contents[0]);
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE308.json'),'utf8'));
 assert.equal(m.package_stage,308);
 assert.equal(m.application_version,'8.5.51');
 assert.equal(m.android_version_code,151);
 assert.equal(m.application_id,'com.songdna.studio');
 assert.equal(m.preserved.additional_generation_api_calls,0);
 assert.equal(m.preserved.generationOrDeliveryGate,false);
 assert.equal(m.preserved.low_score_delivery_gate,false);
 assert.equal(m.preserved.render_deployed,false);
});
