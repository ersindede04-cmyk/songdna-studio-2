const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
const start = app.indexOf('function buildStage277LyricWritingGuidance(');
assert.notEqual(start, -1, 'Stage277 guidance function must exist');
const end = app.indexOf('\nfunction ', start + 10);
const source = app.slice(start, end < 0 ? app.length : end);
const build = vm.runInNewContext('(' + source + ')', {\n  buildStage268HumanTruthSceneArchitecture: () => 'STAGE268 preserved',\n  buildStage268SelectiveEditorialStandard: () => 'STAGE268 editorial preserved',\n  buildStage269NaturalLanguageOriginalityProtocol: () => 'STAGE269 preserved',\n  buildStage269ASemanticIntegrityProtocol: () => 'STAGE269A preserved',\n  buildStage270NaturalSongwritingCraftProtocol: () => 'STAGE270 preserved',\n  buildStage275EvidenceLedLyricCraftProtocol: () => 'STAGE275 preserved',\n  buildStage276GenreAwareLyricFitProtocol: () => 'STAGE276 preserved'\n});

test('low-scoring Organic Afro House uses concise, groove-aware lyric guidance', () => {
  const p = build({ dna: 'Organic Afro House', style: 'African Percussion' }, true);
  assert.match(p, /cyclical, organic dance groove/);
  assert.match(p, /Call-and-response is optional/);
  assert.match(p, /Do not invent African-language words/);
  assert.ok(p.length < 1500, 'Afro House prompt should be materially shorter than the legacy stack');
  assert.doesNotMatch(p, /STAGE270|STAGE275|STAGE276/);
});

test('low-scoring Modern Trap / Drill gets a specific non-stereotyped definition', () => {
  const p = build({ dna: 'Modern Trap', style: 'Drill' }, false);
  assert.match(p, /distinct voice, a believable motive/);
  assert.match(p, /Avoid default threats, weapons, crime/);
  assert.ok(p.length < 1500);
});

test('low-scoring Melodic Rap / Hip-Hop / R&B gets a separate profile', () => {
  const p = build({ dna: 'Melodic Rap', style: 'Hip-Hop / R&B' }, true);
  assert.match(p, /verses sound like a real person speaking rhythmically/);
  assert.match(p, /Keep the character larger than a job or label/);
  assert.ok(p.length < 1500);
});

test('profiles with 7+ evidence retain the prior writing guidance unchanged', () => {
  for (const dna of [
    'Melodic Trap',
    'Emotional Trap / Melodic Rap / Cloud Rap',
    'Turkish Pop / Slow 4/4'
  ]) {
    const p = build({ dna, style: '' }, true);
    assert.match(p, /STAGE268/);
    assert.match(p, /STAGE270/);
    assert.match(p, /STAGE275/);
    assert.match(p, /STAGE276/);
  }
});

test('all runtime app mirrors select the same Stage277 guidance helper', () => {
  const mirrors = [
    'www/app.js',
    'android-wrapper/app/src/main/assets/app.js',
    'android-wrapper/app/src/main/assets/www/app.js',
    'android-wrapper/app/src/main/assets-runtime/www/app.js'
  ];
  for (const file of mirrors) {
    assert.equal(fs.readFileSync(path.join(root, file), 'utf8'), app, file + ' must match app.js');
  }
  assert.equal((app.match(/buildStage277LyricWritingGuidance\(currentContext,/g) || []).length, 2);
});
