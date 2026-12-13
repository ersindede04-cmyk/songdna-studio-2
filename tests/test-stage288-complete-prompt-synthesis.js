'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');

function createRuntime() {
  const calls = [];
  const context = vm.createContext({
    buildStage279HybridLyricWritingGuidance: () => { calls.push('Stage279'); throw new Error('must not be called'); },
    buildStage283HybridGenreGuidance: () => { calls.push('Stage283'); throw new Error('must not be called'); },
    buildStage285BestGenreGuidance: () => { calls.push('Stage285'); throw new Error('must not be called'); }
  });
  vm.runInContext(source, context);
  return { context, calls };
}

test('active Stage288 hook is a compact core plus at most one primary-DNA lens', () => {
  const { context, calls } = createRuntime();
  const p = context.buildStage285BestGenreGuidance({ primaryMusicDna: 'Modern Trap / Drill' }, true);
  assert.match(p, /COMPACT SONGWRITING CORE/);
  assert.match(p, /direct, conversational phrasing/);
  assert.equal((p.match(/PRIMARY MUSIC DNA —/g) || []).length, 1);
  assert.deepEqual(calls, []);
});

test('all key profile families are routed without invoking historical stacked builders', () => {
  const { context, calls } = createRuntime();
  const profiles = [
    'Organic Afro House', 'Amapiano', 'Modern Trap / Drill', 'Melodic Trap',
    'Turkish Arabesk Rap', 'Boom Bap / Soul Hip-Hop', 'Melodic Rap',
    'Turkish Pop', 'Turkish Makam', 'Aegean Zeybek', 'Turkish Folk Music',
    'Bollywood Cinematic', 'Jamaican Dancehall', 'Detroit Techno',
    'Anatolian Rock', 'Ghanaian Highlife', 'Korean Pansori'
  ];
  for (const dna of profiles) {
    const p = context.buildStage288CompletePromptSynthesis({ primaryMusicDna: dna }, false);
    assert.match(p, /COMPACT SONGWRITING CORE/, dna);
  }
  assert.deepEqual(calls, []);
});

test('primary DNA is preserved over secondary style tags and manual/automatic modes', () => {
  const { context } = createRuntime();
  for (const automatic of [false, true]) {
    const p = context.buildStage288CompletePromptSynthesis({
      primaryMusicDna: 'Turkish Pop', style: 'Modern Trap / Drill'
    }, automatic);
    assert.match(p, /accessible melodic phrasing/);
    assert.doesNotMatch(p, /direct, conversational phrasing/);
  }
});

test('unknown and fused profiles receive no guessed register, while the universal core remains', () => {
  const { context } = createRuntime();
  for (const c of [
    { primaryMusicDna: 'Unknown Experimental' },
    { primaryMusicDna: 'Turkish Pop', fusion: 'Turkish Pop + Drill' }
  ]) {
    const p = context.buildStage288CompletePromptSynthesis(c, false);
    assert.match(p, /COMPACT SONGWRITING CORE/);
    assert.doesNotMatch(p, /PRIMARY MUSIC DNA —/);
  }
});

test('the existing production app still calls the established hook on both lyric paths', () => {
  const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
  assert.match(app, /buildStage285BestGenreGuidance\(currentContext,true\)/);
  assert.match(app, /buildStage285BestGenreGuidance\(currentContext,false\)/);
  assert.match(app, /postGemini\('\/api\/lyrics',prompt\)/);
  assert.doesNotMatch(source, /postGemini|fetch\s*\(|\/api\//);
});

test('Stage287 and Stage288 scripts still load in order across all five HTML mirrors', () => {
  const htmls = [
    'index.html', 'www/index.html',
    'android-wrapper/app/src/main/assets/index.html',
    'android-wrapper/app/src/main/assets/www/index.html',
    'android-wrapper/app/src/main/assets-runtime/www/index.html'
  ];
  for (const rel of htmls) {
    const html = fs.readFileSync(path.join(root, rel), 'utf8');
    const appTag = html.indexOf('src="app.js" defer');
    const stage287Tag = html.indexOf('src="stage287-compact-human-songwriting.js" defer');
    const stage288Tag = html.indexOf('src="stage288-complete-prompt-synthesis.js" defer');
    assert.ok(appTag >= 0 && stage287Tag > appTag && stage288Tag > stage287Tag, rel);
  }
  const gradle = fs.readFileSync(path.join(root, 'android-wrapper/app/build.gradle.kts'), 'utf8');
  assert.match(gradle, /applicationId\s*=\s*"com\.songdna\.studio"/);
});
