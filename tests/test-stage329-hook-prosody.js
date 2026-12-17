'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');

test('existing prompt owner contains song-specific memorable hook guidance', () => {
  const prompt = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');
  assert.match(prompt, /one specific, memorable thought that is singable and song-specific/);
  assert.match(prompt, /repeat it only when the primary genre benefits/);
});

test('existing prompt owner checks tempo-aware stress, breath and syllable density without fixed meter', () => {
  const prompt = fs.readFileSync(path.join(root, 'stage288-complete-prompt-synthesis.js'), 'utf8');
  assert.match(prompt, /5A\. FLOW/);
  assert.match(prompt, /check stress, syllable density and breath/);
  assert.match(prompt, /no fixed meter or rhyme quota/);
  assert.match(prompt, /At '\+\(tempo\|\|/);
});

test('Stage328 memory and four independent quality audits remain enabled in the release manifest', () => {
  const pkg = JSON.parse(fs.readFileSync(path.join(root, 'BUILD_PACKAGE_MANIFEST_STAGE329.json'), 'utf8'));
  assert.equal(pkg.package_stage, 329);
  assert.equal(pkg.application_version, '8.5.72');
  assert.equal(pkg.android_version_code, 172);
  for (const key of ['stage328_semantic_memory_active', 'independent_review', 'cultural_dna_fit', 'music_fit', 'automatic_lyricmind_audit']) {
    assert.equal(pkg.preserved[key], true, key);
  }
  assert.equal(pkg.preserved.additional_gemini_calls, 0);
  assert.equal(pkg.preserved.forced_rhyme, false);
});

test('Stage329 release identity and all five runtime mirrors are synchronized', () => {
  const dirs = ['.', 'www', 'android-wrapper/app/src/main/assets', 'android-wrapper/app/src/main/assets/www', 'android-wrapper/app/src/main/assets-runtime/www'];
  for (const file of ['app.js', 'index.html', 'stage288-complete-prompt-synthesis.js', 'stage302-human-story-engine.js', 'BUILD_MANIFEST.json', 'BUILD_PACKAGE_MANIFEST_STAGE329.json']) {
    const base = fs.readFileSync(path.join(root, dirs[0], file));
    for (const d of dirs.slice(1)) assert.deepEqual(fs.readFileSync(path.join(root, d, file)), base, d + '/' + file);
  }
  const manifest = JSON.parse(fs.readFileSync(path.join(root, 'BUILD_MANIFEST.json'), 'utf8'));
  assert.equal(manifest.stage, 329);
  assert.equal(manifest.version, '8.5.72');
  assert.equal(manifest.android.version_code, 172);
  const gradle = fs.readFileSync(path.join(root, 'android-wrapper/app/build.gradle.kts'), 'utf8');
  assert.match(gradle, /versionCode = 172/);
  assert.match(gradle, /versionName = "8\.5\.72"/);
});
