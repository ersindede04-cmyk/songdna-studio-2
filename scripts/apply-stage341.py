#!/usr/bin/env python3
"""Stage341: strengthen natural spoken language, memorable hook/chorus and genre-aware flow on verified Stage340 source."""
from pathlib import Path
import json, shutil, sys
R=Path(sys.argv[1]).resolve()

def read(rel): return (R/rel).read_text(encoding='utf-8')
def write(rel,s):
 p=R/rel; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(s,encoding='utf-8')
def replace_once(rel,old,new,label):
 s=read(rel); n=s.count(old)
 if n!=1: raise SystemExit(f'{label} anchor mismatch in {rel}: {n}')
 write(rel,s.replace(old,new,1))

prompt='stage288-complete-prompt-synthesis.js'
replace_once(prompt,
 "'5. FORM AND HOOK: Give the chorus one specific, memorable thought that is singable—not a plot summary or explanation. Keep the hook concise enough to remember; avoid question chains and generic life lessons.',",
 "'5. FORM AND HOOK: Give the chorus one song-specific, memorable, singable anchor—not a plot summary or explanation. Surrounding lines must deepen or turn it; avoid generic slogans and competing thesis statements.',",
 'Stage307 hook/chorus upgrade')
replace_once(prompt,
 "'8. FINAL CHECK: Check POV, time, cause/effect, meaning and singable flow. Repair only supported gaps; open endings are valid. Return lyrics only.'",
 "'8. FINAL CHECK: STAGE341 — read aloud; identify one repeatable hook; fit stress, density and breath to BPM/primary DNA. No fixed syllable/rhyme quota. Preserve POV/cause; open endings valid.'",
 'Stage307 final language hook and flow gates')

lyric='lyrics-coherence-engine.js'
replace_once(lyric,
 "IDIOMATIC LANGUAGE EVIDENCE: For Turkish, assess the complete phrase, not isolated words. A line must communicate a coherent thought in natural spoken word order with idiomatic collocations. Flag wording that requires the listener to silently repair syntax, supply a missing relationship or guess an opaque image; do not mistake intentional metaphor or ambiguity for an error. Rhyme never validates unnatural wording.",
 "IDIOMATIC LANGUAGE EVIDENCE: For Turkish, assess the complete phrase, not isolated words. A line must communicate a coherent thought in natural spoken word order with idiomatic collocations. Apply a read-aloud test: would a real speaker in this narrator’s position naturally say this phrase, or must the listener silently repair its syntax, word choice, suffix, collocation or missing relationship? Flag only the latter. Do not mistake intentional metaphor, poetic compression or ambiguity for an error. Rhyme never validates unnatural wording.\n\nHOOK AND CHORUS EDITORIAL TEST: Identify the exact line or short phrase that acts as the chorus anchor. It must be distinctive to this song, naturally phrased, emotionally central and easy to retain. The surrounding chorus should deepen, answer or transform that anchor, not repeat its explanation. A chorus that states the theme but has no memorable line is not yet a strong hook. Do not force a slogan or pop structure when the selected Music DNA calls for a cyclical motif, call-and-response or another form.",
 'LYRICMIND read-aloud and hook audit')
replace_once(lyric,
 "(6) AD-LIB / MELODIC SPACE: assess whether ad-libs and vocal emphasis are intentional, section-aware and suitable for the selected Music DNA; silence is preferable to decorative filler.",
 "(6) AD-LIB / MELODIC SPACE: assess whether ad-libs and vocal emphasis are intentional, section-aware and suitable for the selected Music DNA; silence is preferable to decorative filler. (7) HOOK IDENTITY: quote the exact chorus anchor; if no distinctive, repeatable, song-specific line exists, flag it rather than awarding hook credit for a merely clear summary. (8) SPOKEN NATURALNESS: catch lines that are grammatically plausible but not idiomatic, naturally sayable or coherent when heard aloud.",
 'LYRICMIND hook and spoken naturalness checks')
