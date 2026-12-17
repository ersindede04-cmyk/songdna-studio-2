'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.join(__dirname, '..', 'tools', 'lyric-language-libraries');
const files = [
  ['turk-yasayan-gunluk-dil.json', 38],
  ['turk-halk-muzigi-soz-varligi.json', 48],
  ['turk-arabesk-duygu-ek-kutuphanesi.json', 33],
  ['turk-sanat-muzigi-gufte-ek-kutuphanesi.json', 28]
];
test('Stage298 Turkish vocabulary silos have valid, contextual records', () => {
  for (const [file, expected] of files) {
    const data = JSON.parse(fs.readFileSync(path.join(root, file), 'utf8'));
    assert.ok(data.libraryId && data.title && data.version);
    assert.equal(data.records.length, expected, file);
    const ids = new Set();
    for (const item of data.records) {
      assert.ok(item.id && item.expression && item.meaning, file);
      assert.ok(Array.isArray(item.emotion) && item.emotion.length, item.id);
      assert.ok(Array.isArray(item.traditions) && item.traditions.length, item.id);
      assert.ok(item.register && item.provenance && item.usageGuidance, item.id);
      assert.ok(Array.isArray(item.sourceRefs) && item.sourceRefs.length, item.id);
      assert.ok(!ids.has(item.id), 'duplicate id: ' + item.id);
      ids.add(item.id);
    }
  }
});
test('regional and ritual terms are not mislabelled as universal everyday Turkish', () => {
  const data = JSON.parse(fs.readFileSync(path.join(root, 'turk-halk-muzigi-soz-varligi.json'), 'utf8'));
  for (const id of ['folk-009','folk-010','folk-011','folk-012','folk-013','folk-014','folk-015','folk-016','folk-017']) {
    const item = data.records.find(x => x.id === id);
    assert.ok(item);
    assert.ok(item.traditions.includes('alevi-bektasi'));
  }
});
