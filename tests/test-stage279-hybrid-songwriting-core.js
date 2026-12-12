const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
const start = app.indexOf('function buildStage279HybridLyricWritingGuidance(');
assert.notEqual(start, -1, 'Stage279 hybrid guidance function must exist');
const end = app.indexOf('\nfunction ', start + 10);
const source = app.slice(start, end < 0 ? app.length : end);
const build = vm.runInNewContext('(' + source + ')', {
  buildStage278LyricWritingGuidance: () => 'STAGE278_BASE\nSTAGE270_BASE\nSTAGE276_BASE'
});

test('Afro House preserves the Stage278/270 hybrid unchanged', () => {
  const p = build({ dna: 'Organic Afro House', style: 'African Percussion' }, true);
  assert.equal(p, 'STAGE278_BASE\nSTAGE270_BASE\nSTAGE276_BASE');
});

test('Modern Trap/Drill gets focused narrator, hook and rhythmic-variation guidance', () => {
  const p = build({ dna: 'Modern Trap / Drill', language: 'Turkish' }, true);
  assert.match(p, /STAGE279 — MODERN TRAP \/ DRILL PRECISION/);
  assert.match(p, /recognisable motive, pressure, choice or contradiction/);
  assert.match(p, /only this song’s narrator could own/);
  assert.match(p, /Vary bar length, sentence shape, stress and silence/);
  assert.match(p, /existing single lyrics request/);
});

test('Melodic and Emotional Trap get a distinct emotional-specificity layer', () => {
  const melodic = build({ dna: 'Melodic Trap', language: 'Turkish' }, false);
  const emotional = build({ dna: 'Emotional Trap', language: 'Turkish' }, true);
  assert.match(melodic, /STAGE279 — MELODIC \/ EMOTIONAL TRAP PRECISION/);
  assert.match(emotional, /actual relationship, action, omission, decision or consequence/);
  assert.match(emotional, /one natural, memorable line specific to this song/);
  assert.match(emotional, /Do not force a plot into a mood piece/);
});

test('secondary style layers cannot override the selected primary Music DNA', () => {
  const p = build({ dna: 'Melodic Rap / Hip-Hop / R&B', style: 'Modern Trap / Drill' }, true);
  assert.equal(p, 'STAGE278_BASE\nSTAGE270_BASE\nSTAGE276_BASE');
});

test('Unchanged profiles retain Stage278 guidance byte-for-byte', () => {
  for (const dna of ['Melodic Rap / Hip-Hop / R&B', 'Turkish Pop', 'Turkish Slow', 'House']) {
    assert.equal(build({ dna, language: 'Turkish' }, true), 'STAGE278_BASE\nSTAGE270_BASE\nSTAGE276_BASE');
  }
});

test('both generation routes use Stage280', () => {
  assert.equal((app.match(/buildStage280GenreExperimentGuidance\(currentContext,/g) || []).length, 2);
  assert.doesNotMatch(app, /buildStage279HybridLyricWritingGuidance\(currentContext,/);
});

test('all runtime app mirrors remain byte-identical', () => {
  for (const file of [
    'www/app.js',
    'android-wrapper/app/src/main/assets/app.js',
    'android-wrapper/app/src/main/assets/www/app.js',
    'android-wrapper/app/src/main/assets-runtime/www/app.js'
  ]) {
    assert.equal(fs.readFileSync(path.join(root, file), 'utf8'), app, file + ' must match app.js');
  }
  const gradle = fs.readFileSync(path.join(root, 'android-wrapper/app/build.gradle.kts'), 'utf8');
  assert.match(gradle, /versionCode = 124/);
  assert.match(gradle, /versionName = "8.5.24"/);
});
