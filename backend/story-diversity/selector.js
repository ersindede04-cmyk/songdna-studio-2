'use strict';

// Stage 251 — deterministic, testable diversity selector.
// This module selects story ingredients only; it does not write or rewrite lyrics.

const DEFAULT_COOLDOWNS = { family: 3, event: 8, setting: 8, anchorFamily: 8 };
const MAX_HISTORY = 100;

function hashSeed(value) {
  let h = 2166136261;
  for (const ch of String(value)) {
    h ^= ch.charCodeAt(0);
    h = Math.imul(h, 16777619);
  }
  return h >>> 0;
}

function makeRandom(seed) {
  let state = (Number.isFinite(seed) ? seed : hashSeed(seed ?? Date.now())) >>> 0;
  return () => {
    state += 0x6D2B79F5;
    let t = state;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function pickWeighted(items, weightOf, random) {
  const valid = items.map(item => ({ item, weight: Math.max(0, Number(weightOf(item)) || 0) }))
    .filter(x => x.weight > 0);
  if (!valid.length) return items[Math.floor(random() * items.length)] ?? null;
  const total = valid.reduce((sum, x) => sum + x.weight, 0);
  let cursor = random() * total;
  for (const entry of valid) {
    cursor -= entry.weight;
    if (cursor <= 0) return entry.item;
  }
  return valid[valid.length - 1].item;
}

function recentCount(history, key, value, cooldown) {
  if (!value) return 0;
  let count = 0;
  for (const item of history.slice(0, cooldown)) {
    const dimensions = item?.diversity || item || {};
    if (dimensions[key] === value) count++;
  }
  return count;
}

function penalty(count, cooldown) {
  if (!count || !cooldown) return 1;
  return Math.max(0.06, 1 / (1 + count * 2.4));
}

function choose(items, history, key, cooldown, random, baseWeight = () => 1) {
  return pickWeighted(items, item => {
    const id = item.id;
    const count = recentCount(history, key, id, cooldown);
    return baseWeight(item) * penalty(count, cooldown);
  }, random);
}

function assertCatalog(catalog) {
  if (!catalog || !Array.isArray(catalog.families) || catalog.families.length < 8) {
    throw new TypeError('Story catalog must contain at least eight theme families.');
  }
  for (const family of catalog.families) {
    if (!family.id || !Array.isArray(family.seeds) || !family.seeds.length) {
      throw new TypeError('Each theme family needs an id and at least one story seed.');
    }
  }
}

function selectStoryBlueprint({ catalog, history = [], seed, productionDomain = 'modern', explicitTopic = '' } = {}) {
  assertCatalog(catalog);
  const random = makeRandom(seed);
  const safeHistory = Array.isArray(history) ? history.slice(0, MAX_HISTORY) : [];
  const cooldowns = { ...DEFAULT_COOLDOWNS, ...(catalog.rules?.softCooldowns || {}) };

  // Explicit user topics are never replaced. The diversity engine only adds optional,
  // non-conflicting story dimensions when the user has not specified them.
  if (String(explicitTopic).trim()) {
    return {
      source: 'user',
      explicitTopic: String(explicitTopic).trim(),
      productionDomain,
      optionalAnchor: null,
      diversity: { familyId: null, eventId: null, settingId: null, anchorFamily: null }
    };
  }

  const family = choose(
    catalog.families,
    safeHistory,
    'familyId',
    cooldowns.family,
    random,
    item => item.weight ?? 1
  );
  const seedItem = choose(family.seeds, safeHistory, 'eventId', cooldowns.event, random);
  const settingId = pickWeighted(
    seedItem.settings.map(id => ({ id })),
    item => penalty(recentCount(safeHistory, 'settingId', item.id, cooldowns.setting), cooldowns.setting),
    random
  ).id;

  const conflict = seedItem.conflicts[Math.floor(random() * seedItem.conflicts.length)];
  const emotion = seedItem.emotions[Math.floor(random() * seedItem.emotions.length)];

  // An object is intentionally optional. When selected, it must belong to the story's
  // action and never be inserted just to decorate a lyric.
  const wantsAnchor = random() < 0.42;
  const availableAnchors = (catalog.optionalAnchors || []).filter(anchor => {
    const count = recentCount(safeHistory, 'anchorFamily', anchor.family, cooldowns.anchorFamily);
    return penalty(count, cooldowns.anchorFamily) > 0.12;
  });
  const anchor = wantsAnchor && availableAnchors.length
    ? pickWeighted(availableAnchors, item => item.weight ?? 1, random)
    : null;

  const narrativeAngles = [
    'first_person_present', 'first_person_retrospective', 'observer_close_third',
    'dialogue_led', 'two_perspectives', 'memory_triggered', 'in_medias_res'
  ];
  const narrativeAngle = narrativeAngles[Math.floor(random() * narrativeAngles.length)];

  return {
    source: 'library',
    productionDomain,
    family: { id: family.id, name: family.name },
    seed: { id: seedItem.id, premise: seedItem.premise },
    event: seedItem.events[Math.floor(random() * seedItem.events.length)],
    setting: settingId,
    conflict,
    emotion,
    narrativeAngle,
    optionalAnchor: anchor ? { id: anchor.id, family: anchor.family } : null,
    diversity: {
      familyId: family.id,
      eventId: seedItem.id,
      settingId,
      anchorFamily: anchor?.family ?? null
    },
    instructions: {
      preserveStoryCausality: true,
      objectIsOptional: true,
      doNotForceClicheProps: true,
      doNotCopySeedWording: true,
      productionDomain
    }
  };
}

function scoreStorySimilarity(candidate, history = []) {
  if (!candidate?.diversity) return { score: 0, reasons: [] };
  const dimensions = ['familyId', 'eventId', 'settingId', 'anchorFamily'];
  const weights = { familyId: 0.15, eventId: 0.4, settingId: 0.25, anchorFamily: 0.2 };
  const recent = history.slice(0, 12);
  let best = 0;
  let reasons = [];
  for (const previous of recent) {
    const old = previous?.diversity || previous || {};
    let score = 0;
    const matched = [];
    for (const dimension of dimensions) {
      const value = candidate.diversity[dimension];
      if (value && old[dimension] === value) {
        score += weights[dimension];
        matched.push(dimension);
      }
    }
    if (score > best) {
      best = score;
      reasons = matched;
    }
  }
  return { score: Number(best.toFixed(3)), reasons };
}

function buildRecentNarrativeGuidance(history = [], limit = 12) {
  return history.slice(0, limit).map(item => {
    const d = item?.diversity || item || {};
    return [
      d.familyId && `family=${d.familyId}`,
      d.eventId && `story_seed=${d.eventId}`,
      d.settingId && `setting=${d.settingId}`,
      d.anchorFamily && `anchor_family=${d.anchorFamily}`
    ].filter(Boolean).join('; ');
  }).filter(Boolean).join('\n');
}

module.exports = {
  selectStoryBlueprint,
  scoreStorySimilarity,
  buildRecentNarrativeGuidance,
  assertCatalog,
  makeRandom
};
