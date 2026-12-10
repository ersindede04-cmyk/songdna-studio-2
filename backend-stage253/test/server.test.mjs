import test from 'node:test';
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { setTimeout as delay } from 'node:timers/promises';

const root = path.resolve(import.meta.dirname, '..');
const port = 18753;
const base = 'http://127.0.0.1:' + port;
const token = 'local-test-token-12345';
let child;
let tempDir;
let logFile;

async function waitReady() {
  for (let i = 0; i < 60; i++) {
    try {
      const response = await fetch(base + '/health');
      if (response.ok) return await response.json();
    } catch {}
    await delay(150);
  }
  throw new Error('Mock backend did not become ready');
}
async function post(prompt, auth = token) {
  return fetch(base + '/api/lyrics', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json', 'X-App-Token': auth },
    body: JSON.stringify({ prompt })
  });
}

test.before(async () => {
  tempDir = mkdtempSync(path.join(os.tmpdir(), 'melodidna-backend-'));
  logFile = path.join(tempDir, 'mock-model-calls.log');
  writeFileSync(logFile, '');
  child = spawn(process.execPath, ['server.js'], {
    cwd: root,
    env: {
      ...process.env,
      PORT: String(port),
      APP_ACCESS_TOKEN: token,
      GEMINI_API_KEY: 'mock-only-not-a-real-key',
      GEMINI_MODELS: 'gemini-3.5-flash-lite,gemini-3.5-flash,gemini-3.1-flash-lite',
      NODE_OPTIONS: '--import=./test/mock-gemini.mjs',
      MOCK_GEMINI_LOG: logFile
    },
    stdio: ['ignore', 'pipe', 'pipe']
  });
  child.stderr.on('data', chunk => process.stderr.write(chunk));
  await waitReady();
});

test.after(async () => {
  if (child && child.exitCode === null) child.kill('SIGTERM');
  if (tempDir) rmSync(tempDir, { recursive: true, force: true });
});

test('health is public and exposes configured model order', async () => {
  const response = await fetch(base + '/health');
  const body = await response.json();
  assert.equal(response.status, 200);
  assert.deepEqual(body.models, ['gemini-3.5-flash-lite', 'gemini-3.5-flash', 'gemini-3.1-flash-lite']);
  assert.equal(body.providers.gemini, true);
});

test('production endpoints reject an incorrect app token', async () => {
  const response = await post('hello', 'wrong-token');
  assert.equal(response.status, 401);
  assert.equal((await response.json()).code, 'UNAUTHORIZED');
});

test('429 on primary model falls back to the next configured model', async () => {
  writeFileSync(logFile, '');
  const response = await post('TEST_429_FIRST');
  const body = await response.json();
  assert.equal(response.status, 200);
  assert.equal(body.model, 'gemini-3.5-flash');
  assert.equal(body.fallbackUsed, true);
  assert.equal(typeof body.lyrics, 'string');
  assert.deepEqual(readFileSync(logFile, 'utf8').trim().split('\n'), ['gemini-3.5-flash-lite', 'gemini-3.5-flash']);
});

test('network failure on primary model falls back to the next configured model', async () => {
  writeFileSync(logFile, '');
  const response = await post('TEST_NETWORK_FIRST');
  const body = await response.json();
  assert.equal(response.status, 200);
  assert.equal(body.model, 'gemini-3.5-flash');
  assert.equal(body.fallbackUsed, true);
  assert.deepEqual(readFileSync(logFile, 'utf8').trim().split('\\n'), ['gemini-3.5-flash-lite', 'gemini-3.5-flash']);
});

test('permanent 400 error stops without fallback attempts', async () => {
  writeFileSync(logFile, '');
  const response = await post('TEST_400_STOP');
  const body = await response.json();
  assert.equal(response.status, 502);
  assert.equal(body.code, 'GEMINI_REQUEST_REJECTED');
  assert.deepEqual(readFileSync(logFile, 'utf8').trim().split('\n'), ['gemini-3.5-flash-lite']);
});
