const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const app = fs.readFileSync(require('node:path').join(__dirname, '..', 'app.js'), 'utf8');

test('Stage335 executes the four specialist domains in the required order', () => {
  const names = ['Doğal Dil · LYRICMIND', 'Hikâye · Stage254', 'Editoryal · Gemini Independent Review', 'Music Fit'];
  const positions = names.map(name => app.indexOf("run('" + name + "'"));
  assert.ok(positions.every(x => x >= 0));
  assert.deepEqual(positions, [...positions].sort((a,b) => a-b));
});

test('Stage335 passes candidate evidence but never includes previous specialist scores', () => {
  const start = app.indexOf('function stage335AppendHandoff');
  const end = app.indexOf('async function runUnifiedCreativeAudit', start);
  const helper = app.slice(start, end);
  assert.match(helper, /candidate findings from completed earlier specialists/i);
  assert.match(helper, /do not copy earlier scores/i);
  assert.doesNotMatch(helper, /overallScore|scores:/);
});

test('Stage335 groups corroborated findings and preserves conflicting proposals', () => {
  assert.match(app, /corroborated:x\.sources\.length>1/);
  assert.match(app, /conflict:x\.proposals\.length>1/);
  assert.match(app, /item\.proposals\.forEach/);
});

test('Stage335 leaves lyrics unchanged until a user accepts a suggestion', () => {
  assert.match(app, /lyricsUnchanged:true/);
  assert.match(app, /autoCorrection:false/);
  assert.match(app, /b\.addEventListener\('click'/);
});