replace_once(lyric,
 "Search especially for unnatural native-language collocations, wrong word choice, broken syntax, semantic contradictions, unclear metaphors, forced rhyme, repeated filler, weak story causality, object-led plotting that substitutes props for human action, and lines that do not advance the song.",
 "Search especially for unnatural native-language collocations, wrong word choice, broken syntax, phrases that do not sound naturally sayable aloud, semantic contradictions, unclear metaphors, forced rhyme, repeated filler, weak story causality, object-led plotting that substitutes props for human action, a chorus without a distinctive repeatable hook, and lines that do not advance the song.",
 'Final Gemini hook and natural phrasing audit')

music='music-fit-engine.js'
replace_once(music,
 "P1 LONG-LINE FLOW: inspect syllable density, natural stress, breath points and singable phrasing at the selected BPM; do not claim certainty without audio. P1 CHORUS HOOK: verify that the chorus has a musically memorable central hook and is not overloaded with long, hard-to-sing lines.",
 "P1 LONG-LINE FLOW: inspect syllable density, natural lexical stress, phrase grouping, breath points, pause placement and singable landing points at the selected BPM; do not claim certainty without audio. Do not impose a fixed syllable count: judge whether the line can ride the selected groove naturally and whether density changes are intentional. P1 CHORUS HOOK: identify the exact musical anchor phrase, not merely the chorus topic. Verify that it is concise, repeatable, rhythmically distinctive and supported by surrounding lines; a clear but prose-like chorus without a memorable anchor must not receive high hook-fit credit. P1 GENRE-AWARE CADENCE: for cyclical Afro House assess motif return, rhythmic breathing room and meaningful call/response; for Emotional/Melodic Trap assess melodic phrase shape, space around sustained textures, natural sung-rap cadence and 808-friendly line density; for rap-led forms assess internal rhythm, stress placement and bar-to-bar momentum. These are contextual checks, not fixed templates.",
 'Music Fit genre-aware cadence and hook check')
replace_once(music,
 "MANDATORY LINE-BY-LINE MUSIC FIT LEDGER: inspect every nonblank line for phrasing density, breath/stress plausibility, rhythmic flow at the selected BPM, vocal delivery, hook/section function and compatibility with the PRIMARY Music DNA.",
 "MANDATORY LINE-BY-LINE MUSIC FIT LEDGER: inspect every nonblank line for phrasing density, natural spoken/sung stress, breath and pause plausibility, rhythmic flow at the selected BPM, vocal delivery, hook/section function and compatibility with the PRIMARY Music DNA. Also assess whether adjacent lines create a natural cadence rather than a sequence of disconnected fragments. A line can be grammatically correct yet musically awkward; report that only as a Music Fit issue and do not turn it into a language correction.",
 'Music Fit line-level groove ledger')



# Stage341 P1: every repair suggestion and every generated image stays inside the song's own semantic world.
context_rule = """CONTEXT-LOCKED EDITORIAL SUGGESTIONS — P1:
Reconstruct the song-specific context before proposing a replacement: actual topic, story plan, opening event, protagonist, relationships, conflict, point of view, chronology, scene, atmosphere, emotional progression and neighboring lines. A replacement is valid only if it belongs naturally to THIS song and performs the same local semantic role as the quoted words. Preserve the same referent, action, relationship, narrative fact, scene and emotional temperature unless the verified defect itself is that element. Do not insert a merely meaningful synonym, generic poetic phrase, unrelated object, new character, new location, new event, new motive or a different semantic domain. Do not replace a scene-specific word with an attractive but unrelated word. Check the candidate against the preceding and following lines and the whole-song story map. If no context-faithful, idiomatic repair is clearly better, leave suggested_replacement empty; never invent a correction to fill a quota. Context relevance outranks novelty, rhyme and decorative wording."""
replace_once(lyric,
 "HOOK AND CHORUS EDITORIAL TEST:",
 context_rule+"\\n\\nHOOK AND CHORUS EDITORIAL TEST:",
 "LYRICMIND context-locked suggestion policy")
