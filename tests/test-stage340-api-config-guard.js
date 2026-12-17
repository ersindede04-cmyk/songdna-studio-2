const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
function loadGuard(storage){
 const start=app.indexOf('function isValidMelodyApiBase(');
 const end=app.indexOf('const melodyApiConfigGuard=',start);
 assert.ok(start>=0&&end>start,'API guard functions must exist');
 const sandbox={URL,storage};vm.createContext(sandbox);
 vm.runInContext(app.slice(start,end)+';globalThis.guardFactory=createMelodyApiConfigGuard;globalThis.validBase=isValidMelodyApiBase;globalThis.validToken=isValidMelodyAppToken;',sandbox);
 return sandbox;
}
test('API URL validation rejects lyric text and accepts the configured HTTPS endpoint',()=>{
 const s=loadGuard();
 assert.equal(s.validBase('https://melodidna-parallel-api.onrender.com'),true);
 assert.equal(s.validBase('Bir daha dönmem artık bu yoldan'),false);
 assert.equal(s.validBase('http://melodidna-parallel-api.onrender.com'),false);
 assert.equal(s.validBase('https://user:pass@example.com'),false);
});
test('API access token validation rejects multi-word lyric content',()=>{
 const s=loadGuard();
 assert.equal(s.validToken('app-access-token-123'),true);
 assert.equal(s.validToken('Bu şarkının sözleri buraya yazılmış'),false);
 assert.equal(s.validToken('line1\nline2'),false);
});
test('last-known-good API address and token survive an invalid lyric overwrite',()=>{
 const values=new Map([['songdna_api_base','https://melodidna-parallel-api.onrender.com'],['songdna_app_token','safe-token-123']]);
 const storage={getItem:k=>values.get(k)||null,setItem:(k,v)=>values.set(k,v),removeItem:k=>values.delete(k)};
 const s=loadGuard(storage),guard=s.guardFactory(storage);
 assert.deepEqual({...guard.snapshot()},{base:'https://melodidna-parallel-api.onrender.com',token:'safe-token-123'});
 assert.equal(guard.acceptBase('Şarkı sözleri API adresine yazıldı'),false);
 assert.equal(guard.acceptToken('Bir şarkı sözü erişim kodu alanına yazıldı'),false);
 assert.deepEqual({...guard.snapshot()},{base:'https://melodidna-parallel-api.onrender.com',token:'safe-token-123'});
 assert.equal(values.get('songdna_api_base'),'https://melodidna-parallel-api.onrender.com');
 assert.equal(values.get('songdna_app_token'),'safe-token-123');
});
test('LYRICMIND replacement snapshots and restores protected API settings around lyric input',()=>{
 const start=app.indexOf('function applyLyricMindReplacement('),end=app.indexOf('function attachTwoStepPhraseCorrection(',start),body=app.slice(start,end);
 assert.match(body,/const apiConfigSnapshot=getProtectedMelodyApiConfig\(\)/);
 assert.match(body,/restoreProtectedMelodyApiConfig\(apiConfigSnapshot\)/);
 assert.match(body,/field\.value=result\.lyrics/);
});
test('all production requests use validated API config, not raw API fields',()=>{
 const start=app.indexOf('async function postGemini('),end=app.indexOf('function validBpm(',start),body=app.slice(start,end);
 assert.match(body,/const apiConfig=getProtectedMelodyApiConfig\(\)/);
 assert.match(body,/X-App-Token':apiConfig\.token/);
 assert.doesNotMatch(body,/const base=v\('apiBase'\)/);
 assert.doesNotMatch(body,/X-App-Token':v\('appToken'\)/);
 assert.match(app,/getProtectedMelodyApiConfig\(\)\.base/);
});
