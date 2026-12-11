#!/usr/bin/env python3
"""Stage257: let Gemini author coherent stories; apply the six-pass human songwriter brief."""
from pathlib import Path
import hashlib, sys

root = Path(sys.argv[1]).resolve()
generator = r''' function generateCreativeDirection(domain='modern'){
  const nextNumber=readCycleCount()+1;
  const cyclePosition=(nextNumber-1)%CYCLE_LENGTH;
  const pairIndex=Math.floor(cyclePosition/2);
  const isLove=cyclePosition%2===1;
  const category=NON_LOVE_CATEGORIES[pairIndex];
  const theme=isLove?LOVE_SUBTHEMES[pairIndex]:category;
  return {
   theme,isLove,themeType:isLove?'love':'non-love',
   category:isLove?'Aşk hikâyesi':category,pairedCategory:category,
   categoryId:'family-'+(pairIndex+1),pairIndex:pairIndex+1,
   cycleNumber:nextNumber,cycleLength:CYCLE_LENGTH,cycleSlot:cyclePosition+1,
   domain:domain==='traditional'?'traditional':'modern',
   topic:theme,
   storyBrief:'CREATIVE TERRITORY ONLY — NOT A PREWRITTEN PLOT. Cycle slot '+(cyclePosition+1)+'/32. Category: '+category+'. '+
    (isLove?'This is a LOVE story: romantic love must be the central human relationship and shape the actual events.':'This is a NON-ROMANTIC story: do not make romantic love the central subject.')+
    ' Theme direction: '+theme+'. Gemini is the story author: invent one original, internally coherent human premise, characters, setting, event, motivation, conflict only if natural, emotional movement and earned ending. Do not treat this category as a required scene, profession, object, location or plot template. Do not combine unrelated items from separate lists.',
   creativeAuthorship:'gemini'
  };
 }
'''
engine_files=[p for p in root.rglob('story-diversity-engine.js') if not any(x in p.parts for x in ('checkpoints','node_modules','.git'))]
if len(engine_files)<4: raise SystemExit('Expected all distributed story-diversity-engine.js files.')
for p in engine_files:
    s=p.read_text(encoding='utf-8')
    if 'function generateCreativeDirection(' not in s:
        anchor=" function guidance(topic,domain='modern')"
        if anchor not in s: raise SystemExit('Story engine insertion point changed: '+str(p))
        s=s.replace(anchor,generator+anchor,1)
    if 'generateCreativeDirection,generate,guidance' not in s:
        old='read,readCycleCount,families,remember,choose,generate,guidance,'
        if old not in s: raise SystemExit('Story engine export list changed: '+str(p))
        s=s.replace(old,'read,readCycleCount,families,remember,choose,generate,generateCreativeDirection,guidance,',1)
    p.write_text(s,encoding='utf-8')

