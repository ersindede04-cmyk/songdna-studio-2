'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const catalog = require('./story-catalog.json');
const {
  selectStoryBlueprint,
  scoreStorySimilarity,
  buildRecentNarrativeGuidance,
  assertCatalog
} = require('./selector');

test('catalog contains a broad set of distinct story families', () => {
  assertCatalog(catalog);
  assert.ok(catalog.families.length >= 16);
  assert.ok(catalog.families.every(f => f.seeds.length >= 4));
});

test('same seed produces reproducible selection for deterministic tests', () => {
  const a = selectStoryBlueprint({ catalog, seed: 12345 });
  const b = selectStoryBlueprint({ catalog, seed: 12345 });
  assert.deepEqual(a, b);
});

test('explicit user topic is preserved and never replaced by random topic', () => {
  const result = selectStoryBlueprint({
    catalog, seed: 42, explicitTopic: 'Bir kardeşin yıllar sonra ablasıyla barışması'
  });
  assert.equal(result.source, 'user');
  assert.equal(result.explicitTopic, 'Bir kardeşin yıllar sonra ablasıyla barışması');
  assert.equal(result.family, undefined);
});

test('selected blueprint has causal ingredients and a valid setting', () => {
  const result = selectStoryBlueprint({ catalog, seed: 9876 });
  assert.ok(result.family.id);
  assert.ok(result.seed.premise.length > 30);
  assert.ok(result.event);
  assert.ok(result.setting);
  assert.ok(result.conflict);
  assert.ok(result.emotion);
  assert.ok(result.narrativeAngle);
  assert.equal(result.instructions.objectIsOptional, true);
});

test('an object anchor is optional rather than mandatory', () => {
  const results = Array.from({ length: 80 }, (_, i) =>
    selectStoryBlueprint({ catalog, seed: i + 1 })
  );
  assert.ok(results.some(x => x.optionalAnchor === null));
  assert.ok(results.some(x => x.optionalAnchor !== null));
});

test('recent semantic dimensions are surfaced in similarity scoring', () => {
  const candidate = { diversity: {
    familyId: 'journey_discovery',
    eventId: 'journey_ferry_detour',
    settingId: 'ferry_terminal',
    anchorFamily: null
  }};
  const prior = [{ diversity: {
    familyId: 'journey_discovery',
    eventId: 'journey_ferry_detour',
    settingId: 'ferry_terminal',
    anchorFamily: null
  }}];
  const result = scoreStorySimilarity(candidate, prior);
  assert.ok(result.score >= 0.8);
  assert.ok(result.reasons.includes('eventId'));
});

test('recent guidance is concise and records multiple independent dimensions', () => {
  const guidance = buildRecentNarrativeGuidance([{ diversity: {
    familyId: 'family_bonds',
    eventId: 'family_sibling_dispute',
    settingId: 'family_workshop',
    anchorFamily: 'craft_work'
  }}]);
  assert.match(guidance, /family=family_bonds/);
  assert.match(guidance, /story_seed=family_sibling_dispute/);
  assert.match(guidance, /setting=family_workshop/);
  assert.match(guidance, /anchor_family=craft_work/);
});



test('nested and flat history records produce identical cooldown decisions', () => {
  const nested = [
    { diversity: { familyId: 'love_relationships', eventId: 'love_reunion', settingId: 'rainy_window', anchorFamily: 'paper' } },
    { diversity: { familyId: 'family_bonds', eventId: 'family_sibling_dispute', settingId: 'family_workshop', anchorFamily: 'craft_work' } }
  ];
  const flat = nested.map(item => item.diversity);
  const fromNested = selectStoryBlueprint({ catalog, history: nested, seed: 2468 });
  const fromFlat = selectStoryBlueprint({ catalog, history: flat, seed: 2468 });
  assert.deepEqual(fromNested, fromFlat);
});
