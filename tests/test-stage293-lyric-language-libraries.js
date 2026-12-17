'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const lexical = require('../tools/lyric-language-libraries/selector.js');
const librarySource = fs.readFileSync(path.join(root, 'stage293-lyric-language-libraries.js'), 'utf8');
const promptSource = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');

test('Arabesk request receives only a short topic-matched living-language packet', () => {
  const packet = lexical.retrieveLexicalPacket({
    musicDNA: 'Traditional Turkish Arabesk',
    requestText: 'Geçim sıkıntısı yüzünden ailesine yetemeyen bir insanın hikâyesi; yoksulluk ve alın teri.',
    limit: 5
  });
  assert.equal(packet.genre, 'arabesk');
  assert.ok(packet.records.length > 0 && packet.records.length <= 5);
  assert.ok(packet.records.some(x => /alın teri|ekmek kavgası|geçim derdi/.test(x.expression)));
  assert.match(packet.instruction, /İstenen temayı somut bir insan hikâyesiyle anlat/);
  assert.match(packet.instruction, /zorunda değilsin/);
});

test('automatic story seed content can guide lexical retrieval without a second engine', () => {
  const storyBrief = 'Geçim sıkıntısı çeken bir babanın ailesine yetme mücadelesi.';
  const packet = lexical.retrieveLexicalPacket({
    musicDNA: 'Traditional Turkish Arabesk',
    requestText: storyBrief,
    limit: 5
  });
  assert.equal(packet.genre, 'arabesk');
  assert.ok(packet.records.some(x => /geçim derdi|ekmek kavgası|alın teri/.test(x.expression)));
});

test('TSM retrieves classical vocabulary and keeps prosody guidance', () => {
  const packet = lexical.retrieveLexicalPacket({
    musicDNA: 'Turkish Classical Art Music',
    requestText: 'Kavuşamayan iki insanın hicranı ve vuslat ümidi',
    limit: 5
  });
  assert.equal(packet.genre, 'tsm');
  assert.ok(packet.records.some(x => /hicran|vuslat/.test(x.expression)));
  assert.match(packet.instruction, /prozod/i);
});

test('explicit Alevi-Bektashi deyiş context filters to tradition-specific vocabulary', () => {
  const packet = lexical.retrieveLexicalPacket({
    musicDNA: 'Turkish Folk Music',
    requestText: 'Alevi-Bektaşi deyişinde ikrar ve yol erkânı',
    tradition: 'deyiş',
    limit: 5
  });
  assert.equal(packet.genre, 'folk');
  assert.ok(packet.records.some(x => x.expression.includes('ikrar vermek')));
  assert.ok(packet.records.every(x => x.provenance));
  const selectedTradition = lexical.retrieveLexicalPacket({
    musicDNA: 'Alevi-Bektaşi Deyiş',
    requestText: 'Bir yol kardeşiyle dayanışma ve insan sevgisi',
    tradition: 'deyiş',
    limit: 5
  });
  assert.ok(selectedTradition.records.some(x => x.expression === 'yol kardeşi'));
});

test('Fantezi uses a restrained Pop-Arabesk bridge rather than a fourth huge lexicon', () => {
  const packet = lexical.retrieveLexicalPacket({
    musicDNA: 'Traditional Turkish Fantazi Music',
    requestText: 'Duygulu ama akılda kalıcı bir ayrılık hikâyesi',
    limit: 5
  });
  assert.equal(packet.genre, 'fantezi');
  assert.match(packet.instruction, /Popun anlaşılır/);
});

test('modern primary genres are not contaminated by incidental Arabesk mentions in the story', () => {
  const packet = lexical.retrieveLexicalPacket({
    musicDNA: 'Modern Trap / Drill',
    requestText: 'Arabesk filmler gibi acıklı olmayan, kendi ayakları üzerinde duran bir gencin hikâyesi.',
    limit: 5
  });
  assert.equal(packet.genre, 'trap');
  assert.doesNotMatch(packet.instruction, /Arabesk:/);
  assert.ok(packet.records.every(x => !/arabesk/i.test(x.expression)));
});

test('non-Turkish lyrics are gated from Turkish-only lexical packets in Stage288', () => {
  assert.match(promptSource, /const language = String\(c\.language/);
  assert.match(promptSource, /if \(language && !\(\/turkish\|türkçe\|turkce\|\^tr\$/);
  assert.match(promptSource, /GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE/);
});

test('the lexical runtime contains no network or Gemini request behavior', () => {
  assert.doesNotMatch(librarySource, /fetch\s*\(|XMLHttpRequest|postGemini|\/api\//);
  assert.match(promptSource, /library\.retrieveLexicalPacket/);
});
