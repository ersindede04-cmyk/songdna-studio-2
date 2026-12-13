'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'stage287-compact-human-songwriting.js'), 'utf8');

function context() {
  const c = vm.createContext({
    buildGeminiInstructionEnvelope: (kind, _data, base) => 'LEGACY:' + kind + ':' + base
  });
  vm.runInContext(source, c);
  return c;
}

const sample = {
  dna: 'Organic Afro House', style: 'Organic Afro House', fusion: 'none',
  bpm: 105, energy: 'High', language: 'Turkish',
  mainVoice: 'Female lead', back: 'Male response',
  userStoryRequest: 'Yıllar sonra kardeşiyle barışmak isteyen bir kadın; ikisi de ilk adımı atamıyor.',
  theme: 'Aile içinde barışma', localWords: 'eski anahtar',
  notes: 'Umutlu ama ölçülü bir son.', exclude: 'Trap vokali olmasın.',
  storyDiversityGuidance: 'Son şarkılarda yağmur ve gece sokakları tekrarlandı.',
  autoStorySeed: { storyBrief: 'This must not replace the explicit user request.' },
  globalProfile: { lyrics_guidance: 'Natural melodic phrasing.' },
  productionProfile: { promptText: 'Warm organic percussion and deep bass.' },
  vocalProfile: { promptText: 'Intimate lead and restrained responses.' },
  sectionArrangementProfile: { promptText: 'Short vocal motifs.' },
  selectedInstruments: 'Hand percussion'
};

test('Stage287 replaces only the lyrics prompt and leaves other task envelopes intact', () => {
  const c = context();
  assert.equal(typeof c.makeLyricsPrompt, 'function');
  assert.match(c.buildGeminiInstructionEnvelope('style', sample, 'x'), /^LEGACY:style:x$/);
  assert.match(c.buildGeminiInstructionEnvelope('lyrics', sample, 'BASE'), /MELODYDNA — SINGLE LYRICS REQUEST/);
});

test('explicit brief wins over automatic seed and selected DNA stays authoritative', () => {
  const p = context().makeLyricsPrompt(sample);
  assert.match(p, /Yıllar sonra kardeşiyle barışmak isteyen bir kadın/);
  assert.doesNotMatch(p, /This must not replace the explicit user request/);
  assert.match(p, /Organic Afro House/);
  assert.match(p, /primary Music DNA/);
});

test('natural Turkish is checked at phrase level and meaning outranks rhyme', () => {
  const p = context().makeLyricsPrompt(sample);
  for (const x of ['natural word order', 'suffixes and case', 'idiomatic collocations', 'spoken plausibility']) assert.ok(p.includes(x), x);
  assert.match(p, /Meaning and natural speech always outrank rhyme/);
});

test('human story is invited but not forced; no formulaic plot or random details', () => {
  const p = context().makeLyricsPrompt(sample);
  assert.match(p, /Add a protagonist, plot or dramatic twist only when the idea calls for one/);
  assert.match(p, /do not decorate a generic theme with random objects/);
  assert.match(p, /Do not force one universal verse\/chorus plot structure/);
});

test('hook, repetition and section progression have concrete purposes', () => {
  const p = context().makeLyricsPrompt(sample);
  assert.match(p, /central thought, phrase or vocal motif/);
  assert.match(p, /Repetition must deepen, shift or reinforce meaning/);
  assert.match(p, /Later sections should add a new detail, consequence or perspective/);
});

test('genre guidance is compact and profile-specific without changing production DNA', () => {
  const c = context();
  const afro = c.MelodyDNAStage287.genreWritingLens('Organic Afro House');
  const drill = c.MelodyDNAStage287.genreWritingLens('Modern Trap / Drill');
  const folk = c.MelodyDNAStage287.genreWritingLens('Turkish Folk');
  assert.match(afro, /vocal motif/);
  assert.match(drill, /natural speech rhythm/);
  assert.match(folk, /selected tradition/);
  assert.match(c.makeLyricsPrompt(sample), /meaningful variation/);
});

test('prompt remains compact while retaining production and vocal context', () => {
  const p = context().makeLyricsPrompt(sample);
  assert.ok(p.length < 7000, 'prompt length=' + p.length);
  assert.match(p, /Warm organic percussion and deep bass/);
  assert.match(p, /Intimate lead and restrained responses/);
});

test('no score gate, extra planner, extra API request or full-song auto rewrite is introduced', () => {
  const p = context().makeLyricsPrompt(sample);
  assert.match(p, /Do not score or block the first draft/);
  assert.match(p, /make another API request, or automatically rewrite the entire song/);
});

test('all Android runtime HTML mirrors load Stage287 after app.js and not Stage286', () => {
  const htmls = [
    'index.html', 'www/index.html',
    'android-wrapper/app/src/main/assets/index.html',
    'android-wrapper/app/src/main/assets/www/index.html',
    'android-wrapper/app/src/main/assets-runtime/www/index.html'
  ];
  for (const rel of htmls) {
    const html = fs.readFileSync(path.join(root, rel), 'utf8');
    assert.ok(html.indexOf('src="app.js" defer') < html.indexOf('src="stage287-compact-human-songwriting.js" defer'), rel);
    assert.ok(html.includes('stage287-compact-human-songwriting.js'), rel);
    assert.ok(!html.includes('src="stage286-human-songwriting-core.js" defer'), rel);
  }
});

test('Stage287 leaves backend routing and inherited multilingual standard intact', () => {
  for (const rel of ['backend/server.js', 'server.js']) {
    const s = fs.readFileSync(path.join(root, rel), 'utf8');
    assert.ok(s.includes('STAGE160 MULTILINGUAL SONGWRITING STANDARD'), rel);
    assert.match(s, /task === 'style'/);
    assert.match(s, /task === 'command'/);
    assert.match(s, /task === 'lyrics-audit'/);
    assert.match(s, /task === 'story-plan'/);
    assert.ok(!s.includes("compact human-first songwriter"), rel);
  }
});
