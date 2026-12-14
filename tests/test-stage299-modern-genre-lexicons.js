'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.join(__dirname, '..', 'tools', 'lyric-language-libraries');
const files = ["turk-modern-pop-sozluk.json","turk-modern-hiphop-rap-sozluk.json","turk-modern-trap-sozluk.json","turk-duygusal-trap-melodic-rap-sozluk.json","turk-modern-rock-sozluk.json","turk-dance-pop-sozluk.json","turk-house-sozluk.json","turk-afro-house-sozluk.json","turk-elektronik-muzik-sozluk.json"];
test('Stage299 modern genre lexicons are valid and genre-scoped', () => {
  for (const file of files) {
    const lib = JSON.parse(fs.readFileSync(path.join(root, file), 'utf8'));
    assert.ok(lib.libraryId && lib.title && lib.version);
    assert.ok(Array.isArray(lib.genreProfiles) && lib.genreProfiles.length);
    assert.ok(lib.records.length >= 10);
    const ids = new Set();
    for (const r of lib.records) {
      assert.ok(r.id && r.expression && r.meaning && r.function);
      assert.ok(Array.isArray(r.emotion) && r.emotion.length);
      assert.ok(r.register && r.language && r.provenance && r.confidence);
      assert.ok(r.usageGuidance && !ids.has(r.id));
      ids.add(r.id);
    }
  }
});
test('English and hybrid entries are explicitly marked', () => {
  for (const file of files) {
    const lib = JSON.parse(fs.readFileSync(path.join(root, file), 'utf8'));
    for (const r of lib.records.filter(x => x.language !== 'tr')) {
      assert.ok(['code-switch','slang-code-switch','non-lexical-vocal','performance-pattern','hybrid-metaphor'].includes(r.register) || r.language === 'tr-en');
    }
  }
});
