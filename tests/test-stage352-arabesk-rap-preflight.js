'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const catalogLine = fs.readFileSync(path.join(root, 'app.js'), 'utf8').split('\n')[51];
const catalog = JSON.parse(catalogLine.slice('const GLOBAL_MUSIC_DNA='.length).replace(/;\s*$/, ''));
const composerSource = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');

function runtime() {
  const context = vm.createContext({});
  vm.runInContext(composerSource, context);
  return context;
}

test('Arabesk Rap receives its own primary-DNA writing lens', () => {
  const c = runtime();
  const lens = c.buildStage285BestGenreGuidance({ primaryMusicDna: '15 · Turkish Arabesk Rap' });
  assert.match(lens, /STAGE352 — TURKISH ARABESK RAP/);
  assert.match(lens, /contemporary, conversational and rhythmically precise/i);
  const prompt = c.buildStage288CompletePromptSynthesis({ primaryMusicDna: '15 · Turkish Arabesk Rap', language: 'Turkish' }, true);
  assert.match(prompt, /STAGE352 — TURKISH ARABESK RAP/);
  assert.match(prompt, /STAGE321 SINGLE-OWNER SONGWRITING EDITORIAL/);
});

test('all 79 current Music DNA profiles complete prompt preflight without anchor exceptions', () => {
  const c = runtime();
  assert.equal(catalog.music_dna_profiles.length, 79);
  for (const profile of catalog.music_dna_profiles) {
    const prompt = c.buildStage288CompletePromptSynthesis({ primaryMusicDna: profile.name, language: 'Turkish' }, true);
    assert.equal(typeof prompt, 'string', profile.id + ' ' + profile.name);
    assert.ok(prompt.length > 100, profile.id + ' ' + profile.name);
  }
});

test('stale chorus anchor falls back safely rather than aborting generation', () => {
  const c = runtime();
  const prompt = c.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Dark Rap', language: 'Turkish' }, true);
  assert.match(prompt, /MELODIC DELIVERY CONTRAST/);
  assert.match(prompt, /8\. FINAL CHECK:/);
});

test('browser lexical runtime routes Arabesk Rap before generic Rap', () => {
  const source = fs.readFileSync(path.join(root, 'stage293-lyric-language-libraries.js'), 'utf8');
  const c = vm.createContext({});
  vm.runInContext(source, c);
  const packet = c.MelodyDNALexicalLibraries.retrieveLexicalPacket({
    musicDNA: 'Turkish Arabesk Rap', requestText: 'aşk, hasret, ayrılık ve özlem', limit: 6
  });
  assert.equal(packet.genre, 'arabeskRap');
  assert.ok(packet.records.length > 0);
  assert.match(packet.instruction, /çağdaş, doğal Türkçe rap akışını/i);
});

test('active Stage287 Lyrics path completes and adds no request or endpoint', () => {
  const c = vm.createContext({});
  vm.runInContext(fs.readFileSync(path.join(root, 'stage287-compact-human-songwriting.js'), 'utf8'), c);
  vm.runInContext(composerSource, c);
  const prompt = c.MelodyDNAStage287.makeLyricsPrompt({
    dna: '15 · Turkish Arabesk Rap', style: 'Turkish Arabesk Rap', language: 'Turkish',
    bpm: 100, userStoryRequest: '', fusion: '', mainVoice: 'male lead', back: 'none'
  });
  assert.match(prompt, /STAGE352 — TURKISH ARABESK RAP/);
  assert.match(prompt, /SELECTED CREATIVE INPUT/);
  assert.doesNotMatch(composerSource, /postGemini|fetch\s*\(|\/api\//);
});
