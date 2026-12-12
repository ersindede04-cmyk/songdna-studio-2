// Stage281 branch-specific regression coverage; keeps the Stage280 A/B/C controls intact.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const root = path.resolve(__dirname, '..');
const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
const start = app.indexOf('function buildStage280GenreExperimentGuidance(');
assert.notEqual(start, -1, 'Stage280 experiment guidance function must exist');
const end = app.indexOf('\nfunction ', start + 10);
const source = app.slice(start, end < 0 ? app.length : end);
const calls = [];
const build = vm.runInNewContext('(' + source + ')', {
  buildStage270NaturalSongwritingCraftProtocol: () => { calls.push('stage270'); return 'STAGE270_SHARED_CORE'; },
  buildStage279HybridLyricWritingGuidance: () => { calls.push('stage279-A'); return 'STAGE279_CONTROL'; }
});

test('Stage280 A control preserves the previous Modern Trap/Drill prompt exactly', () => {
  calls.length = 0;
  assert.equal(build({ primaryMusicDna: 'Modern Trap / Drill' }, true, 'A'), 'STAGE279_CONTROL');
  assert.deepEqual(calls, ['stage279-A']);
});

test('Stage280 B uses speech-cadence method and replaces, rather than stacks, Stage279 overlay', () => {
  calls.length = 0;
  const p = build({ primaryMusicDna: 'Modern Trap / Drill', style: 'Afro House' }, true, 'B');
  assert.match(p, /^STAGE270_SHARED_CORE/);
  assert.match(p, /SPEECH-CADENCE METHOD/);
  assert.match(p, /sentence length, stress, pauses and breath/);
  assert.match(p, /not a generic slogan/);
  assert.doesNotMatch(p, /STAGE279_CONTROL/);
  assert.deepEqual(calls, ['stage270']);
});

test('Stage280 C offers a distinct pressure-and-choice alternative', () => {
  calls.length = 0;
  const p = build({ primaryMusicDna: 'Drill' }, false, 'C');
  assert.match(p, /PRESSURE-AND-CHOICE METHOD/);
  assert.match(p, /central pressure, contradiction or decision/);
  assert.match(p, /Verse 2 should change the listener’s understanding/);
  assert.deepEqual(calls, ['stage270']);
});

test('secondary style cannot trigger a Modern Trap/Drill experiment', () => {
  calls.length = 0;
  const p = build({ primaryMusicDna: 'Melodic Rap / Hip-Hop / R&B', style: 'Modern Trap / Drill' }, true, 'B');
  assert.equal(p, 'STAGE279_CONTROL');
  assert.deepEqual(calls, ['stage279-A']);
});

test('non-target successful profiles preserve Stage279 guidance unchanged', () => {
  for (const dna of ['Organic Afro House', 'Melodic Trap', 'Emotional Trap', 'Melodic Rap / Hip-Hop / R&B', 'Turkish Pop']) {
    calls.length = 0;
    assert.equal(build({ primaryMusicDna: dna }, true, 'B'), 'STAGE279_CONTROL', dna);
    assert.deepEqual(calls, ['stage279-A']);
  }
});

test('Stage281 wraps Stage280 B on both production routes', () => {
  assert.equal((app.match(/buildStage281LanguageHookGenreConsistencyGuidance\(currentContext,/g) || []).length, 2);
  assert.equal((app.match(/buildStage281LanguageHookGenreConsistencyGuidance\(currentContext,true\)/g) || []).length, 1);
  assert.equal((app.match(/buildStage281LanguageHookGenreConsistencyGuidance\(currentContext,false\)/g) || []).length, 1);
});

test('all app runtime mirrors are byte-identical and Android identity is Stage281', () => {
  for (const file of [
    'www/app.js',
    'android-wrapper/app/src/main/assets/app.js',
    'android-wrapper/app/src/main/assets/www/app.js',
    'android-wrapper/app/src/main/assets-runtime/www/app.js'
  ]) assert.equal(fs.readFileSync(path.join(root, file), 'utf8'), app, file);
  const gradle = fs.readFileSync(path.join(root, 'android-wrapper/app/build.gradle.kts'), 'utf8');
  assert.match(gradle, /versionCode = 125/);
  assert.match(gradle, /versionName = "8.5.25"/);
  for (const file of ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']) {
    const html=fs.readFileSync(path.join(root,file),'utf8');
    assert.match(html,/8\.5\.25/);
    assert.match(html,/Stage281/);
    assert.match(html,/Build 125/);
  }
});
