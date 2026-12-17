'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const W=globalThis;
const L=require(path.join(root,'lyrics-coherence-engine.js'));
const M=require(path.join(root,'music-fit-engine.js'));
const C=require(path.join(root,'cultural-dna-fit-engine.js'));
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
test('active writer prompt contains natural spoken-language and song-specific hook gates',()=>{
 const p=W.buildStage307OrderedPrompt({language:'Turkish',primaryMusicDna:'Emotional Trap, Melodic Rap, Cloud Rap',bpm:105});
 assert.match(p,/STAGE341 — read aloud naturally/);assert.match(p,/identify one repeatable hook/);assert.match(p,/stress, density and breath against BPM/);
 assert.match(p,/one song-specific, memorable, singable anchor/);assert.match(p,/avoid generic slogans/);
});
test('LYRICMIND checks read-aloud naturalness and exact chorus anchor',()=>{
 const p=L.buildAuditPrompt({language:'Turkish',dna:'Emotional Trap',bpm:105},'[Verse 1]\nBir şey değişti içimde\n[Chorus]\nBeni benden alan ne?');
 assert.match(p,/read-aloud test/);assert.match(p,/HOOK AND CHORUS EDITORIAL TEST/);assert.match(p,/exact line or short phrase/);assert.match(p,/SPOKEN NATURALNESS/);
});
test('Music Fit owns groove, BPM, breath and musical hook function',()=>{
 const p=M.buildAuditPrompt({dna:'Organic Afro House',style:'Organic Afro House',bpm:105,mainVoice:'Turkish lead vocals'},'[Verse 1]\nBir akşam daha\n[Chorus]\nDön bana, dön bana');
 assert.match(p,/GENRE-AWARE CADENCE/);assert.match(p,/motif return/);assert.match(p,/natural lexical stress/);assert.match(p,/exact musical anchor phrase/);assert.match(p,/fixed syllable count/);
});
test('Stage340 story and four-engine score ownership remain intact',()=>{
 const lyric=fs.readFileSync(path.join(root,'lyrics-coherence-engine.js'),'utf8');
 const music=fs.readFileSync(path.join(root,'music-fit-engine.js'),'utf8');
 assert.match(lyric,/STORY CAUSALITY — FIVE-POINT REVIEW/);assert.match(lyric,/OUTCOME EVIDENCE/);
 assert.match(music,/This is NOT a language-quality score/);assert.match(music,/do not see or infer LYRICMIND or Cultural DNA Fit scores/);
 assert.match(lyric,/DO NOT SCORE/);
});
test('all runtime mirrors, manifests and Android identity match Stage341',()=>{
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const f of ['stage288-complete-prompt-synthesis.js','lyrics-coherence-engine.js','music-fit-engine.js','index.html','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE341.json']){
  const b=fs.readFileSync(path.join(root,f));for(const d of dirs)assert.deepEqual(fs.readFileSync(path.join(root,d,f)),b,d+'/'+f);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));assert.equal(m.version,'8.5.82');assert.equal(m.stage,341);assert.equal(m.android.version_code,182);
 const p=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE341.json'),'utf8'));assert.equal(p.package_stage,341);assert.equal(p.application_version,'8.5.82');
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');assert.match(g,/versionCode = 182/);assert.match(g,/versionName = "8\.5\.82"/);
});

test('LYRICMIND suggestions stay inside the song topic, scene and semantic role',()=>{
 const c={language:'Turkish',languageLabel:'Turkish',interfaceLanguage:'Turkish',dna:'Emotional Trap',bpm:105,theme:'Karar Masası',songTheme:'Sorumluluğun tek kişiye bırakıldığı ekipte yükü paylaşma kararı',creativeTopic:'yetki ve sorumluluk dengesizliği',creativeStory:'toplantı sonrası anlatıcı sorumluluğu ekibe devreder',creativeMood:'melancholic, intimate',creativeAtmosphere:'dar toplantı odası, akşamüstü, yorgunluk'};
 const p=L.buildAuditPrompt(c,'[Verse 1]\\nToplantı bitti, odada yine tek başımayım.\\n[Chorus]\\nHerkes benden bekler son kararı.');
 assert.match(p,/CONTEXT-LOCKED EDITORIAL SUGGESTIONS/);
 assert.match(p,/same local semantic role/);
 assert.match(p,/preceding and following lines/);
 assert.match(p,/leave suggested_replacement empty/);
 assert.match(p,/yetki ve sorumluluk dengesizliği/);
});
test('Independent Story Editor cannot add unrelated props, people, places or events',()=>{
 const p=L.buildIndependentReviewPrompt({language:'Turkish',theme:'Karar Masası',creativeTopic:'yetki ve sorumluluk',creativeStory:'toplantı sonrası sorumluluğu paylaşma kararı'},'[Verse 1]\\nToplantı bitti, odada tek başımayım.');
 assert.match(p,/STORY-BOUND REPAIR/);
 assert.match(p,/new prop, person, location, event/);
});
test('Music Fit can repair cadence without changing story meaning',()=>{
 const p=M.buildAuditPrompt({dna:'Emotional Trap',style:'Emotional Trap',bpm:105},'[Verse 1]\\nToplantı bitti, odada tek başımayım.');
 assert.match(p,/CONTEXT-LOCKED MUSIC REPAIRS/);
 assert.match(p,/same semantic role and vocabulary field/);
 assert.match(p,/leave the suggestion empty/);
});
test('Cultural DNA Fit cannot inject off-topic regional words or imagery',()=>{
 const p=C.buildAuditPrompt({dna:'Traditional Turkish Folk',theme:'Karar Masası',creativeTopic:'yetki ve sorumluluk'},'[Verse 1]\\nToplantı bitti.');
 assert.match(p,/CULTURAL SUGGESTION CONTEXT LOCK/);
 assert.match(p,/source-supported, topic-relevant repair/);
});
test('Final Gemini receives the full song context and rejects semantic drift',()=>{
 const p=L.buildFinalEditorialReviewPrompt({language:'Turkish',dna:'Emotional Trap',userStoryRequest:'Karar Masası',theme:'Karar Masası',creativeTopic:'yetki ve sorumluluk',creativeStory:'toplantı sonrası yükü paylaşma',creativeMood:'melancholic',creativeAtmosphere:'dar toplantı odası'},'[Verse 1]\\nToplantı bitti.',{musicFit:{issues:[{line_number:1,exact_quote:'Toplantı',suggested_replacement:'deniz',reason:'test'}]}});
 assert.match(p,/TOPIC \/ SCENE \/ MOOD \/ ATMOSPHERE/);
 assert.match(p,/CONTEXT-LOCK/);
 assert.match(p,/unrelated nouns, props, settings/);
});
test('active Gemini writer uses topic-specific vocabulary rather than interchangeable filler',()=>{
 const p=globalThis.buildStage307OrderedPrompt({language:'Turkish',primaryMusicDna:'Emotional Trap',bpm:105});
 assert.match(p,/SCENE-BOUND WORD CHOICE — STAGE341/);
 assert.match(p,/user’s actual topic and selected story arc/);
});
