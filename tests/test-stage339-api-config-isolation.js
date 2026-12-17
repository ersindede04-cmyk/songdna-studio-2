'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const app=fs.readFileSync(path.join(__dirname,'..','app.js'),'utf8');

test('LYRICMIND phrase replacement has no API address, token, or settings-storage write access',()=>{
 const start=app.indexOf('function applyLyricMindReplacement(');
 const end=app.indexOf('function attachTwoStepPhraseCorrection(',start);
 assert.ok(start>=0&&end>start,'phrase replacement function must exist');
 const body=app.slice(start,end);
 for(const forbidden of ['apiBase','appToken','songdna_api_base','songdna_app_token','localStorage.setItem','localStorage.removeItem'])
  assert.equal(body.includes(forbidden),false,'phrase replacement must not access '+forbidden);
 assert.match(body,/field\.value=result\.lyrics/);
 assert.match(body,/field\.dispatchEvent\(new Event\('input'/);
});

test('suggestion and manual Apply clicks are isolated from parent UI handlers',()=>{
 const start=app.indexOf('function attachTwoStepPhraseCorrection(');
 const end=app.indexOf('function renderLyricsCoherenceReport(',start);
 const body=app.slice(start,end);
 assert.match(body,/button\.addEventListener\('click',event=>\{event\.preventDefault\(\);event\.stopPropagation\(\)/);
 assert.match(body,/save\.addEventListener\('click',event=>\{event\.preventDefault\(\);event\.stopPropagation\(\)/);
 assert.match(body,/button\.type='button'/);
 assert.match(body,/save\.type='button'/);
});

test('API settings are persisted only by their own settings controls; audit keeps the established route',()=>{
 assert.match(app,/\$\('appToken'\)\.addEventListener\('change'/);
 assert.match(app,/\['apiBase','aiModel'\]\.forEach\(id=>\$\(id\)\.addEventListener\('change'/);
 assert.match(app,/postGemini\('\/api\/lyrics-audit'/);
 const lyricInput=app.slice(app.indexOf("\$('lyricsResult')?.addEventListener('input'"),app.indexOf("\$('lyricsResult')?.addEventListener('input'")+500);
 assert.doesNotMatch(lyricInput,/apiBase|appToken|songdna_api_base|songdna_app_token/);
});
