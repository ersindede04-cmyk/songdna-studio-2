'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const lexical = require('../tools/lyric-language-libraries/selector.js');

const cases = [
  ['Turkish Pop', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'pop'],
  ['Turkish Arabesk', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'arabesk'],
  ['Türk Halk Müziği', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'folk'],
  ['Türk Sanat Müziği', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'tsm'],
  ['Modern Trap / Drill', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'trap'],
  ['Hip-Hop / Rap', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'rap'],
  ['Turkish Rock', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'rock'],
  ['Dance Pop', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'dancePop'],
  ['Afro House', 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak', 'afroHouse']
];

test('Stage353 sends up to fifteen unique expressions for each matched primary genre', () => {
  for (const [musicDNA, requestText, genre] of cases) {
    const packet = lexical.retrieveLexicalPacket({ musicDNA, requestText, limit: 15 });
    assert.equal(packet.genre, genre, musicDNA);
    assert.ok(packet.records.length > 0 && packet.records.length <= 15, musicDNA);
    const expressions = packet.records.map(x => x.expression.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLocaleLowerCase('tr-TR'));
    assert.equal(new Set(expressions).size, expressions.length, musicDNA + ' contains duplicate expressions');
    assert.ok(packet.records.every(x => x.meaning && x.usageGuidance), musicDNA + ' must carry meaning and usage guidance');
  }
});

test('Stage353 Turkish Pop and Arabesk use distinct genre-specific candidate pools', () => {
  const requestText = 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak';
  const pop = lexical.retrieveLexicalPacket({ musicDNA: 'Turkish Pop', requestText, limit: 15 });
  const arabesk = lexical.retrieveLexicalPacket({ musicDNA: 'Turkish Arabesk', requestText, limit: 15 });
  assert.notDeepEqual(pop.records.map(x => x.expression), arabesk.records.map(x => x.expression));
  assert.match(pop.instruction, /yaşayan, anlaşılır ve melodik Türkçe kullan/);
  assert.match(arabesk.instruction, /somut bir insan hikâyesiyle anlat/);
});

test('Stage353 existing Stage288 prompt passes fifteen lexical candidates into the same lyric prompt', () => {
  const context = vm.createContext({});
  vm.runInContext(fs.readFileSync(path.join(root, 'stage293-lyric-language-libraries.js'), 'utf8'), context);
  vm.runInContext(fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8'), context);
  const requestText = 'özlem, ayrılık, hasret, sevda, yalnızlık ve yeniden başlamak';
  const packet = context.MelodyDNALexicalLibraries.retrieveLexicalPacket({
    musicDNA: 'Turkish Pop', requestText, limit: 15
  });
  assert.equal(packet.records.length, 15);
  const prompt = context.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Turkish Pop', language: 'Turkish', userStoryRequest: requestText
  }, true);
  assert.match(prompt, /LANGUAGE-SPECIFIC VOCABULARY SUPPORT/);
  assert.match(prompt, /Bağlama uygun söz varlığı adayları/);
  for (const record of packet.records) assert.ok(prompt.includes(record.expression), record.expression);
  assert.match(prompt, /Kullanım zorunlu değildir/);
  assert.match(prompt, /Yalnızca anlamı, anlatıcıya ve hikâyeye gerçekten uyuyorsa seç/);
});

test('Stage353 does not add a Gemini request, backend endpoint or audit engine', () => {
  const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
  const prompt = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');
  assert.equal((app.match(/postGemini\('\/api\/lyrics',prompt\)/g) || []).length, 1);
  assert.match(prompt, /limit: 15/);
  assert.doesNotMatch(prompt, /postGemini|fetch\s*\(|\/api\//);
});

test('Stage353 canonical library inventory and runtime mirrors are synchronized', () => {
  const dir = path.join(root, 'tools/lyric-language-libraries');
  const files = fs.readdirSync(dir).filter(x => x.endsWith('.json') && !['schema.json', 'modern-genre-research-index.json'].includes(x));
  const count = files.reduce((sum, file) => sum + JSON.parse(fs.readFileSync(path.join(dir, file), 'utf8')).records.length, 0);
  assert.equal(files.length, 26);
  assert.equal(count, 535);
  const bundle = fs.readFileSync(path.join(root, 'stage293-lyric-language-libraries.js'));
  for (const d of ['www', 'android-wrapper/app/src/main/assets', 'android-wrapper/app/src/main/assets/www', 'android-wrapper/app/src/main/assets-runtime/www']) {
    assert.deepEqual(fs.readFileSync(path.join(root, d, 'stage293-lyric-language-libraries.js')), bundle, d);
  }
});
