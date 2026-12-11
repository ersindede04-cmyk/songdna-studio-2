'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const { buildSystemInstruction } = require('../quality-prompts');

test('Stage260 human-centred standard is included in lyrics generation', () => {
  const prompt = buildSystemInstruction('lyrics');
  const required = [
    'broad popular-music audience',
    'Do not default to a profession',
    'incidental details',
    'small lived moment',
    'Verse 2 must add a new fact',
    'one emotional truth',
    'human consequence',
    'selected primary Music DNA',
    'Preserve every explicit user-provided fact'
  ];

  for (const rule of required) {
    assert.ok(prompt.includes(rule), `Missing human-centred lyric rule: ${rule}`);
  }
});

test('Stage260 lyric rules do not leak into style, audit, command, or story-plan tasks', () => {
  for (const task of ['style', 'lyrics-audit', 'command', 'story-plan']) {
    const prompt = buildSystemInstruction(task);
    assert.ok(!prompt.includes('broad popular-music audience'), `Lyrics-only rule leaked into ${task}`);
  }
});

test('lyrics generation remains one system-instruction build and preserves existing lyric contract', () => {
  const prompt = buildSystemInstruction('lyrics');
  assert.ok(prompt.includes('Return only the requested Lyrics payload'));
  assert.ok(prompt.includes('HUMAN_CENTRED') === false);
  assert.ok(prompt.includes('Do not add analysis, scores, explanations, a third output'));
});
