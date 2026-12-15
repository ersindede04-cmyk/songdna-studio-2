'use strict';
const assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
global.SongDnaMultilingualQualityEngine=require(path.join(root,'multilingual-quality-engine.js'));
const multilingual=global.SongDnaMultilingualQualityEngine,audit=require(path.join(root,'lyrics-coherence-engine.js'));
assert.equal(multilingual.PROFILES.length,28);assert.equal(audit.LANGUAGE_PROFILES.length,28);
for(const language of audit.LANGUAGE_PROFILES){
 const result=multilingual.analyze({language});assert.equal(result.status,'profile-guidance-available',language);
 assert.ok(result.script&&result.alignmentUnit,language);
 assert.ok(audit.languageAuditLayer(language).includes('LAYER 2 — LANGUAGE NATURALNESS'),language);
}
assert.equal(multilingual.analyze({language:'Spanish',languageLabel:'Español'}).language,'Spanish');
assert.equal(multilingual.resolve('Türkçe').name,'Turkish');
assert.equal(multilingual.resolve('Français').name,'French');
assert.equal(multilingual.resolve('Español').name,'Spanish');
const lyrics='[Verse 1]\nNo sé cómo volver a empezar';
const prompt=audit.buildAuditPrompt({language:'Spanish',languageLabel:'Español',interfaceLanguage:'Turkish',dna:'Latin Pop'},lyrics);
assert.ok(prompt.includes('selected main lyric language is exactly: Spanish'));
assert.ok(prompt.includes('MULTILINGUAL PROSODY GUARD / EDITORIAL (Spanish'));
assert.ok(prompt.includes('For EVERY selected lyric language'));
assert.ok(!prompt.includes('When the selected lyric language is Turkish'));
assert.ok(audit.languageAuditLayer('Mandarin Chinese').toLowerCase().includes('lexical tone'));
assert.ok(audit.languageAuditLayer('Japanese').toLowerCase().includes('mora'));
assert.ok(audit.languageAuditLayer('Brazilian Portuguese').includes('Brazilian Portuguese'));
const unknown=multilingual.analyze({language:'Unknown dialect'});assert.equal(unknown.status,'unresolved-language');assert.equal(unknown.confidence,0);
const selection={text:'No sé cómo volver',start:10,end:27};
assert.ok(audit.buildSmartRewritePrompt({language:'Spanish'},lyrics,selection).includes('MULTILINGUAL PROSODY GUARD / EDITORIAL (Spanish'));
assert.ok(audit.buildFocusedCorrectionPrompt({language:'Spanish'},lyrics,{line_number:2,exact_quote:'No sé cómo volver'}).includes('MULTILINGUAL PROSODY GUARD / EDITORIAL (Spanish'));
for(const files of [
 ['lyrics-coherence-engine.js','www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js'],
 ['multilingual-quality-engine.js','www/multilingual-quality-engine.js','android-wrapper/app/src/main/assets/multilingual-quality-engine.js','android-wrapper/app/src/main/assets/www/multilingual-quality-engine.js']
]){
 const contents=files.map(f=>fs.readFileSync(path.join(root,f),'utf8'));assert.ok(contents.every(x=>x===contents[0]),files[0]);
}
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');assert.ok(app.includes('buildStage285BestGenreGuidance(currentContext,true)'));assert.ok(app.includes('buildStage285BestGenreGuidance(currentContext,false)'));assert.ok(!app.includes('hasBlockedDefaultMotif(rawText)'));
const story=require(path.join(root,'stage302-human-story-engine.js'));assert.equal(story.nonLoveCardCount,16);assert.equal(story.loveCardCount,16);
console.log('PASS Stage304: 28 language profiles, language-aware audit/correction prompts, unknown-language fallback, mirrors and Stage303 story preservation.');