replace_once(lyric,
 "For every issue, cite an exact quote and physical line number, concise story-specific reason, severity/confidence and one optional localized repair only when safe.",
 "For every issue, cite an exact quote and physical line number, concise story-specific reason, severity/confidence and one optional localized repair only when safe. STORY-BOUND REPAIR: preserve the same protagonist, relationship, event, conflict, action, point of view, chronology and scene. Do not introduce a new prop, person, location, event, motive or resolution merely to make the replacement sound poetic. Prefer an empty suggestion over a semantically unrelated one.",
 "Independent Story Editor context lock")
replace_once(music,
 "Report only concrete issues tied to selected context.",
 "Report only concrete issues tied to selected context. CONTEXT-LOCKED MUSIC REPAIRS: a rhythm, flow or hook suggestion may shorten, reorder or reshape phrasing only while preserving the same concrete meaning, subject, action, scene, protagonist, point of view and emotional intent. Do not replace story-specific words with unrelated words just to improve cadence or rhyme. Keep the same semantic role and vocabulary field; if a musically smoother alternative changes the story, leave the suggestion empty.",
 "Music Fit semantic preservation")
cultural='cultural-dna-fit-engine.js'
replace_once(cultural,
 "Do not rewrite the song. Provide optional localized repair suggestions only for verified issues.",
 "Do not rewrite the song. Provide optional localized repair suggestions only for verified issues. CULTURAL SUGGESTION CONTEXT LOCK: any proposed word must be supported by the selected documented tradition AND fit the song's actual topic, scene, narrator, relationships and emotional atmosphere. Never insert a regional term, instrument, ritual, dialect word or traditional image merely to make the lyric appear culturally authentic. Preserve the original story and semantic role; if no source-supported, topic-relevant repair exists, leave the suggestion empty.",
 "Cultural DNA Fit topic grounding")
replace_once(lyric,
 "The replacement must preserve meaning, story, narrator, tense, point of view, voice and primary genre. Do not rewrite unrelated lines or the full song.",
 "The replacement must preserve meaning, story, narrator, tense, point of view, voice and primary genre. CONTEXT-LOCK: verify it against the supplied topic, story event, protagonist, relationships, conflict, scene, atmosphere, emotional progression and neighboring lines. It must remain inside the same semantic world and perform the same narrative function; reject unrelated nouns, props, settings, characters, events or generic poetic filler even when fluent. Do not rewrite unrelated lines or the full song.",
 "Final Gemini contextual adjudication")
replace_once(lyric,
 "STORY / USER INTENT: \${c.userStoryRequest||c.theme||c.songTheme||''}\\\\n\\\\nSPECIALIST REPORTS",
 "STORY / USER INTENT: \${c.userStoryRequest||c.theme||c.songTheme||''}\\\\nTOPIC / SCENE / MOOD / ATMOSPHERE: \${JSON.stringify({topic:c.creativeTopic||c.theme||c.songTheme||'',event:c.creativeStory||'',narrativeForm:c.creativeNarrative||'',mood:c.creativeMood||c.emotion||'',atmosphere:c.creativeAtmosphere||'',storyPlan:c.editorialStory?.storyBlueprint||null})}\\\\n\\\\nSPECIALIST REPORTS",
 "Final Gemini authoritative story context")
replace_once(prompt,
 "'Use human experience, thought, behaviour, relationship or choice as the source of originality. Add a concrete detail only when it genuinely reveals character, advances the moment or carries emotion.',",
 "'Use human experience, thought, behaviour, relationship or choice as the source of originality. Add a concrete detail only when it genuinely reveals character, advances the moment or carries emotion.',\\\\n    'SCENE-BOUND WORD CHOICE — STAGE341: Build vocabulary from the user’s actual topic and selected story arc. Every image, noun, verb and phrase must belong to the established scene, character, action, relationship, conflict, atmosphere or emotional progression, or have a clear metaphorical function that strengthens them. Do not fill lines with merely meaningful but interchangeable words. Do not invent props, settings or plot events as decorative detail. Preserve artistic metaphor and ambiguity only when they deepen the same subject.',",
 "active writer scene-bound vocabulary")

