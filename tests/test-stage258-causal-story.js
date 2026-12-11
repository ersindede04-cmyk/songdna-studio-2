'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const mirrors=[
 'app.js',
 'www/app.js',
 'android-wrapper/app/src/main/assets/app.js',
 'android-wrapper/app/src/main/assets/www/app.js',
 'android-wrapper/app/src/main/assets-runtime/www/app.js'
];
const app=fs.readFileSync(path.join(root,mirrors[0]),'utf8');
for(const file of mirrors){
 const copy=fs.readFileSync(path.join(root,file),'utf8');
 assert.equal(copy,app,'runtime mirror mismatch: '+file);
}
assert.match(app,/function buildStage258NarrativeArchitecture\(c,automaticStoryMode\)/);
assert.match(app,/buildStage258NarrativeArchitecture\(c,automaticStoryMode\),/);
assert.match(app,/buildStage257CreativeWriterDirective\(currentContext,true\)/);
assert.match(app,/buildStage257CreativeWriterDirective\(currentContext,false\)/);
assert.match(app,/PRIVATE STORY BLUEPRINT/);
assert.match(app,/THE CAUSALITY TEST/);
assert.match(app,/CHARACTER AGENCY/);
assert.match(app,/CHOOSE THE RIGHT STORY SCALE/);
assert.match(app,/THE CHORUS OWNERSHIP TEST/);
assert.match(app,/STRUCTURAL ORIGINALITY/);
assert.match(app,/LANGUAGE AND MUSIC SEPARATION/);
assert.match(app,/FINAL STORY AUDIT BEFORE RETURN/);
assert.match(app,/two-part product contract/);
assert.ok(!app.includes("await postGemini('/api/story-plan'"),'no extra story-plan Gemini call');
assert.ok(app.includes("postGemini('/api/lyrics'"),'existing lyrics route remains');
const directive=app.slice(app.indexOf('function buildStage258NarrativeArchitecture'),app.indexOf('function buildStage257CreativeWriterDirective'));
assert.ok(directive.includes(".join('\\n')"),'prompt lines must be separated by newline escapes');
assert.ok(!directive.includes(".join('\\\\n')"),'double-escaped separator must not remain');
console.log('PASS Stage258 causal story design, live prompt wiring, one-call route, two-output contract and five runtime mirrors.');
