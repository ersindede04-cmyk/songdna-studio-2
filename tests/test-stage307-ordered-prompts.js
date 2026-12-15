'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const build=global.buildStage288CompletePromptSynthesis;
test('actual Gemini prompt follows the exact priority order',()=>{
 const p=build({userStoryRequest:'Two friends repair a damaged friendship',primaryMusicDna:'Melodic Rap / Hip-Hop / R&B',language:'Turkish'},true);
 const order=['1. USER BRIEF','2. PRIMARY MUSIC DNA','3. LANGUAGE AND MEANING','4. DISTINCTIVE HUMAN IDEA','5. CONCRETE DETAILS AND MOTIF CONTROL','6. SONG FORM AND HOOK','7. PROSODY AND DELIVERY','8. RESTRAINED EDITORIAL CRAFT'];
 let previous=-1;for(const item of order){const i=p.indexOf(item);assert.ok(i>previous,item);previous=i;}
});
test('genre-specific presets remain distinct and primary DNA stays authoritative',()=>{
 const afro=build({primaryMusicDna:'Organic Afro House',language:'English'},false);
 const trap=build({primaryMusicDna:'Modern Trap / Drill',language:'English'},false);
 const melodic=build({primaryMusicDna:'Emotional Trap',language:'English'},false);
 const boom=build({primaryMusicDna:'Boom Bap / Soul Hip-Hop',language:'English'},false);
 assert.match(afro,/short, breathable, groove-led phrases/);assert.match(afro,/call-and-response/);
 assert.match(trap,/direct, conversational phrasing/);assert.match(melodic,/selective melodic imagery/);
 assert.match(boom,/grounded observations/);assert.match(trap,/Secondary styles are layers, not replacements/);
});
test('language-specific naturalness is explicit and Turkish lexical support stays conditional',()=>{
 const tr=build({primaryMusicDna:'Turkish Pop',language:'Turkish'},false);
 const en=build({primaryMusicDna:'Pop',language:'English'},false);
 assert.match(tr,/contemporary idiomatic Turkish/);assert.match(en,/Do not transfer Turkish or English language rules/);
});
test('objects are optional and motif repetition is semantic soft guidance, not a ban',()=>{
 const p=build({primaryMusicDna:'Melodic Trap',language:'Turkish'},true);
 assert.match(p,/Objects, places, weather and sensory details are allowed, but none is required/);
 assert.match(p,/surface-level prop swaps/);assert.match(p,/soft originality cue, never as a ban/);
});
test('story progression is genre-sensitive; groove-led songs are not forced into plot checklists',()=>{
 const p=build({primaryMusicDna:'Organic Afro House',language:'Turkish'},true);
 assert.match(p,/do not force every verse to introduce a new event/i);
 assert.match(p,/compact motif, meaningful repetition, call-and-response/);
 assert.match(p,/optional grounding/);
});
test('automatic and user-requested story modes remain separate',()=>{
 assert.match(build({primaryMusicDna:'Turkish Pop'},true),/AUTOMATIC STORY MODE/);
 const p=build({primaryMusicDna:'Turkish Pop',userStoryRequest:'A sibling relationship'},false);
 assert.match(p,/USER STORY MODE/);assert.match(p,/Do not override the user’s request with an automatic theme/);
});
test('five runtime mirrors and package identity are synchronized',()=>{
 const files=['stage288-complete-prompt-synthesis.js','www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets-runtime/www/stage288-complete-prompt-synthesis.js'];
 const c=files.map(f=>fs.readFileSync(path.join(root,f)));for(const x of c.slice(1))assert.deepEqual(x,c[0]);
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE307.json'),'utf8'));
 assert.equal(m.package_stage,307);assert.equal(m.application_version,'8.5.50');assert.equal(m.android_version_code,150);
 assert.equal(m.application_id,'com.songdna.studio');assert.equal(m.preserved.render_deployed,false);
});
