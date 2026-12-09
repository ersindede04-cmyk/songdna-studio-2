'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { apply } = require('../scripts/apply-stage250-delta.js');

function fixture() {
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'stage250-overlay-'));
  const src = path.join(root, 'stage250'), dst = path.join(root, 'stage249');
  fs.mkdirSync(src); fs.mkdirSync(dst);
  fs.writeFileSync(path.join(src, 'BUILD_PACKAGE_MANIFEST_STAGE250.json'), JSON.stringify({
    package_stage: 250, application_version: '8.0.9', android_version_code: 95
  }));
  for (let i = 0; i < 48; i++) fs.writeFileSync(path.join(src, 'file-' + i + '.txt'), 'stage250-' + i);
  return { root, src, dst };
}

test('copies exactly 49 Stage250 files and writes a no-deletion report', () => {
  const f = fixture();
  try {
    const report = apply(f.src, f.dst);
    assert.equal(report.changed_or_added_file_count, 49);
    assert.deepEqual(report.removed_files, []);
    assert.equal(fs.readFileSync(path.join(f.dst, 'file-0.txt'), 'utf8'), 'stage250-0');
    assert.equal(JSON.parse(fs.readFileSync(path.join(f.dst, 'STAGE250_DELTA_APPLIED.json'))).changed_or_added_file_count, 49);
  } finally { fs.rmSync(f.root, { recursive: true, force: true }); }
});

test('rejects a wrong Stage250 manifest identity', () => {
  const f = fixture();
  try {
    const p = path.join(f.src, 'BUILD_PACKAGE_MANIFEST_STAGE250.json');
    fs.writeFileSync(p, JSON.stringify({ package_stage: 251, application_version: '8.1.0', android_version_code: 96 }));
    assert.throws(() => apply(f.src, f.dst), /manifest identity mismatch/);
  } finally { fs.rmSync(f.root, { recursive: true, force: true }); }
});

test('rejects symlinks in the overlay tree', { skip: process.platform === 'win32' }, () => {
  const f = fixture();
  try {
    fs.symlinkSync(path.join(f.src, 'file-0.txt'), path.join(f.src, 'linked.txt'));
    assert.throws(() => apply(f.src, f.dst), /Symlinks are not allowed/);
  } finally { fs.rmSync(f.root, { recursive: true, force: true }); }
});

test('refuses an unexpected overlay size rather than silently applying it', () => {
  const f = fixture();
  try {
    fs.unlinkSync(path.join(f.src, 'file-47.txt'));
    assert.throws(() => apply(f.src, f.dst), /expected 49/);
  } finally { fs.rmSync(f.root, { recursive: true, force: true }); }
});
