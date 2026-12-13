'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');

const source = fs.readFileSync(
  path.resolve(__dirname, '../../stage288-complete-prompt-synthesis.js'),
  'utf8'
);
function load() {
  const runtime = vm.createContext({
    buildStage279HybridLyricWritingGuidance: () => { throw new Error('legacy prompt stack must not run'); },
    buildStage283HybridGenreGuidance: () => { throw new Error('legacy prompt stack must not run'); },
    buildStage285BestGenreGuidance: () => { throw new Error('legacy prompt stack must not run'); }
  });
  vm.runInContext(source, runtime);
  return runtime;
}

test('one short universal core preserves natural language, meaning, story, hook and singability', () => {
  const r = load();
  const prompt = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Modern Trap' }, false);
  assert.match(prompt, /idiomatic, believable language with clear meaning/);
  assert.match(prompt, /selected primary Music DNA shape register/);
  assert.match(prompt, /central hook specific and memorable/);
  assert.match(prompt, /Meaning and natural speech come before rhyme/);
  assert.match(prompt, /change only what genuinely needs fixing/);
});

test('Modern Trap / Drill uses direct contemporary phrasing without forced literary ornament', () => {
  const r = load();
  const p = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Modern Trap / Drill' }, false);
  assert.match(p, /direct, conversational phrasing and sharp rhythmic emphasis/);
  assert.match(p, /do not force ornate metaphors, bravado or punchlines/);
});

test('Melodic Trap / Emotional Trap retains selective melodic imagery and conversational verses', () => {
  const r = load();
  for (const dna of ['Melodic Trap', 'Emotional Trap', 'Cloud Rap']) {
    const p = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: dna }, false);
    assert.match(p, /verses conversational and rhythmically shaped/);
    assert.match(p, /selective melodic imagery/);
  }
});

test('expressive Pop and Arabesk profiles allow natural artistic language without ornament on every line', () => {
  const r = load();
  for (const dna of ['Turkish Pop', 'Melodic Pop', 'Turkish Slow', 'Turkish Emotional Pop', 'Arabesk', 'Traditional Turkish Arabesk', 'Traditional Turkish Fantazi Music']) {
    const p = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: dna }, false);
    assert.match(p, /[Ii]magery and metaphor are welcome|emotionally direct, expressive, melodic language/);
  }
});

test('Organic Afro, Amapiano and electronic dance each keep their own groove-led vocal approach', () => {
  const r = load();
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Organic Afro' }, false), /short, breathable, groove-led phrases/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Amapiano – Log Drum Groove' }, false), /leaves space for the log-drum groove/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Detroit Techno' }, false), /groove and repetition shape concise vocal motifs/);
});

test('Boom Bap, Melodic Rap and Arabesk Rap retain distinct writing identities', () => {
  const r = load();
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Boom Bap / Soul Hip-Hop' }, false), /grounded observations, lived detail/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Melodic Rap' }, false), /individual conversational voice/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Turkish Arabesk Rap' }, false), /emotional expression direct and melodic/);
});

test('Turkish traditional, Turkish classical and wider traditional profiles are not collapsed into pop or trap', () => {
  const r = load();
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Aegean Zeybek – Regional Folk Character' }, false), /regional identity and natural oral phrasing/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Turkish Makam – Vocal Ornamentation' }, false), /specified makam, usûl/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Korean Pansori' }, false), /selected tradition’s documented language/);
});

test('Rock, Dancehall, Indian and regional popular styles receive their own concise lenses', () => {
  const r = load();
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Anatolian Rock' }, false), /distinct, direct voice/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Jamaican Dancehall / Reggae Groove' }, false), /syncopated conversational phrasing/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Bollywood Cinematic' }, false), /Indian film\/pop idiom/);
  assert.match(r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Ghanaian Highlife' }, false), /selected regional groove/);
});

test('the primary DNA controls the lens; secondary tags do not replace it', () => {
  const r = load();
  const p = r.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Turkish Pop',
    style: 'Modern Trap / Drill',
    secondaryStyles: ['Boom Bap']
  }, false);
  assert.match(p, /accessible melodic phrasing/);
  assert.doesNotMatch(p, /direct, conversational phrasing/);
});

test('unknown and explicitly fused profiles keep the compact core without a guessed genre lens', () => {
  const r = load();
  const unknown = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Unlisted Experimental Sound' }, false);
  assert.match(unknown, /MELODYDNA — COMPACT SONGWRITING CORE/);
  assert.doesNotMatch(unknown, /PRIMARY MUSIC DNA —/);
  const fused = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Turkish Pop', fusion: 'Turkish Pop + Drill' }, false);
  assert.doesNotMatch(fused, /PRIMARY MUSIC DNA —/);
});

test('active prompt contains one core and at most one genre lens, not the old stacked stage layers', () => {
  const r = load();
  const p = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Organic Afro House' }, true);
  assert.equal((p.match(/MELODYDNA — COMPACT SONGWRITING CORE/g) || []).length, 1);
  assert.equal((p.match(/PRIMARY MUSIC DNA —/g) || []).length, 1);
  for (const old of ['STAGE278', 'STAGE279', 'STAGE281', 'STAGE282', 'STAGE283', 'STAGE285', 'STAGE290']) {
    assert.doesNotMatch(p, new RegExp(old));
  }
});

test('the new prompt composer does not call Gemini, add endpoints or change the request flow', () => {
  const r = load();
  for (const automatic of [false, true]) {
    const p = r.buildStage288CompletePromptSynthesis({ primaryMusicDna: 'Melodic Trap' }, automatic);
    assert.match(p, /MELODYDNA — COMPACT SONGWRITING CORE/);
  }
  assert.doesNotMatch(source, /fetch\s*\(|postGemini|\/api\//);
});
