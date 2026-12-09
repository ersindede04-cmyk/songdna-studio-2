#!/usr/bin/env node
'use strict';
// Read-only ZIP integrity and safety audit. Extraction is deliberately not performed.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { execFileSync } = require('node:child_process');
const yauzl = require('yauzl');

const MAX_FILES = 50000;
const MAX_UNCOMPRESSED_BYTES = 1500000000;
const MAX_MEMBER_BYTES = 300000000;
const MAX_COMPRESSION_RATIO = 250;

function sha256File(file) {
  return new Promise((resolve, reject) => {
    const hash = crypto.createHash('sha256');
    const stream = fs.createReadStream(file);
    stream.on('error', reject);
    stream.on('data', chunk => hash.update(chunk));
    stream.on('end', () => resolve(hash.digest('hex')));
  });
}
function unsafeReason(entry) {
  const name = entry.fileName;
  if (!name || name.includes('\0')) return 'empty or NUL-containing member name';
  if (name.includes('\\')) return 'backslash path separator is not accepted';
  if (name.startsWith('/') || name.startsWith('//')) return 'absolute member path';
  if (/^[A-Za-z]:/.test(name)) return 'Windows drive-qualified member path';
  if (name.split('/').includes('..')) return 'parent traversal';
  const mode = (entry.externalFileAttributes >>> 16) & 0xffff;
  if ((mode & 0o170000) === 0o120000) return 'symbolic link member';
  if ((entry.generalPurposeBitFlag & 1) !== 0) return 'encrypted member is not accepted';
  if (entry.uncompressedSize > MAX_MEMBER_BYTES) return 'member exceeds uncompressed size limit';
  if (entry.uncompressedSize > 0 && entry.compressedSize === 0) return 'non-empty member has zero compressed size';
  if (entry.compressedSize > 0 && entry.uncompressedSize / entry.compressedSize > MAX_COMPRESSION_RATIO) return 'member compression ratio exceeds safety limit';
  return null;
}
function inspectZip(file) {
  return new Promise((resolve, reject) => {
    yauzl.open(file, { lazyEntries: true, autoClose: true, decodeStrings: true, validateEntrySizes: true, strictFileNames: true }, (error, zip) => {
      if (error) return reject(error);
      if (!zip) return reject(new Error('ZIP reader did not return an archive'));
      let count = 0;
      let total = 0;
      const seen = new Set();
      zip.on('error', reject);
      zip.on('entry', entry => {
        count += 1;
        if (count > MAX_FILES) return zip.close(), reject(new Error('archive has too many members: ' + count));
        const reason = unsafeReason(entry);
        if (reason) return zip.close(), reject(new Error('unsafe member ' + JSON.stringify(entry.fileName) + ': ' + reason));
        const normalized = entry.fileName.replace(/\\/g, '/').replace(/\/$/, '');
        if (seen.has(normalized)) return zip.close(), reject(new Error('duplicate member path: ' + normalized));
        seen.add(normalized);
        total += entry.uncompressedSize;
        if (total > MAX_UNCOMPRESSED_BYTES) return zip.close(), reject(new Error('archive exceeds total uncompressed size limit'));
        zip.readEntry();
      });
      zip.on('end', () => {
        if (count === 0) return reject(new Error('archive contains no members'));
        try {
          execFileSync('unzip', ['-tqq', file], { stdio: 'pipe' });
          resolve({ member_count: count, uncompressed_bytes: total, crc: 'PASS' });
        } catch (e) {
          reject(new Error('CRC failure or invalid ZIP structure: ' + (e.stderr?.toString().trim() || e.message)));
        }
      });
      zip.readEntry();
    });
  });
}
async function audit(file, expectedSha256) {
  const absolute = path.resolve(file);
  if (!fs.existsSync(absolute) || !fs.statSync(absolute).isFile()) throw new Error('archive not found: ' + absolute);
  const actualSha = await sha256File(absolute);
  if (expectedSha256 && actualSha.toLowerCase() !== expectedSha256.toLowerCase()) {
    throw new Error('SHA-256 mismatch: expected ' + expectedSha256 + ', got ' + actualSha);
  }
  const zip = await inspectZip(absolute);
  return {
    status: 'PASS',
    archive: path.basename(absolute),
    size_bytes: fs.statSync(absolute).size,
    sha256: actualSha,
    ...zip,
    extraction_performed: false
  };
}
if (require.main === module) {
  const args = process.argv.slice(2);
  if (!args[0] || args.includes('--help')) {
    console.error('Usage: node scripts/verify-stage251-source-archive.js <archive.zip> [--expected-sha256 <hex>]');
    process.exit(args.includes('--help') ? 0 : 2);
  }
  const flag = args.indexOf('--expected-sha256');
  const expected = flag >= 0 ? args[flag + 1] : undefined;
  if (flag >= 0 && (!expected || !/^[a-f0-9]{64}$/i.test(expected))) {
    console.error('Invalid --expected-sha256 value'); process.exit(2);
  }
  audit(args[0], expected).then(result => {
    console.log(JSON.stringify(result, null, 2));
  }).catch(error => {
    console.error(JSON.stringify({ status: 'FAIL', error: error.message }));
    process.exitCode = 1;
  });
}
module.exports = { audit, unsafeReason };
