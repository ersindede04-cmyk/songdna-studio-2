'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');

const mirrors = [
  '.',
  'www',
  'android-wrapper/app/src/main/assets',
  'android-wrapper/app/src/main/assets/www',
  'android-wrapper/app/src/main/assets-runtime/www'
];

for (const script of [
  'stage287-compact-human-songwriting.js',
  'stage288-complete-prompt-synthesis.js'
]) {
  test(script + ' is present and byte-identical in every runtime mirror', () => {
    const copies = mirrors.map(dir => fs.readFileSync(path.join(root, dir, script)));
    for (const copy of copies.slice(1)) assert.deepEqual(copy, copies[0]);
  });
}

test('each HTML mirror loads Stage287 then Stage288 after app.js', () => {
  const htmls = [
    'index.html',
    'www/index.html',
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
});
