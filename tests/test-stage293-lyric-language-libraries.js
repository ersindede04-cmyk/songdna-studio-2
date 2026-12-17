'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const librarySource = fs.readFileSync(path.join(root, 'stage293-lyric-language-libraries.js'), 'utf8');
const promptSource = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');

function runtime() {
  const context = vm.createContext({});
  vm.runInContext(librarySource, context);
  vm.runInContext(promptSource, context);
  return context;
}

test('Arabesk request receives only a short topic-matched living-language packet', () => {
  const r = runtime();
  const prompt = r.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Traditional Turkish Arabesk',
    language: 'Turkish',
    userStoryRequest: 'Geçim sıkıntısı yüzünden ailesine yetemeyen bir insanın hikâyesi; yoksulluk ve alın teri.'
  }, false);
  assert.match(prompt, /GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE/);
  assert.match(prompt, /alın teri|ekmek kavgası|geçim derdi/);
  assert.match(prompt, /zorunda değilsin/);
  assert.ok(prompt.length < 6000, 'lexical packet should stay compact');
});

test('automatic story seeds also guide lexical retrieval', () => {
  const r = runtime();
  const prompt = r.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Traditional Turkish Arabesk',
    language: 'Turkish',
    autoStorySeed: { storyBrief: 'Geçim sıkıntısı çeken bir babanın ailesine yetme mücadelesi.' }
  }, true);
  assert.match(prompt, /GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE/);
  assert.match(prompt, /geçim derdi|ekmek kavgası|alın teri/);
});

test('TSM retrieves classical vocabulary and keeps prosody guidance', () => {
  const r = runtime();
  const prompt = r.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Turkish Classical Art Music',
    language: 'Turkish',
    theme: 'Kavuşamayan iki insanın hicranı ve vuslat ümidi'
  }, false);
  assert.match(prompt, /hicran/);
  assert.match(prompt, /vuslat/);
  assert.match(prompt, /prozodi|prozodi/i);
});

test('explicit Alevi-Bektashi deyiş context filters to tradition-specific vocabulary', () => {
  const r = runtime();
  const packet = r.MelodyDNALexicalLibraries.retrieveLexicalPacket({
    musicDNA: 'Turkish Folk Music',
    requestText: 'Alevi-Bektaşi deyişinde ikrar ve yol erkânı',
    limit: 5
  });
  assert.equal(packet.genre, 'folk');
  assert.ok(packet.records.some(x => x.expression.includes('ikrar vermek')));
  assert.ok(packet.records.every(x => x.provenance));
  const selectedTradition = r.MelodyDNALexicalLibraries.retrieveLexicalPacket({
    musicDNA: 'Alevi-Bektaşi Deyiş',
    requestText: 'Bir yol kardeşiyle dayanışma ve insan sevgisi',
    limit: 5
  });
  assert.ok(selectedTradition.records.length > 0);
  assert.ok(selectedTradition.records.some(x => x.expression === 'yol kardeşi'));
});

test('Fantezi uses a restrained Pop-Arabesk bridge rather than a fourth huge lexicon', () => {
  const r = runtime();
  const prompt = r.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Traditional Turkish Fantazi Music',
    language: 'Turkish',
    theme: 'Duygulu ama akılda kalıcı bir ayrılık hikâyesi'
  }, false);
  assert.match(prompt, /Popun anlaşılır/);
  assert.match(prompt, /GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE/);
});

test('modern genres are not contaminated by words in the user story mentioning Arabesk', () => {
  const r = runtime();
  const prompt = r.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Modern Trap / Drill',
    language: 'Turkish',
    userStoryRequest: 'Arabesk filmler gibi acıklı olmayan, kendi ayakları üzerinde duran bir gencin hikâyesi.'
  }, false);
  assert.match(prompt, /Modern Trap\/Drill:/);
  assert.doesNotMatch(prompt, /Arabesk:/);
});

test('non-Turkish lyrics do not receive Turkish-only lexical packets', () => {
  const r = runtime();
  const prompt = r.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Traditional Turkish Arabesk',
    language: 'English',
    userStoryRequest: 'A story about longing and hardship'
  }, false);
  assert.doesNotMatch(prompt, /GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE/);
});

test('the lexical runtime contains no network or Gemini request behavior', () => {
  assert.doesNotMatch(librarySource, /fetch\s*\(|XMLHttpRequest|postGemini|\/api\//);
});
