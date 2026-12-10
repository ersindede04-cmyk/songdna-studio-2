import fs from 'node:fs';

const nativeFetch = globalThis.fetch;
globalThis.fetch = async (url, options = {}) => {
  if (!String(url).includes('generativelanguage.googleapis.com')) return nativeFetch(url, options);
  const payload = JSON.parse(options.body || '{}');
  const prompt = payload.contents?.[0]?.parts?.[0]?.text || '';
  const model = decodeURIComponent(String(url).split('/models/')[1].split(':')[0]);
  if (process.env.MOCK_GEMINI_LOG) fs.appendFileSync(process.env.MOCK_GEMINI_LOG, model + '\n');
  if (prompt.includes('TEST_NETWORK_FIRST') && model === 'gemini-3.5-flash-lite') {
    throw new TypeError('mock network unavailable');
  }
  if (prompt.includes('TEST_429_FIRST') && model === 'gemini-3.5-flash-lite') {
    return { ok: false, status: 429, json: async () => ({ error: { message: 'mock quota' } }) };
  }
  if (prompt.includes('TEST_400_STOP')) {
    return { ok: false, status: 400, json: async () => ({ error: { message: 'mock invalid request' } }) };
  }
  const text = prompt.includes('TEST_COMMAND')
    ? JSON.stringify({ genre: 'Pop', bpm: 110 })
    : 'Mock lyrics generated for isolated backend test.';
  return {
    ok: true, status: 200,
    json: async () => ({
      candidates: [{ content: { parts: [{ text }] } }],
      usageMetadata: { promptTokenCount: 12, candidatesTokenCount: 20, totalTokenCount: 32 }
    })
  };
};