apps=[root/'app.js',root/'www/app.js',root/'android-wrapper/app/src/main/assets/app.js',root/'android-wrapper/app/src/main/assets/www/app.js',root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
if any(not p.is_file() for p in apps): raise SystemExit('One or more app.js runtime mirrors are missing.')
directive=r'''function buildStage257CreativeWriterDirective(c,automaticStoryMode){
 const storyAuthority=automaticStoryMode
  ? 'The supplied category is only a broad creative territory, NOT a prewritten plot. You own the story. Invent a coherent and distinctive human situation from scratch; choose people, setting, event, motivation, tension and ending because they belong together. Do not force a role, place, object, profession, event, conflict, twist or ending from a random component list. Do not make every category follow the same beginning-conflict-twist-reconciliation formula.'
  : 'The user story brief is authoritative. Preserve its central meaning, people, relationships, events, point of view and requested outcome. Add only connective details that make this exact story work; never replace it with an unrelated plot.';
 return [
  'STAGE257 — HUMAN SONGWRITER, STORY AUTHOR AND LITERARY EDITOR (FINAL CREATIVE PRIORITY)',
  'Work as an experienced songwriter, poet and music-production editor. Do not behave like a keyword assembler or checklist generator. Create a song that feels authored by a perceptive human being.',
  'STORY AUTHORSHIP: '+storyAuthority,
  'First identify the emotional core and the real human question. Establish who wants what, why it matters, what changes and what the listener should understand by the end. Every action needs a believable motive; every consequence must grow from what happened before. Keep narrator, relationships, time, place and character knowledge consistent. Conflict and twist are optional; never manufacture drama to fill a template.',
  'SIX-PASS SONGWRITING AND EDITORIAL METHOD:',
  '1. EMOTIONAL CORE AND MUSIC-DNA FIT: keep one truthful emotional centre. Let the selected Music DNA shape phrasing, vocal energy, rhythmic density and arrangement, not dictate an unrelated subject or stereotype. Preserve explicit musical selections.',
  '2. NATURAL LANGUAGE AND RESTRAINT: write natively in '+String(c.language||'the selected language')+'. Use idiomatic syntax, precise verbs and words a real person in this situation could plausibly say or sing. Remove translated constructions, awkward inversions, false collocations, fake proverbs, over-ornament and forced metaphors. Refined language must not become childish or flat; natural language must not become a diary of routine actions.',
  '3. SHOW, DO NOT EXPLAIN: let actions, dialogue, gestures, meaningful distance, sound and a few precise details carry the feeling. Do not list scenery, jobs, food, objects or daily chores to simulate realism. A detail earns its place only when it reveals character, advances the event or deepens the central emotion. Suggest rather than explain.',
  '4. REPETITION AND RHYME: remove stock phrases, generic AI imagery, empty repetitions and slogans. Never bend meaning or grammar to rhyme. Keep repetition only when it has a clear musical or emotional purpose.',
  '5. RHYTHM, STRESS AND SINGABILITY: shape each line for natural pronunciation, word stress, breath and the selected groove. Repair lines that feel crowded, limp, awkward or difficult to sing. Do not impose a rigid syllable count unless the selected tradition requires it.',
  '6. SECTION-TO-SECTION DEVELOPMENT: each section must add a new scene, action, revelation, choice or emotional change. The chorus must crystallize this song’s own emotional truth, not a generic slogan or plot summary. A bridge should deepen or change the meaning when useful. The ending must feel earned; it may remain open if that is truer.',
  'TITLE AND ARTISTIC IDENTITY: choose the title only after the story and chorus have a clear identity. It must arise from the distinctive emotional centre, decisive image, meaningful phrase or central idea. Do not name the song after a random food, object, shop, time or location merely because it appears in a scene. Such a title is acceptable only when that element carries real narrative or emotional weight and is memorable in the chorus or story. Avoid childish, cute, advertising-like, novelty-single or nursery-rhyme impressions. Title, chorus and story must feel like parts of the same work.',
  'FINAL INTERNAL EDIT: read the complete song as one work. Remove any beautiful-sounding line that contributes nothing to story, character, emotion, image or musical movement. Repair contradictions and unexplained jumps. Preserve strong lines and all user-supplied anchors. Do not add an explanatory critique or quality score.',
  'OUTPUT CONTRACT: return exactly the existing app format: TITLE: on the first line, then complete original lyrics with English square-bracket Suno section/performance tags. No prose, analysis, checklist, alternate draft or third output field.'
 ].join('\\n');
}'''
for p in apps:
    s=p.read_text(encoding='utf-8')
    old="if(engine?.generate){activeAutoStorySeed=engine.generate(domain);return activeAutoStorySeed.topic;}"
    new="if(engine?.generateCreativeDirection){activeAutoStorySeed=engine.generateCreativeDirection(domain);return activeAutoStorySeed.topic;}if(engine?.generate){activeAutoStorySeed=engine.generate(domain);return activeAutoStorySeed.topic;}"
    if old in s: s=s.replace(old,new,1)
    elif new not in s: raise SystemExit('Automatic topic selector changed: '+str(p))
    if 'function buildStage257CreativeWriterDirective(' not in s:
        anchor="$('aiGenerate').type='button';$('aiGenerate').onclick=async(event)=>"
        if anchor not in s: raise SystemExit('Generation handler insertion point changed: '+str(p))
        s=s.replace(anchor,directive+'\n\n'+anchor,1)
    start=s.find('let storyPlan=null,storyReview=null;')
    end=s.find("const data=await postGemini('/api/lyrics',prompt);",start)
    if start<0 or end<0: raise SystemExit('Automatic synthetic story-plan block changed: '+str(p))
    replacement=r'''// Stage257: legacy postGemini('/api/story-plan') is intentionally bypassed; Gemini now authors the coherent plot inside the existing /api/lyrics request.
if(automaticStoryMode){
 const seed=activeAutoStorySeed||{};
 const expectedThemeType=seed.isLove?'love':'non-love';
 if(seed.themeType!==expectedThemeType)throw new Error('Hikâye kategorisi 32 üretimlik sırayla uyuşmuyor. Döngü ilerletilmedi.');
 currentContext.storyDomain=currentContext.storyDomain||'modern';
 currentContext.approvedStoryPlan=null;
 currentContext.storyDiversityScore=null;
 currentContext.autoStorySeed={...seed,creativeAuthorship:'gemini',storyBrief:seed.storyBrief||('CREATIVE TERRITORY ONLY: '+String(seed.theme||seed.category||'original human story')+'. Gemini must invent a coherent story from scratch; do not force unrelated scene components.')};
 prompt=buildGeminiInstructionEnvelope('lyrics',currentContext,makeLyricsPrompt(currentContext)+'\n\n'+buildStage257CreativeWriterDirective(currentContext,true));
 $('aiStatus').textContent='Hikâye kategorisi seçildi. Karakterleri, olayları ve anlatı akışını Gemini özgün biçimde kuruyor…';
}else{
 currentContext.approvedStoryPlan=null;currentContext.autoStorySeed=null;currentContext.storyDiversityScore=null;
 prompt=buildGeminiInstructionEnvelope('lyrics',currentContext,makeLyricsPrompt(currentContext)+'\n\n'+buildStage257CreativeWriterDirective(currentContext,false));
 $('aiStatus').textContent='Kendi hikâye isteğin korunarak Gemini şarkı sözlerini oluşturuyor…';
}
'''
    s=s[:start]+replacement+s[end:]
    p.write_text(s,encoding='utf-8')

p=root/'tests/test-stage198-story-planner-contract.js'
if p.is_file():
    s=p.read_text(encoding='utf-8')
    s=s.replace("assert.match(app,/planFromSeed/,'automatic 32-slot plan is built from the selected story seed');","assert.match(app,/generateCreativeDirection/,'automatic story production passes only a creative category to Gemini');")
    s=s.replace("assert.match(app,/local planner|client-owned 32-slot cycle/i,'the immutable Stage198 story-plan endpoint is bypassed for the new client-owned schedule');","assert.match(app,/generateCreativeDirection/,'automatic category rotation is local and Gemini authors the plot');")
    s=s.replace("assert.match(app,/storyPlan\\.themeType!==expectedThemeType/);\nassert.match(app,/storyPlan\\.themeType!==expectedThemeType/);","assert.match(app,/seed\\.themeType!==expectedThemeType/);\nassert.match(app,/currentContext\\.approvedStoryPlan=null/);")
    s=s.replace("assert.match(diversity,/THEME TYPE: \\$\\{seed\\.themeType\\}/);\nassert.match(diversity,/MANDATORY ROMANTIC STORY/);\nassert.match(diversity,/MANDATORY NON-ROMANTIC STORY/);","assert.match(diversity,/generateCreativeDirection/);\nassert.match(diversity,/CREATIVE TERRITORY ONLY — NOT A PREWRITTEN PLOT/);")
    p.write_text(s,encoding='utf-8')
p=root/'tests/test-stage237-story-architecture.js'
if p.is_file():
    s=p.read_text(encoding='utf-8')
    s=s.replace("assert.match(app,/planFromSeed/);","assert.match(app,/generateCreativeDirection/);assert.match(app,/buildStage257CreativeWriterDirective/);assert.match(app,/currentContext\\.approvedStoryPlan=null/);")
    s=s.replace("assert.match(app,/32 üretimlik hikâye sırasına uygun/);","assert.match(app,/Hikâye kategorisi seçildi/);")
    s=s.replace("assert.match(app,/postGemini\\('\\/api\\/story-plan'/,'legacy endpoint is documented but not required by automatic 32-slot flow');","assert.doesNotMatch(app,/await postGemini\\('\\/api\\/story-plan'/,'automatic story generation no longer sends a synthetic plan to the legacy endpoint');")
    p.write_text(s,encoding='utf-8')

test=r''' 'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const files=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const app=fs.readFileSync(path.join(root,files[0]),'utf8');
for(const file of files)assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror '+file+' must match');
assert.match(app,/generateCreativeDirection\(domain\)/);
assert.match(app,/currentContext\.approvedStoryPlan=null/);
assert.match(app,/buildStage257CreativeWriterDirective\(currentContext,true\)/);
assert.match(app,/buildStage257CreativeWriterDirective\(currentContext,false\)/);
assert.doesNotMatch(app,/planFromSeed/);
for(const phrase of ['SIX-PASS SONGWRITING AND EDITORIAL METHOD','SHOW, DO NOT EXPLAIN','TITLE AND ARTISTIC IDENTITY','random food, object, shop, time or location','beautiful-sounding line'])assert.ok(app.includes(phrase),'missing '+phrase);
assert.match(app,/TITLE: on the first line, then complete original lyrics/);
const source=fs.readFileSync(path.join(root,'story-diversity-engine.js'),'utf8');
const store=new Map(),sandbox={localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,String(v))},Math,Date,Set,JSON};sandbox.globalThis=sandbox;vm.runInNewContext(source,sandbox);
const engine=sandbox.SongDnaStoryDiversityEngine;assert.equal(typeof engine.generateCreativeDirection,'function');
for(let i=0;i<32;i++){const seed=engine.generateCreativeDirection('modern');assert.equal(seed.cycleSlot,i+1);assert.equal(seed.isLove,i%2===1);assert.equal(seed.themeType,i%2===1?'love':'non-love');assert.equal(seed.creativeAuthorship,'gemini');for(const key of ['role','place','trigger','conflict','turn','ending','emotionalMode','outcomeType','narrativeForm'])assert.equal(seed[key],undefined,'must not preselect '+key);engine.remember(seed.topic,'delivered lyric '+i,seed);}
assert.equal(engine.readCycleCount(),32);assert.equal(engine.generateCreativeDirection('modern').cycleSlot,1);
console.log('PASS Stage257: Gemini owns story authorship; paired 32-slot cycle preserved; six-pass editor and artistic title contract wired into production.');
'''
(root/'tests/test-stage257-gemini-creative-writer.js').write_text(test.lstrip(),encoding='utf-8')
for group in (apps,engine_files):
    if len({hashlib.sha256(p.read_bytes()).hexdigest() for p in group})!=1: raise SystemExit('Runtime copies are not byte-identical.')
print('PASS Stage257 runtime patch applied to every app.js and story-diversity-engine.js copy.')
