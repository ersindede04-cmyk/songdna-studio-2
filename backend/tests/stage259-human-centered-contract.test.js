'use strict';

const assert = require('node:assert/strict');
const { HUMAN_CENTRED_LYRIC_STANDARD } = require('../human-centered-lyrics-standard');

assert.equal(typeof HUMAN_CENTRED_LYRIC_STANDARD, 'string');
assert.ok(HUMAN_CENTRED_LYRIC_STANDARD.length > 1500);

const requiredRules = [
  'broad popular-music audience',
  'human feeling',
  'incidental details only',
  'Verse 2 adds a new fact',
  'Compose directly in the requested language',
  'selected Music DNA remains the primary musical identity',
  'two-output contract (Suno Styles + Lyrics)',
  'do not block initial lyrics',
  'Avoid repeating recent scene families'
];

for (const rule of requiredRules) {
  assert.ok(
    HUMAN_CENTRED_LYRIC_STANDARD.toLowerCase().includes(rule.toLowerCase()),
    `Missing Stage259 songwriting rule: ${rule}`
  );
}

console.log('Stage259 human-centred lyric contract: PASS');
console.log('Note: this test validates the reusable prompt contract only; it does not prove server.js runtime integration.');
