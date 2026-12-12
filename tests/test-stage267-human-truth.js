'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const files=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const app=fs.readFileSync(path.join(root,files[0]),'utf8');
for(const file of files) assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
assert.match(app,/function buildStage266HumanLanguageFirstArchitecture\(c,automaticStoryMode\)/);
assert.match(app,/function buildStage266HumanLanguageFirstWriterProtocol\(c,automaticStoryMode\)/);
assert.match(app,/function buildStage267HumanTruthArchitecture\(c,automaticStoryMode\)/);
assert.match(app,/function buildStage267HumanTruthWriterProtocol\(c,automaticStoryMode\)/);
assert.match(app,/function buildStage267HumanTruthDirective\(c,automaticStoryMode\)/);
assert.ok(app.includes('buildStage267HumanTruthDirective(currentContext,true)'),'automatic generation does not use Stage267 directive');
assert.ok(app.includes('buildStage267HumanTruthDirective(currentContext,false)'),'user-prompt generation does not use Stage267 directive');
for(const phrase of ['STAGE267 HUMAN TRUTH','CHARACTER:','SECTION ARC:','NATURAL MEANING:','DISTINCTIVE HOOK:','IMAGE DISCIPLINE:','SELECTIVE EDITOR','Natural-language test:','Hook test:','OUTPUT:']) assert.ok(app.includes(phrase),'missing Stage267 rule '+phrase);
assert.ok(app.includes('two-part Styles + Lyrics product contract'),'Styles + Lyrics contract missing');
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"),'existing lyrics generation endpoint changed');
assert.doesNotMatch(app,/await\s+postGemini\(\s*['"]\/api\/story-plan['"]/,'separate story-planner API call introduced');
console.log('Stage267 focused writer, Stage266 compatibility, production route and five runtime mirrors passed.');

const htmlFiles=['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html'];
for(const file of htmlFiles){
 const html=fs.readFileSync(path.join(root,file),'utf8');
 assert.ok(html.includes('MelodiDNA 8.5.11 · Stage267'),'visible title/footer version mismatch: '+file);
 assert.ok(html.includes('8.5.11 · Stage267 · Build 110'),'About screen version mismatch: '+file);
 assert.ok(!html.includes('8.5.7 · Stage263'),'stale Stage263 identity remains: '+file);
}
