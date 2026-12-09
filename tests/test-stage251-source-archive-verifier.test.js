'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');
const yazl = require('yazl');
const { audit, unsafeReason } = require('../scripts/verify-stage251-source-archive.js');

async function makeZip(root, name, entries) {
  const file = path.join(root, name);
  const zip = new yazl.ZipFile();
  for (const entry of entries) zip.addBuffer(Buffer.from(entry.data || 'x'), entry.name, entry.options || {});
  await new Promise((resolve, reject) => {
    const out = fs.createWriteStream(file);
    out.on('error', reject);
    out.on('close', resolve);
    zip.outputStream.on('error', reject).pipe(out);
    zip.end();
  });
  return file;
}
async function withTemp(fn) {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'stage251-zip-'));
  try { await fn(root); } finally { fs.rmSync(root, { recursive: true, force: true }); }
}

test('valid archive passes CRC and expected SHA-256 without extraction', async () => withTemp(async root => {
  const file = await makeZip(root, 'valid.zip', [{ name: 'app.js', data: 'const ok=true;' }, { name: 'tests/check.js', data: 'assert(true);' }]);
  const sha = crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
  const result = await audit(file, sha);
  assert.equal(result.status, 'PASS');
  assert.equal(result.crc, 'PASS');
  assert.equal(result.extraction_performed, false);
  assert.equal(result.member_count, 2);
}));
test('incorrect expected SHA-256 fails', async () => withTemp(async root => {
  const file = await makeZip(root, 'hash.zip', [{ name: 'file.txt' }]);
  await assert.rejects(audit(file, '0'.repeat(64)), /SHA-256 mismatch/);
}));
test('parent traversal path is rejected by member policy', () => {
  assert.match(unsafeReason({ fileName: '../outside.txt', externalFileAttributes: 0, generalPurposeBitFlag: 0, uncompressedSize: 1, compressedSize: 1 }), /parent traversal/);
});
test('absolute path is rejected by member policy', () => {
  assert.match(unsafeReason({ fileName: '/tmp/outside.txt', externalFileAttributes: 0, generalPurposeBitFlag: 0, uncompressedSize: 1, compressedSize: 1 }), /absolute member path/);
});
test('duplicate member path fails', async () => withTemp(async root => {
  const file = await makeZip(root, 'duplicate.zip', [{ name: 'same.txt', data: 'one' }, { name: 'same.txt', data: 'two' }]);
  await assert.rejects(audit(file), /duplicate member path/);
}));
test('symbolic link member fails', async () => withTemp(async root => {
  const file = await makeZip(root, 'symlink.zip', [{ name: 'link', data: 'target', options: { mode: 0o120777 } }]);
  await assert.rejects(audit(file), /symbolic link member/);
}));
