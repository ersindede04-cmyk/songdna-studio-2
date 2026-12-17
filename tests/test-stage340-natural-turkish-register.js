const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
require(path.join(root,'lyrics-coherence-engine.js'));
test('Turkish songwriting prompt prioritizes everyday native speech without flattening genre',()=>{
 const prompt=global.buildStage288CompletePromptSynthesis({dna:'Melodic Trap',language:'Turkish'},true);
 assert.match(prompt,/TURKISH PHRASE CHECK/);
 assert.match(prompt,/everyday Turkish a fluent speaker would say and sing/);
 assert.match(prompt,/preserve poetic\/traditional register when idiomatic/i);
});
test('Turkish daily-speech layer does not leak into other song languages',()=>{
 const prompt=global.buildStage288CompletePromptSynthesis({dna:'Melodic Trap',language:'English'},true);
 assert.doesNotMatch(prompt,/TURKISH PHRASE CHECK/);
});
test('LYRICMIND checks spoken Turkish collocations while protecting poetic and traditional registers',()=>{
 const prompt=global.SongDnaLyricsCoherenceEngine.buildAuditPrompt({language:'Turkish',interfaceLanguage:'Turkish'},'[Verse 1]\nÖrnek söz');
 assert.match(prompt,/TURKISH DAILY-SPEECH CHECK/);
 assert.match(prompt,/verb–noun and adjective–noun collocations/);
 assert.match(prompt,/Do not flatten a purposeful metaphor, dialect, traditional diction/);
});
test('LYRICMIND daily-speech instruction remains language-scoped',()=>{
 const prompt=global.SongDnaLyricsCoherenceEngine.buildAuditPrompt({language:'English',interfaceLanguage:'Turkish'},'[Verse 1]\nExample lyric');
 assert.doesNotMatch(prompt,/TURKISH DAILY-SPEECH CHECK/);
});
test('Stage340 runtime copies remain byte-identical',()=>{
 for(const [file,dirs] of Object.entries({
  'app.js':['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'],
  'stage288-complete-prompt-synthesis.js':['www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets-runtime/www/stage288-complete-prompt-synthesis.js'],
  'lyrics-coherence-engine.js':['www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets-runtime/www/lyrics-coherence-engine.js']
 }))for(const copy of dirs)assert.deepEqual(fs.readFileSync(path.join(root,file)),fs.readFileSync(path.join(root,copy)),copy);
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 assert.match(html,/id="apiBase" type="url" inputmode="url" autocomplete="url"/);
 assert.match(html,/id="appToken" type="password" autocomplete="off"/);
});
