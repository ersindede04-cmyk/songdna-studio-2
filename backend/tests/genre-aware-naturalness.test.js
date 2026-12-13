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

function loadRuntime(stubs = {}) {
  const runtime = vm.createContext({
    buildStage279HybridLyricWritingGuidance: stubs.stage279 || (() => 'STAGE279_CORE'),
    buildStage278LyricWritingGuidance: stubs.stage278 || (() => 'STAGE278_CORE'),
    buildStage283HybridGenreGuidance: stubs.stage283 || (() => 'STAGE283_PROFILE'),
    buildStage285BestGenreGuidance: stubs.stage285 || (() => 'STAGE285_PROFILE')
  });
  vm.runInContext(source, runtime);
  return runtime;
}

test('Organic Afro House receives flowing, breathable and rhythmically clear phrasing', () => {
  const runtime = loadRuntime();
  const result = runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Organic Afro House'
  });
  assert.match(result, /flowing, breathable, rhythmically clear phrases/);
  assert.match(result, /meaningful, memorable repetition/);
});

test('Modern Trap / Drill stays direct and does not force literary ornament', () => {
  const runtime = loadRuntime();
  const result = runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Modern Trap / Drill'
  });
  assert.match(result, /direct, contemporary, grounded/);
  assert.match(result, /do not add literary ornament/);
});

test('Melodic Trap balances conversational phrasing with selective melodic imagery', () => {
  const runtime = loadRuntime();
  const result = runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Melodic Trap'
  });
  assert.match(result, /conversational, believable phrasing/);
  assert.match(result, /selective melodic imagery/);
  assert.doesNotMatch(result, /do not add literary ornament/);
});

test('Melodic Trap keeps its melodic register even when Drill is named as a secondary descriptor', () => {
  const runtime = loadRuntime();
  const result = runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Melodic Trap / Drill'
  });
  assert.match(result, /conversational, believable phrasing/);
  assert.match(result, /selective melodic imagery/);
  assert.doesNotMatch(result, /do not add literary ornament/);
});

test('expressive melodic and Turkish classical profiles permit natural poetic imagery', () => {
  const runtime = loadRuntime();
  for (const primaryMusicDna of ['Turkish Pop', 'Arabesk', 'Fantezi', 'Turkish Classical Art Music']) {
    const result = runtime.buildStage290GenreAwareNaturalnessGuidance({ primaryMusicDna });
    assert.match(result, /poetic imagery, metaphor/, primaryMusicDna);
    assert.match(result, /do not decorate every line/, primaryMusicDna);
  }
});

test('Melodic Rap and Emotional Trap balance conversational language and imagery', () => {
  const runtime = loadRuntime();
  for (const primaryMusicDna of ['Melodic Rap', 'Emotional Trap', 'Cloud Rap']) {
    const result = runtime.buildStage290GenreAwareNaturalnessGuidance({ primaryMusicDna });
    assert.match(result, /conversational, believable phrasing/, primaryMusicDna);
    assert.match(result, /selective melodic imagery/, primaryMusicDna);
  }
});

test('Boom Bap / Soul Hip-Hop favors grounded storytelling', () => {
  const runtime = loadRuntime();
  const result = runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Boom Bap / Soul Hip-Hop'
  });
  assert.match(result, /grounded storytelling/);
});

test('unknown and traditional profiles without a verified register keep the existing prompt unchanged', () => {
  const runtime = loadRuntime();
  assert.equal(runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Unlisted Experimental Style'
  }), '');
  assert.equal(runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Zeybek / THM'
  }), '');
  assert.equal(runtime.classifyStage290GenreProfile('Unlisted Experimental Style'), null);
});

test('named fusions and conflicting secondary profile signals receive no generic override', () => {
  const runtime = loadRuntime();
  assert.equal(runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Turkish Pop', fusion: 'Turkish Pop + Drill'
  }), '');
  assert.equal(runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Turkish Pop', style: 'Modern Trap / Drill'
  }), '');
  assert.equal(runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Melodic Trap', style: 'Modern Trap / Drill'
  }), '');
});

test('an unknown primary DNA is never overridden by a recognized secondary style', () => {
  const runtime = loadRuntime();
  assert.equal(runtime.buildStage290GenreAwareNaturalnessGuidance({
    primaryMusicDna: 'Zeybek / THM', style: 'Organic Afro House'
  }), '');
});

test('Stage290 appends one short register instruction after the unchanged historical prompt sections', () => {
  const runtime = loadRuntime();
  const prompt = runtime.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Organic Afro House',
    style: 'Organic Afro House'
  }, false);
  assert.equal(prompt, [
    'STAGE279_CORE',
    'STAGE283_PROFILE',
    'STAGE285_PROFILE',
    'STAGE290 — GENRE-AWARE NATURALNESS\n' +
      runtime.buildStage290GenreAwareNaturalnessGuidance({ primaryMusicDna: 'Organic Afro House' })
  ].join('\n\n'));
});

test('unknown profiles add no Stage290 section and preserve the Stage288 prompt exactly', () => {
  const runtime = loadRuntime();
  const prompt = runtime.buildStage288CompletePromptSynthesis({
    primaryMusicDna: 'Zeybek / THM',
    style: 'Zeybek / THM'
  }, false);
  assert.equal(prompt, 'STAGE279_CORE\n\nSTAGE283_PROFILE\n\nSTAGE285_PROFILE');
});

test('manual and automatic modes retain one prompt composition and do not introduce network calls', () => {
  const runtime = loadRuntime();
  for (const automatic of [false, true]) {
    const prompt = runtime.buildStage288CompletePromptSynthesis({
      primaryMusicDna: 'Emotional Trap',
      style: 'Cloud Rap'
    }, automatic);
    assert.match(prompt, /STAGE290 — GENRE-AWARE NATURALNESS/);
  }
  assert.doesNotMatch(source, /fetch\s*\(|postGemini|\/api\//);
});
