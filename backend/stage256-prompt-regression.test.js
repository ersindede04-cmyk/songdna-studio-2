const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const source = fs.readFileSync(path.join(__dirname, 'server.js'), 'utf8');

test('Stage256 refined lyric standard is wired into the lyric generation system prompt', () => {
  assert.match(source, /STAGE256 HUMAN STORY & REFINED LYRIC STANDARD/);
  assert.match(source, /Rhyme is subordinate to meaning, idiom, grammar and singability/);
  assert.match(source, /The chorus must crystallize the central human truth/);
});

test('Stage256 story brief prompt enforces credible causality and refined diction', () => {
  assert.match(source, /Prefer refined, precise and memorable diction/);
  assert.match(source, /credible human cause-and-effect chain/);
});

test('advisory story audit remains non-blocking and lyrics are not silently rewritten', () => {
  assert.match(source, /conservative lyric meaning and genre-coherence auditor/);
  assert.match(source, /you do not rewrite them/);
});
