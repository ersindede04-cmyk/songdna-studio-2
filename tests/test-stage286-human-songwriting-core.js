'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const moduleSource = fs.readFileSync(path.join(root, 'stage286-human-songwriting-core.js'), 'utf8');

function makeContext() {
  const context = vm.createContext({
    buildGeminiInstructionEnvelope: (kind, c, base) => `LEGACY:${kind}:${base}`
  });
  vm.runInContext(moduleSource, context, { filename: 'stage286-human-songwriting-core.js' });
  return context;
}

const sample = {
  dna: 'Turkish Pop', style: 'Modern Turkish Pop', fusion: 'none', bpm: 105,
  energy: 'Medium-high', language: 'Turkish', mainVoice: 'Male lead', back: 'Female backing',
  songTheme: 'A second chance', userStoryRequest: 'Yıllar sonra kardeşiyle barışmak isteyen bir kadının hikâyesi.',
  theme: 'Aile içinde barışma', localWords: 'kapının anahtarı', notes: 'Mutlu son olsun.',
  storyDiversityGuidance: 'Son üretimlerde yağmur ve gece sokakları tekrarlandı; bunları otomatik seçme.',
  autoStorySeed: { storyBrief: 'An unrelated automatic seed must not override user request.' },
  globalProfile: { lyrics_guidance: 'Keep language and subject user-led.', arrangement_guidance: 'Natural melodic phrasing.' },
  productionProfile: { promptText: 'Modern pop production context.' },
  vocalProfile: { promptText: 'Clear lead vocal with restrained backing.' },
  profileSnapshot: { id: 'snapshot-286' },
  exclude: 'No trap elements'
};

test('Stage286 overrides the legacy prompt builder only for lyrics', () => {
  const c = makeContext();
  assert.equal(typeof c.makeLyricsPrompt, 'function');
  assert.match(c.buildGeminiInstructionEnvelope('style', sample, 'x'), /^LEGACY:style:x$/);
  assert.match(c.buildGeminiInstructionEnvelope('lyrics', sample, 'BASE'), /MELODYDNA STAGE286/);
});

test('character method prioritizes human motive and does not force a protagonist into every form', () => {
  const p = makeContext().makeLyricsPrompt(sample);
  assert.match(p, /believable want, pressure or fear/);
  assert.match(p, /Some songs need no plot protagonist/);
  assert.match(p, /Do not invent a named character, job/);
});

test('Turkish naturalness is phrase-level and meaning outranks rhyme', () => {
  const p = makeContext().makeLyricsPrompt(sample);
  for (const term of ['case, possessive and person suffixes', 'verb–object compatibility', 'idiomatic collocations', 'real speaker would naturally say']) assert.ok(p.includes(term), term);
  assert.match(p, /If rhyme damages meaning or natural speech, change or drop the rhyme/);
});

test('originality avoids repetition without banning legitimate imagery', () => {
  const p = makeContext().makeLyricsPrompt(sample);
  assert.match(p, /Use recentStoryAvoidance only to steer away from repeated motifs/);
  assert.match(p, /Any such image remains allowed when the actual story earns it/);
  assert.match(p, /central hook belong to this song and speaker/);
});

test('user brief and primary DNA remain authoritative; no extra planning or scoring layer', () => {
  const p = makeContext().makeLyricsPrompt(sample);
  assert.match(p, /userStoryRequest/);
  assert.match(p, /primaryMusicDNA/);
  assert.match(p, /Do not add a score, gate, extra API task or automatic full-song rewrite/);
  assert.doesNotMatch(p, /quality score|9\/10|score threshold/i);
});

test('runtime HTML mirrors load the compact core after app.js', () => {
  const htmls = ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
  for (const rel of htmls) {
    const html = fs.readFileSync(path.join(root, rel), 'utf8');
    assert.ok(html.indexOf('src="app.js" defer') < html.indexOf('src="stage286-human-songwriting-core.js" defer'), rel);
    assert.ok(html.includes('stage286-human-songwriting-core.js'), rel);
  }
});

test('Gemini server uses compact lyrics system instructions and explicit output budgets', () => {
  for (const rel of ['backend/server.js','server.js']) {
    const s = fs.readFileSync(path.join(root, rel), 'utf8');
    assert.match(s, /if \(task === 'lyrics'\) \{\s*systemText = `You are MelodiDNA's professional multilingual songwriter/);
    assert.match(s, /task === 'lyrics' \? \{ maxOutputTokens: 8192 \}/);
    assert.match(s, /task === 'style' \? \{ maxOutputTokens: 512 \}/);
  }
});
