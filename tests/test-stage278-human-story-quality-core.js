const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
const start = app.indexOf('function buildStage278LyricWritingGuidance(');
assert.notEqual(start, -1, 'Stage278 guidance function must exist');
const end = app.indexOf('\nfunction ', start + 10);
const source = app.slice(start, end < 0 ? app.length : end);
const calls = [];
const build = vm.runInNewContext('(' + source + ')', {
  buildStage268HumanTruthSceneArchitecture: () => { calls.push('268-human'); return '268-human'; },
  buildStage268SelectiveEditorialStandard: () => { calls.push('268-editorial'); return '268-editorial'; },
  buildStage269NaturalLanguageOriginalityProtocol: () => { calls.push('269'); return '269'; },
  buildStage269ASemanticIntegrityProtocol: () => { calls.push('269A'); return '269A'; },
  buildStage270NaturalSongwritingCraftProtocol: () => { calls.push('270'); return '270'; },
  buildStage275EvidenceLedLyricCraftProtocol: () => { calls.push('275'); return '275'; },
  buildStage276GenreAwareLyricFitProtocol: () => { calls.push('276'); return '276'; }
});

test('Organic Afro House combines Stage270 quality discipline with the concise human-story approach', () => {
  calls.length = 0;
  const p = build({ dna: 'Organic Afro House', style: 'African Percussion', language: 'Turkish' }, true);
  assert.match(p, /STAGE270 QUALITY STANDARD/);
  assert.match(p, /believable human situation/);
  assert.match(p, /specific, ordinary human behaviour/);
  assert.match(p, /cyclical, earthy, hypnotic dance groove/);
  assert.match(p, /Repetition is welcome when it gains energy, meaning or a fresh response/);
  assert.match(p, /Call-and-response is optional/);
  assert.match(p, /Do not invent African-language words/);
  assert.match(p, /meaning and natural speech come first, rhyme last/);
  assert.ok(p.length < 5000, 'combined prompt should remain materially shorter than the old seven-layer stack');
  assert.deepEqual(calls, []);
});

test('Modern Trap/Drill and other profiles retain the existing guidance in this first sequential step', () => {
  for (const dna of ['Modern Trap / Drill', 'Melodic Rap / Hip-Hop / R&B', 'Melodic Trap', 'Emotional Trap']) {
    calls.length = 0;
    const p = build({ dna, style: '', language: 'Turkish' }, true);
    assert.match(p, /268-human/);
    assert.match(p, /270/);
    assert.match(p, /275/);
    assert.match(p, /276/);
    assert.deepEqual(calls, ['268-human', '268-editorial', '269', '269A', '270', '275', '276']);
  }
});

test('both automatic and user-brief generation routes use the same Stage278 helper', () => {
  assert.equal((app.match(/buildStage278LyricWritingGuidance\(currentContext,/g) || []).length, 2);
  assert.doesNotMatch(app, /buildStage277LyricWritingGuidance\(currentContext,/);
});

test('all runtime app mirrors stay byte-identical', () => {
  const mirrors = [
    'www/app.js',
    'android-wrapper/app/src/main/assets/app.js',
    'android-wrapper/app/src/main/assets/www/app.js',
    'android-wrapper/app/src/main/assets-runtime/www/app.js'
  ];
  for (const file of mirrors) {
    assert.equal(fs.readFileSync(path.join(root, file), 'utf8'), app, file + ' must match app.js');
  }
});
