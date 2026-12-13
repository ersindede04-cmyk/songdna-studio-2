'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const source = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');

function createContext() {
  const calls = [];
  const context = vm.createContext({
    buildStage279HybridLyricWritingGuidance: (c, automatic) => { calls.push(['279', c.primaryMusicDna, automatic]); return 'EXACT_STAGE279_STAGE278_CORE'; },
    buildStage278LyricWritingGuidance: () => { calls.push(['278-fallback']); return 'EXACT_STAGE278_CORE'; },
    buildStage283HybridGenreGuidance: (c, automatic) => { calls.push(['283', c.primaryMusicDna, automatic]); return 'EXACT_STAGE283_STAGE281_STAGE282_PROFILE'; },
    buildStage285BestGenreGuidance: (c, automatic) => { calls.push(['285', c.primaryMusicDna, automatic]); return 'EXACT_STAGE285_BEST_EVALUATED_PROFILE'; }
  });
  vm.runInContext(source, context);
  return { context, calls };
}

test('Stage288 concatenates historical prompt outputs verbatim in the intended order', () => {
  const { context, calls } = createContext();
  const c = { primaryMusicDna: 'Organic Afro House' };
  const result = context.buildStage285BestGenreGuidance(c, true);
  assert.equal(result, [
    'EXACT_STAGE279_STAGE278_CORE',
    'EXACT_STAGE283_STAGE281_STAGE282_PROFILE',
    'EXACT_STAGE285_BEST_EVALUATED_PROFILE'
  ].join('\n\n'));
  assert.deepEqual(calls, [
    ['279', 'Organic Afro House', true],
    ['283', 'Organic Afro House', true],
    ['285', 'Organic Afro House', true]
  ]);
});

test('manual and automatic story modes both preserve the same selected primary Music DNA', () => {
  const { context, calls } = createContext();
  for (const automatic of [false, true]) {
    const c = { primaryMusicDna: 'Emotional Trap', style: 'Cloud Rap' };
    const out = context.buildStage288CompletePromptSynthesis(c, automatic);
    assert.match(out, /EXACT_STAGE279_STAGE278_CORE/);
    assert.match(out, /EXACT_STAGE283_STAGE281_STAGE282_PROFILE/);
    assert.match(out, /EXACT_STAGE285_BEST_EVALUATED_PROFILE/);
  }
  assert.equal(calls.length, 6);
  assert.deepEqual(calls.map(x => x[1]), Array(6).fill('Emotional Trap'));
  assert.deepEqual(calls.map(x => x[2]), [false, false, false, true, true, true]);
});

test('Stage278 remains a safe fallback if Stage279 is unavailable', () => {
  const c = vm.createContext({
    buildStage278LyricWritingGuidance: () => 'EXACT_STAGE278_FALLBACK',
    buildStage283HybridGenreGuidance: () => 'STAGE283',
    buildStage285BestGenreGuidance: () => 'STAGE285'
  });
  vm.runInContext(source, c);
  assert.equal(c.buildStage285BestGenreGuidance({}, false), 'EXACT_STAGE278_FALLBACK\n\nSTAGE283\n\nSTAGE285');
});

test('the production generation flow still makes one normal lyrics request and uses the combined profile hook', () => {
  const app = fs.readFileSync(path.join(root, 'app.js'), 'utf8');
  assert.match(app, /buildStage285BestGenreGuidance\(currentContext,true\)/);
  assert.match(app, /buildStage285BestGenreGuidance\(currentContext,false\)/);
  assert.match(app, /postGemini\('\/api\/lyrics',prompt\)/);
  assert.doesNotMatch(source, /postGemini|fetch\s*\(|\/api\//);
});

test('Stage288 loads after Stage287 in every HTML mirror and keeps Android identity', () => {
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
    assert.equal((html.match(/stage288-complete-prompt-synthesis\.js/g) || []).length, 1, rel);
  }
  const gradle = fs.readFileSync(path.join(root, 'android-wrapper/app/build.gradle.kts'), 'utf8');
  assert.match(gradle, /applicationId\s*=\s*"com\.songdna\.studio"/);
  assert.match(gradle, /versionCode\s*=\s*132/);
  assert.match(gradle, /versionName\s*=\s*"8\.5\.32"/);
});
