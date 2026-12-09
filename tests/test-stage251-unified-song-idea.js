#!/usr/bin/env node
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const read = p => fs.readFileSync(path.join(root, p), 'utf8');
const html = read('index.html');
const app = read('app.js');
const localization = read('interface-localization.js');

assert.equal((html.match(/id="naturalCommand"/g) || []).length, 1, 'one canonical song-idea textarea must exist');
for (const legacy of ['songCreationMode', 'userStoryRequest"', 'songRequestField', 'naturalCommandPanel']) {
  assert.ok(!html.includes(legacy), `duplicate legacy UI element remains: ${legacy}`);
}
assert.ok(html.includes('<label for="naturalCommand">Şarkı fikrini anlat</label>'));
assert.ok(html.includes('id="userStoryRequestCount"'));
assert.ok(html.includes('id="interpretCommand"'));
assert.ok(html.includes('id="commandTemplate"'));
assert.ok(html.includes('maxlength="1200"'));

assert.ok(app.includes("const userStoryRequest=String(v('naturalCommand')||'').trim().slice(0,1200)"));
assert.ok(app.includes('const automaticStoryMode=!userStoryRequest'));
assert.ok(app.includes('currentContext.userStoryRequest=userStoryRequest'));
assert.ok(app.includes('USER STORY REQUEST (highest narrative priority): ${c.userStoryRequest'));
assert.ok(app.includes("$('naturalCommand').value=template"));
assert.ok(!app.includes('songCreationMode'));
assert.ok(!app.includes('selectedCreationMode'));

const marker = 'const UNIFIED_SONG_IDEA_UI_TRANSLATIONS = ';
const start = localization.indexOf(marker);
assert.ok(start >= 0, 'explicit unified idea translations must be present');
const jsonStart = start + marker.length;
const jsonEnd = localization.indexOf(';\nfor (const [locale, entries]', jsonStart);
assert.ok(jsonEnd > jsonStart, 'translation map terminator must be present');
const translations = JSON.parse(localization.slice(jsonStart, jsonEnd));
const locales = ['en','de','fr','es','pt-br','ru','ar','zh','ja','ko','hi','it','nl'];
assert.deepEqual(Object.keys(translations).sort(), locales.slice().sort());
for (const locale of locales) {
  assert.ok(translations[locale]['Şarkı fikrini anlat'], `${locale} title translation missing`);
  assert.ok(translations[locale]['Konuyu, hikâyeyi veya istediğin şarkıyı kendi cümlelerinle yaz. Boş bırakırsan Gemini özgün fikir oluşturur. Yazdıkların seçtiğin Music DNA ve prodüksiyon ayarlarını değiştirmeden hikâyeye yön verir.'], `${locale} helper translation missing`);
}
for (const p of [
  'www/index.html',
  'android-wrapper/app/src/main/assets/index.html',
  'android-wrapper/app/src/main/assets/www/index.html',
  'android-wrapper/app/src/main/assets-runtime/www/index.html'
]) assert.equal(read(p), html, `${p} must mirror index.html`);
for (const p of [
  'www/app.js',
  'android-wrapper/app/src/main/assets/app.js',
  'android-wrapper/app/src/main/assets/www/app.js',
  'android-wrapper/app/src/main/assets-runtime/www/app.js'
]) assert.equal(read(p), app, `${p} must mirror app.js`);
for (const p of [
  'www/interface-localization.js',
  'android-wrapper/app/src/main/assets/interface-localization.js',
  'android-wrapper/app/src/main/assets/www/interface-localization.js'
]) assert.equal(read(p), localization, `${p} must mirror interface-localization.js`);

console.log('Stage251 unified song idea PASS: one 1200-character brief powers story generation and optional command interpretation; legacy duplicate controls removed; 13 locale translations and active runtime mirrors verified.');
