'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const files = ['stage288-complete-prompt-synthesis.js', 'stage293-lyric-language-libraries.js', 'stage297-turkish-melody-grammar.js'];
function runtime() { const c = vm.createContext({ buildGeminiStylePrompt: (ctx, base, exclude) => 'BASE STYLE ' + (base || '') + ' EXCLUDE ' + (exclude || '') }); for (const f of files) vm.runInContext(fs.readFileSync(path.join(root, f), 'utf8'), c); return c; }

test('Turkish folk receives oral, motif and cadence guidance without forced dialect', () => {
  const p = runtime().buildStage285BestGenreGuidance({ primaryMusicDna: 'Traditional Turkish Folk Music', language: 'Turkish', region: 'Trabzon' }, false);
  assert.match(p, /TURKISH FOLK SONG/); assert.match(p, /call answered by a longer descending phrase/); assert.match(p, /Trabzon/);
  assert.match(p, /Do not force identical syllable counts/);
});
test('TSM respects explicitly supplied makam/usul/form and never invents them', () => {
  const p = runtime().buildStage285BestGenreGuidance({ primaryMusicDna: 'Turkish Classical Art Music', language: 'Turkish', makam: 'Hicaz', usul: 'Aksak Semai', form: 'Şarkı' }, false);
  assert.match(p, /TURKISH CLASSICAL ART MUSIC/); assert.match(p, /USER-SPECIFIED MAKAM: Hicaz/); assert.match(p, /USER-SPECIFIED USÛL: Aksak Semai/); assert.match(p, /USER-SPECIFIED FORM: Şarkı/);
  assert.match(p, /never invent or casually substitute a makam/);
});
test('localized Turkish DNA labels are classified correctly', () => {
  const r = runtime();
  assert.match(r.buildStage285BestGenreGuidance({ primaryMusicDna: 'MDNA-067 · Türk Halk Müziği', language: 'Türkçe' }, false), /TURKISH FOLK SONG/);
  assert.match(r.buildStage285BestGenreGuidance({ primaryMusicDna: 'MDNA-068 · Türk Sanat Müziği', language: 'Türkçe' }, false), /TURKISH CLASSICAL ART MUSIC/);
});
test('regional Anatolian folk and Bozlak profiles receive folk melody guidance', () => {
  const r = runtime();
  assert.match(r.buildStage285BestGenreGuidance({ primaryMusicDna: 'MDNA-082 · Eastern Anatolian Regional Folk', language: 'Turkish' }, false), /TURKISH FOLK SONG/);
  assert.match(r.buildStage285BestGenreGuidance({ primaryMusicDna: 'Bozlak / Uzun Hava', language: 'Turkish' }, false), /TURKISH FOLK SONG/);
});
test('Arabesk gets a vocal emotional arc without cliché stacking or grammar distortion', () => {
  const p = runtime().buildStage285BestGenreGuidance({ primaryMusicDna: 'Traditional Turkish Arabesk', language: 'Turkish' }, false);
  assert.match(p, /TURKISH ARABESK/); assert.match(p, /rising refrain/); assert.match(p, /Avoid stacking fate, tears, darkness/);
});
test('Fantezi remains a distinct Pop-Arabesk bridge', () => {
  const p = runtime().buildStage285BestGenreGuidance({ primaryMusicDna: 'Turkish Fantazi Music', language: 'Turkish' }, false);
  assert.match(p, /TURKISH FANTEZI/); assert.match(p, /accessible, memorable refrain/);
});
test('non-Turkish and modern primary DNA are not contaminated by Turkish tradition guidance', () => {
  const r = runtime();
  for (const c of [{ primaryMusicDna: 'Modern Trap / Drill', language: 'Turkish' }, { primaryMusicDna: 'Turkish Folk Music', language: 'English' }]) {
    const p = r.buildStage285BestGenreGuidance(c, false);
    assert.doesNotMatch(p, /STAGE297 — TRADITION-SPECIFIC MELODIC WRITING/);
  }
});
test('fusion and unknown profiles remain untouched; old compact and lexical layers stay active', () => {
  const r = runtime();
  const p = r.buildStage285BestGenreGuidance({ primaryMusicDna: 'Turkish Arabesk', fusion: 'Turkish Arabesk + Modern Trap', language: 'Turkish' }, false);
  assert.match(p, /COMPACT SONGWRITING CORE/); assert.match(p, /STAGE297 — TRADITION-SPECIFIC MELODIC WRITING/); assert.match(p, /TURKISH ARABESK/);
  const folk = r.buildStage285BestGenreGuidance({ primaryMusicDna: 'Turkish Folk Music', language: 'Turkish', theme: 'Gurbet ve özlem' }, false);
  assert.match(folk, /GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE/); assert.match(folk, /STAGE297 — TRADITION-SPECIFIC MELODIC WRITING/);
});
test('Suno Styles receives matching melodic contour guidance while preserving its existing prompt', () => {
  const r = runtime();
  const folk = r.buildGeminiStylePrompt({ primaryMusicDna: 'MDNA-067 · Turkish Folk Music', language: 'Turkish' }, 'selected instruments and BPM', '');
  assert.match(folk, /BASE STYLE selected instruments and BPM/);
  assert.match(folk, /STAGE297 MELODIC IDENTITY FOR SUNO STYLE/);
  assert.match(folk, /memorable folk motif/);
  const tsm = r.buildGeminiStylePrompt({ primaryMusicDna: 'MDNA-068 · Turkish Classical Art Music', language: 'Turkish', makam: 'Hicaz' }, 'classical ensemble', '');
  assert.match(tsm, /selected makam seyir/);
  assert.match(tsm, /never assign or substitute them by mood/);
  const arabesk = r.buildGeminiStylePrompt({ primaryMusicDna: 'MDNA-077 · Traditional Turkish Arabesk', language: 'Turkish' }, 'arabesk strings', '');
  assert.match(arabesk, /rising, emotionally open refrain/);
  const modern = r.buildGeminiStylePrompt({ primaryMusicDna: 'Modern Trap / Drill', language: 'Turkish' }, '808 and trap drums', '');
  assert.doesNotMatch(modern, /STAGE297 MELODIC IDENTITY FOR SUNO STYLE/);
  assert.match(modern, /BASE STYLE 808 and trap drums/);
});
test('module has no network, API, or additional generation calls', () => {
  const s = fs.readFileSync(path.join(root, 'stage297-turkish-melody-grammar.js'), 'utf8');
  assert.doesNotMatch(s, /fetch\s*\(|XMLHttpRequest|postGemini|\/api\//);
});
test('Stage297 script is loaded after Stage293 and byte-identical in all five runtime mirrors', () => {
  const mirrors = ['', 'www/', 'android-wrapper/app/src/main/assets/', 'android-wrapper/app/src/main/assets/www/', 'android-wrapper/app/src/main/assets-runtime/www/'];
  const base = fs.readFileSync(path.join(root, 'stage297-turkish-melody-grammar.js'));
  for (const rel of mirrors) {
    const html = fs.readFileSync(path.join(root, rel, 'index.html'), 'utf8');
    const lexical = html.indexOf('src="stage293-lyric-language-libraries.js" defer');
    const melody = html.indexOf('src="stage297-turkish-melody-grammar.js" defer');
    assert.ok(lexical >= 0 && melody > lexical, rel || 'root');
    assert.deepEqual(fs.readFileSync(path.join(root, rel, 'stage297-turkish-melody-grammar.js')), base, rel || 'root');
  }
});
