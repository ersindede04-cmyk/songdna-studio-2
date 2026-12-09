#!/usr/bin/env node
'use strict';

// Apply the verified Stage250 file delta to an extracted Stage249 directory.
// No files are removed. Every source path is checked before copying.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');

function fail(message) { throw new Error(message); }
function sha256(file) {
  return crypto.createHash('sha256').update(fs.readFileSync(file)).digest('hex');
}
function safeRelative(root, file) {
  const rel = path.relative(root, file);
  if (!rel || rel.startsWith('..' + path.sep) || rel === '..' || path.isAbsolute(rel)) fail('Path escaped source root: ' + file);
  const parts = rel.split(path.sep);
  if (parts.some(p => !p || p === '.' || p === '..')) fail('Unsafe path: ' + rel);
  return parts.join('/');
}
function walk(root, dir = root, result = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const full = path.join(dir, entry.name);
    if (entry.isSymbolicLink()) fail('Symlinks are not allowed in overlay: ' + full);
    if (entry.isDirectory()) walk(root, full, result);
    else if (entry.isFile()) result.push(full);
    else fail('Unsupported filesystem entry: ' + full);
  }
  return result;
}
function apply(stage250Dir, stage249Target) {
  const src = path.resolve(stage250Dir), dst = path.resolve(stage249Target);
  if (!fs.statSync(src).isDirectory() || !fs.statSync(dst).isDirectory()) fail('Both extracted source directories are required');
  const manifestPath = path.join(src, 'BUILD_PACKAGE_MANIFEST_STAGE250.json');
  const manifest = JSON.parse(fs.readFileSync(manifestPath, 'utf8'));
  if (manifest.package_stage !== 250 || manifest.application_version !== '8.0.9' || manifest.android_version_code !== 95) fail('Stage250 reference manifest identity mismatch');
  const changed = [];
  for (const file of walk(src)) {
    const rel = safeRelative(src, file);
    const target = path.join(dst, ...rel.split('/'));
    if (fs.existsSync(target) && !fs.statSync(target).isFile()) fail('Overlay target is not a regular file: ' + rel);
    if (!fs.existsSync(target) || sha256(file) !== sha256(target)) {
      fs.mkdirSync(path.dirname(target), { recursive: true });
      fs.copyFileSync(file, target);
      changed.push(rel);
    }
  }
  if (changed.length !== 49) fail('Unexpected Stage250 delta size: expected 49 changed/added files, got ' + changed.length);
  const report = {
    base_archive: 'MELODYDNA_8_0_8_STAGE249_FINAL_SOURCE.zip',
    base_sha256: 'c9d50097a5ec480e5dbb9c880a53a424bae456ba39c13a3314c931e9b7784680',
    overlay_archive: 'MELODYDNA_8_0_9_STAGE250_SOURCE.zip',
    overlay_sha256: '34436649ac38118281b13d0139b22db62fde8c576e47be205896a7838120a4f1',
    changed_or_added_file_count: changed.length,
    changed_or_added_files: changed,
    removed_files: [],
    note: 'Stage250 source delta overlaid onto Stage249 by exact file bytes. Stage250 historical tests are not rerun.'
  };
  fs.writeFileSync(path.join(dst, 'STAGE250_DELTA_APPLIED.json'), JSON.stringify(report, null, 2) + '\n');
  return report;
}
if (require.main === module) {
  try {
    if (process.argv.length !== 4) fail('Usage: node scripts/apply-stage250-delta.js <stage250-dir> <stage249-target-dir>');
    const report = apply(process.argv[2], process.argv[3]);
    process.stdout.write('PASS Stage250 delta overlay: ' + report.changed_or_added_file_count + ' files copied; no source files removed.\n');
  } catch (error) {
    process.stderr.write('FAIL Stage250 delta overlay: ' + error.message + '\n');
    process.exitCode = 1;
  }
}
module.exports = { apply };
