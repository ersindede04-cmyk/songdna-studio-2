const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const root = path.resolve(__dirname, '..');
const enginePath = path.join(root, 'www', 'lyrics-coherence-engine.js');
const uiPath = path.join(root, 'stage294-lyricmind-selected-rewrite.js');
const htmlPath = path.join(root, 'index.html');

test('LYRICMIND selected rewrite control is visible in the app runtime', () => {
  const html = fs.readFileSync(htmlPath, 'utf8');
  const ui = fs.readFileSync(uiPath, 'utf8');
  assert.match(html, /stage294-lyricmind-selected-rewrite\.js/);
  assert.match(ui, /Seçili Bölümü Gemini ile Yeniden Yaz/);
  assert.match(ui, /Accept proposal|Öneriyi kabul et/);
  assert.match(ui, /Reject|Reddet/);
});

test('selected rewrite reuses the existing lyrics-audit endpoint only', () => {
  const ui = fs.readFileSync(uiPath, 'utf8');
  assert.match(ui, /postGemini\('\/api\/lyrics-audit'/);
  assert.doesNotMatch(ui, /\/api\/(?:rewrite|lyrics-rewrite|selected-rewrite)/);
});

test('no edit occurs before explicit approval and stale source is rejected', () => {
  const ui = fs.readFileSync(uiPath, 'utf8');
  assert.match(ui, /accept\.addEventListener\('click'/);
  assert.match(ui, /reject\.addEventListener\('click'/);
  assert.match(ui, /field\.value!==state\.snapshot/);
  assert.match(ui, /field\.value=field\.value\.slice\(0,state\.selection\.start\)/);
  assert.match(ui, /field\.value!==snapshot/);
});

test('selection prompt is scoped to the exact selected text and preserves line count', () => {
  const context = {};
  const full = 'Before line\nOld selected line\nAfter line';
  const selection = { start: 12, end: 29, text: 'Old selected line' };
  const sandbox = { console, globalThis: {} };
  vm.runInNewContext(fs.readFileSync(enginePath, 'utf8'), sandbox);
  const engine = sandbox.globalThis.SongDnaLyricsCoherenceEngine;
  assert.ok(engine);
  const prompt = engine.buildSmartRewritePrompt(context, full, selection);
  assert.match(prompt, /USER-SELECTED TEXT TO REWRITE/);
  assert.match(prompt, /Old selected line/);
  assert.match(prompt, /exactly 1 physical line/);
  assert.match(prompt, /MUST NOT be edited/);
});

test('parser rejects empty and line-count-changing Gemini output', () => {
  const sandbox = { console, globalThis: {} };
  vm.runInNewContext(fs.readFileSync(enginePath, 'utf8'), sandbox);
  const parse = sandbox.globalThis.SongDnaLyricsCoherenceEngine.parseSmartRewriteResponse;
  const selection = { text: 'First line\nSecond line' };
  assert.throws(() => parse('{"rewritten_selection":"  ","reason":""}', selection), /empty|boş/i);
  assert.throws(() => parse('{"rewritten_selection":"Only one line","reason":""}', selection), /line count|satır sayısı/i);
  const valid = parse(JSON.stringify({ rewritten_selection: 'New first\nNew second', reason: 'More natural' }), selection);
  assert.equal(valid.rewrittenSelection, 'New first\nNew second');
  assert.equal(valid.changed, true);
});