mirrors=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www']
for name in [prompt,lyric,music,cultural]:
 for d in mirrors: shutil.copy2(R/name,R/d/name)

g='android-wrapper/app/build.gradle.kts'; s=read(g)
if s.count('versionCode = 181')!=1 or s.count('versionName = "8.5.81"')!=1: raise SystemExit('Stage340 Gradle identity mismatch')
write(g,s.replace('versionCode = 181','versionCode = 182',1).replace('versionName = "8.5.81"','versionName = "8.5.82"',1))

manifest=json.loads(read('BUILD_MANIFEST.json'))
if manifest.get('stage')!=340 or manifest.get('version')!='8.5.81': raise SystemExit('Stage340 manifest identity mismatch')
manifest['stage']=341; manifest['version']='8.5.82'
manifest['phase_label']='Strengthen natural spoken language, song-specific hook/chorus writing and genre-aware vocal flow while preserving Stage340 architecture'
manifest.setdefault('android',{}).update({'version_code':182,'version_name':'8.5.82','target_version_name':'8.5.82','configured_version_name':'8.5.82'})
manifest['stage341_quality_upgrade']={
 'base':'verified 8.5.81 Stage340 source artifact',
 'natural_spoken_language_gate':True,
 'song_specific_hook_recall_gate':True,
 'chorus_anchor_and_development_gate':True,
 'genre_aware_bpm_flow_and_breath_gate':True,
 'fixed_syllable_or_rhyme_quota':False,
 'four_specialist_scores_independent':True,
 'final_gemini_scoring':False,
 'new_generation_api_calls':0,
 'automatic_full_song_rewrite':False,
 'low_score_blocks_initial_delivery':False,
 'render_deployed':False
}
manifest['changes']=(manifest.get('changes') or [])+[
 'Stage341: strengthen the active Gemini writer contract with a spoken-language read-aloud test, a song-specific hook recall test, chorus-anchor development and genre-aware BPM/flow/breath guidance.',
 'Stage341: extend LYRICMIND checks for idiomatic spoken phrasing and exact hook identity; keep Music Fit responsible for BPM, cadence, breath, groove and musical hook function.',
 'Stage341: preserve the Stage340 story architecture, object neutrality, API guards, independent specialist scores and non-scoring Final Gemini adjudication.'
]
for d in ['.','www','android-wrapper','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www']:
 write(f'{d}/BUILD_MANIFEST.json',json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')

pkg=json.loads(read('BUILD_PACKAGE_MANIFEST_STAGE340.json'))
pkg['package_stage']=341; pkg['application_version']='8.5.82'; pkg['android_version_code']=182
pkg['stage341_quality_upgrade']=manifest['stage341_quality_upgrade']
pkg['generation_contract']={**pkg.get('generation_contract',{}),
 'natural_spoken_language':'read aloud; reject unidiomatic collocations, unnatural word order and rhyme-led phrasing',
 'hook':'one distinctive, repeatable, song-specific chorus anchor; surrounding lines deepen or turn it',
 'flow':'genre-aware cadence, natural stress, breath and pause at selected BPM; no fixed syllable quota'}
pkg['release_change']='Stage341 strengthens natural spoken language, memorable hook/chorus writing and genre-aware vocal flow on the verified Stage340 source.'
for d in ['.','www','android-wrapper','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www']:
 write(f'{d}/BUILD_PACKAGE_MANIFEST_STAGE341.json',json.dumps(pkg,ensure_ascii=False,indent=2)+'\n')

for rel in ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']:
 s=read(rel)
 old='8.5.81 · Stage340 · Build 181'
 if s.count(old)!=1: raise SystemExit(f'About identity mismatch in {rel}: {s.count(old)}')
 write(rel,s.replace(old,'8.5.82 · Stage341 · Build 182',1))

t='tests/test-stage340-active-writer-contract.js'; s=read(t)
s=s.replace("assert.equal(m.stage,340);assert.equal(m.version,'8.5.81');assert.equal(m.android.version_code,181);","assert.equal(m.stage,341);assert.equal(m.version,'8.5.82');assert.equal(m.android.version_code,182);")
s=s.replace("assert.equal(pkg.package_stage,340);","assert.equal(pkg.package_stage,341);")
s=s.replace("assert.match(g,/versionCode = 181/);assert.match(g,/versionName = \"8\\.5\\.81\"/);","assert.match(g,/versionCode = 182/);assert.match(g,/versionName = \"8\\.5\\.82\"/);")
s=s.replace("'BUILD_PACKAGE_MANIFEST_STAGE340.json'","'BUILD_PACKAGE_MANIFEST_STAGE341.json'")
write(t,s)

for test_file in (R/'tests').glob('test-*.js'):
 t=test_file.read_text(encoding='utf-8')
 t=t.replace('BUILD_PACKAGE_MANIFEST_STAGE340.json','BUILD_PACKAGE_MANIFEST_STAGE341.json')
 t=t.replace('8.5.81','8.5.82').replace(r'8\.5\.81',r'8\.5\.82')
 t=t.replace('versionCode = 181','versionCode = 182').replace('version_code,181','version_code,182').replace('android_version_code,181','android_version_code,182')
 t=t.replace('stage,340','stage,341').replace('stage:340','stage:341').replace('stage, 340','stage, 341').replace('stage,340)','stage,341)')
 t=t.replace('package_stage,340','package_stage,341').replace('package_stage, 340','package_stage, 341')
 t=t.replace('Stage340 · Build 181','Stage341 · Build 182').replace('Stage340','Stage341')
 t=t.replace('one specific, memorable thought','one song-specific, memorable, singable anchor')
 t=t.replace('one specific, memorable thought that is singable','one song-specific, memorable, singable anchor')
 t=t.replace('Keep the hook concise enough to remember','repeatable hook')
 t=t.replace('one song-specific, memorable, singable anchor that is singable','one song-specific, memorable, singable anchor')
 t=t.replace('Check POV, time, cause/effect','Preserve POV/cause')
 t=t.replace('Preserve POV and causality','Preserve POV/cause')
 t=t.replace('/repeatable anchor/','/repeatable hook/')
 test_file.write_text(t,encoding='utf-8')

test=r'''
'use strict';
const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),path=require('node:path');
const root=path.resolve(__dirname,'..');
require(path.join(root,'stage288-complete-prompt-synthesis.js'));
const W=globalThis;
const L=require(path.join(root,'lyrics-coherence-engine.js'));
const M=require(path.join(root,'music-fit-engine.js'));
require(path.join(root,'stage315-editorial-story-engine.js'));
require(path.join(root,'stage287-compact-human-songwriting.js'));
test('active writer prompt contains natural spoken-language and song-specific hook gates',()=>{
 const p=W.buildStage307OrderedPrompt({language:'Turkish',primaryMusicDna:'Emotional Trap, Melodic Rap, Cloud Rap',bpm:105});
 assert.match(p,/STAGE341 — read aloud/);assert.match(p,/identify one repeatable hook/);assert.match(p,/fit stress, density and breath to BPM/);
 assert.match(p,/one song-specific, memorable, singable anchor/);assert.match(p,/avoid generic slogans/);
});
test('LYRICMIND checks read-aloud naturalness and exact chorus anchor',()=>{
 const p=L.buildAuditPrompt({language:'Turkish',dna:'Emotional Trap',bpm:105},'[Verse 1]\nBir şey değişti içimde\n[Chorus]\nBeni benden alan ne?');
 assert.match(p,/read-aloud test/);assert.match(p,/HOOK AND CHORUS EDITORIAL TEST/);assert.match(p,/exact line or short phrase/);assert.match(p,/SPOKEN NATURALNESS/);
});
test('Music Fit owns groove, BPM, breath and musical hook function',()=>{
 const p=M.buildAuditPrompt({dna:'Organic Afro House',style:'Organic Afro House',bpm:105,mainVoice:'Turkish lead vocals'},'[Verse 1]\nBir akşam daha\n[Chorus]\nDön bana, dön bana');
 assert.match(p,/GENRE-AWARE CADENCE/);assert.match(p,/motif return/);assert.match(p,/natural lexical stress/);assert.match(p,/exact musical anchor phrase/);assert.match(p,/fixed syllable count/);
});
test('Stage340 story and four-engine score ownership remain intact',()=>{
 const lyric=fs.readFileSync(path.join(root,'lyrics-coherence-engine.js'),'utf8');
 const music=fs.readFileSync(path.join(root,'music-fit-engine.js'),'utf8');
 assert.match(lyric,/STORY CAUSALITY — FIVE-POINT REVIEW/);assert.match(lyric,/OUTCOME EVIDENCE/);
 assert.match(music,/This is NOT a language-quality score/);assert.match(music,/do not see or infer LYRICMIND or Cultural DNA Fit scores/);
 assert.match(lyric,/DO NOT SCORE/);
});
test('all runtime mirrors, manifests and Android identity match Stage341',()=>{
 const dirs=['www','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www'];
 for(const f of ['stage288-complete-prompt-synthesis.js','lyrics-coherence-engine.js','music-fit-engine.js','index.html','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE341.json']){
  const b=fs.readFileSync(path.join(root,f));for(const d of dirs)assert.deepEqual(fs.readFileSync(path.join(root,d,f)),b,d+'/'+f);
 }
 const m=JSON.parse(fs.readFileSync(path.join(root,'BUILD_MANIFEST.json'),'utf8'));assert.equal(m.version,'8.5.82');assert.equal(m.stage,341);assert.equal(m.android.version_code,182);
 const p=JSON.parse(fs.readFileSync(path.join(root,'BUILD_PACKAGE_MANIFEST_STAGE341.json'),'utf8'));assert.equal(p.package_stage,341);assert.equal(p.application_version,'8.5.82');
 const g=fs.readFileSync(path.join(root,'android-wrapper/app/build.gradle.kts'),'utf8');assert.match(g,/versionCode = 182/);assert.match(g,/versionName = "8\.5\.82"/);
});
'''
write('tests/test-stage341-natural-language-hook-flow.js',test)

doc='''# Stage341 — Natural Language, Hook, Chorus and Flow Upgrade

## Verified base

Built on the exact source ZIP produced by the successful Stage340 / 8.5.81 / versionCode 181 workflow artifact. Stage329 / 8.5.72 is not used as the base.

## Changes

- Active Gemini lyric writer: adds a spoken-language read-aloud gate, a song-specific hook recall gate, a chorus anchor/development test, and genre-aware flow/breath guidance.
- LYRICMIND: checks idiomatic phrasing in full context and requires the reviewer to identify the exact chorus hook instead of rewarding a generic thematic summary.
- Music Fit: owns BPM, groove, phrase density, natural stress, breath/pause placement, cadence and musical hook function. Adds genre-aware Afro House and Emotional/Melodic Trap checks without fixed syllable quotas.
- Cultural DNA Fit retains its separate source-grounded cultural responsibility. Independent specialist scores remain separate; Final Gemini remains non-scoring.

## Preserved

Stage340 story causality, human-first writing, object neutrality, API guards, two-touch phrase editing, runtime mirrors, low-score advisory behavior, one lyric generation request and no automatic full-song rewrite.

## Release

- Version: 8.5.82
- Stage: 341
- Android versionCode: 182
- Application ID: com.songdna.studio
- Render: unchanged / not deployed
'''
write('docs/quality-reports/STAGE341-NATURAL-LANGUAGE-HOOK-CHORUS-FLOW.md',doc)
print('PASS Stage341 overlay applied')