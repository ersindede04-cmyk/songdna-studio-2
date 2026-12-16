'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const memory = new Map();
global.localStorage = {
  getItem: key => memory.has(key) ? memory.get(key) : null,
  setItem: (key, value) => memory.set(key, String(value)),
  removeItem: key => memory.delete(key)
};
const engine = require('../stage315-editorial-story-engine.js');
require('../stage288-complete-prompt-synthesis.js');

test.beforeEach(() => {
  memory.clear();
  engine.reset();
});

test('one automatic 32-song cycle alternates 16 love and 16 non-love songs', () => {
  const sequence = [];
  const areas = { love: new Set(), nonLove: new Set() };

  for (let index = 0; index < 32; index++) {
    const selection = engine.prepare({});
    const expected = index % 2 === 0 ? 'love' : 'nonLove';

    assert.equal(selection.category, expected, 'wrong theme at song ' + (index + 1));
    assert.equal(selection.custom, false);
    assert.equal(selection.themeType, expected === 'love' ? 'love' : 'non-love');
    assert.ok(selection.areaId, 'missing story area at song ' + (index + 1));
    assert.ok(!areas[expected].has(selection.areaId),
      'story territory repeated inside the 16-song ' + expected + ' group: ' + selection.areaId);

    areas[expected].add(selection.areaId);
    sequence.push(selection.category);
    assert.equal(engine.commit({
      selection,
      title: 'Cycle test ' + (index + 1),
      lyrics: 'Non-empty test lyric ' + (index + 1)
    }), true);
  }

  assert.equal(sequence.length, 32);
  assert.equal(sequence.filter(x => x === 'love').length, 16);
  assert.equal(sequence.filter(x => x === 'nonLove').length, 16);
  assert.equal(areas.love.size, 16);
  assert.equal(areas.nonLove.size, 16);
  assert.equal(engine.prepare({}).category, 'love',
    'the next automatic cycle position must continue with love after song 32');
});

test('the 32-song theme sequence is alternating, not two consecutive blocks', () => {
  const sequence = [];
  for (let index = 0; index < 32; index++) {
    const selection = engine.prepare({});
    sequence.push(selection.category);
    assert.equal(engine.commit({
      selection,
      title: 'Alternation test ' + (index + 1),
      lyrics: 'Delivered test lyric ' + (index + 1)
    }), true);
  }

  for (let index = 0; index < sequence.length; index++) {
    assert.equal(sequence[index], index % 2 === 0 ? 'love' : 'nonLove');
  }
});

test('Stage331 story cues reach the existing Lyrics prompt for both theme categories', () => {
  for (const category of ['love', 'nonLove']) {
    const selection = engine.prepare({ explicitCategory: category });
    const prompt = global.buildStage288CompletePromptSynthesis({
      language: 'Turkish',
      dna: 'Emotional Trap, Melodic Rap, Cloud Rap',
      primaryMusicDna: 'Emotional Trap, Melodic Rap, Cloud Rap',
      userStoryRequest: '',
      editorialStory: selection,
      storyDiversityGuidance: 'recent confirmed story memory'
    }, true);

    for (const key of ['event', 'relation', 'conflict', 'choice', 'pov', 'ending']) {
      const cue = String(selection.axes[key] || '').trim().split(/\\s+/).slice(0, 6).join(' ');
      assert.ok(cue, category + ' selection is missing ' + key);
      assert.ok(prompt.includes(cue),
        category + ' ' + key + ' cue did not reach the active Lyrics prompt: ' + cue);
    }

    assert.ok(prompt.includes(selection.storyBlueprint.premise),
      category + ' dominant story premise was not preserved');
    assert.match(prompt, /DOMINANT STORY SEED/);
    assert.match(prompt, /optional and subordinate to the premise/);
    assert.match(prompt, /ignore mismatches/);
  }
});

test('explicit user story remains authoritative and is not replaced by automatic loop cues', () => {
  const request = 'İki kardeş annelerinin bakımını paylaşmakta anlaşmazlık yaşıyor.';
  const selection = engine.prepare({ userRequest: request });

  assert.equal(selection.custom, true);
  assert.match(selection.writerBrief, /USER STORY OVERRIDE/);
  assert.doesNotMatch(selection.writerBrief, /OPTIONAL STORY LOOP/);
});
