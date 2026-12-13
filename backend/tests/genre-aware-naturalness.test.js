'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { buildGenreAwareNaturalnessGuidance, classifyProfile } = require('../genre-aware-naturalness');

test('natural language standard maps Organic Afro House to rhythmic, breathable phrasing', () => {
  const result = buildGenreAwareNaturalnessGuidance({ musicDna: 'Organic Afro House' });
  assert.match(result, /flowing, breathable, rhythmically clear phrases/);
  assert.match(result, /meaningful, memorable repetition/);
});

test('Modern Trap / Drill stays direct and does not force literary ornament', () => {
  const result = buildGenreAwareNaturalnessGuidance({ musicDna: 'Modern Trap / Drill' });
  assert.match(result, /direct, contemporary, grounded/);
  assert.match(result, /do not add literary ornament/);
});

test('melodic profiles retain permission for poetic imagery', () => {
  const result = buildGenreAwareNaturalnessGuidance({ musicDna: 'Turkish Pop' });
  assert.match(result, /poetic imagery, metaphor/);
  assert.match(result, /do not decorate every line/);
});

test('Melodic Rap balances conversational phrasing and selective imagery', () => {
  const result = buildGenreAwareNaturalnessGuidance({ musicDna: 'Melodic Rap' });
  assert.match(result, /conversational, believable phrasing/);
  assert.match(result, /selective melodic imagery/);
});

test('Melodic Trap uses the melodic-rap register rather than the Modern Trap register', () => {
  const result = buildGenreAwareNaturalnessGuidance({ musicDna: 'Melodic Trap' });
  assert.match(result, /conversational, believable phrasing/);
  assert.doesNotMatch(result, /do not add literary ornament/);
});

test('Boom Bap favors grounded storytelling', () => {
  const result = buildGenreAwareNaturalnessGuidance({ musicDna: 'Boom Bap / Soul Hip-Hop' });
  assert.match(result, /grounded storytelling/);
});

test('unknown profiles preserve the existing prompt unchanged', () => {
  assert.equal(buildGenreAwareNaturalnessGuidance({ musicDna: 'Unlisted Experimental Style' }), '');
  assert.equal(classifyProfile('Unlisted Experimental Style'), null);
});

test('fusion and conflicting profile signals do not receive a generic override', () => {
  assert.equal(buildGenreAwareNaturalnessGuidance({ musicDna: 'Turkish Pop', fusion: 'Turkish Pop + Drill' }), '');
  assert.equal(buildGenreAwareNaturalnessGuidance({ musicDna: 'Turkish Pop', musicStyle: 'Modern Trap' }), '');
  assert.equal(buildGenreAwareNaturalnessGuidance({ musicDna: 'Melodic Trap', musicStyle: 'Modern Trap / Drill' }), '');
});

test('missing or invalid selections return no guidance', () => {
  assert.equal(buildGenreAwareNaturalnessGuidance(), '');
  assert.equal(buildGenreAwareNaturalnessGuidance(null), '');
  assert.equal(buildGenreAwareNaturalnessGuidance({}), '');
});
