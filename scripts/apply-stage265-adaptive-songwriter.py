#!/usr/bin/env python3
"""Apply Stage265 adaptive songwriter protocol to verified Stage264 source."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
targets = [
 root/"app.js", root/"www/app.js",
 root/"android-wrapper/app/src/main/assets/app.js",
 root/"android-wrapper/app/src/main/assets/www/app.js",
 root/"android-wrapper/app/src/main/assets-runtime/www/app.js"
]
def replace_function(source, name, replacement):
 start=source.find("function "+name+"(")
 if start<0: raise SystemExit("Missing function: "+name)
 ends=[p for p in (source.find("\nfunction ",start+1),source.find("\nasync function ",start+1)) if p>=0]
 if not ends: raise SystemExit("Missing function boundary: "+name)
 return source[:start]+replacement+source[min(ends):]

intent = r'''function buildStage265HumanIntentArchitecture(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const authority=automaticStoryMode
  ? 'The selected category is a starting territory, not a plot or a required object, job or location. Discover a particular human angle.'
  : 'The user’s stated premise, facts, relationships, events, point of view, language and exclusions are authoritative.';
 return [
  'STAGE265 — ADAPTIVE HUMAN-INTENT ARCHITECTURE',
  'FIRST READ THE ACTUAL USER BRIEF, selected Music DNA, mood, vocal setup and language. Do not invent missing personal facts. '+authority,
  'PRIVATE FORM RECOGNITION: Identify the dominant song form from the brief: causal story, character portrait, intimate vignette, confession/address, dialogue or duet, memory, celebration/dance, comedy/irony, protest/social observation, or a natural hybrid. Do not announce this classification.',
  'MATCH THE FORM: For a causal story, establish who is involved, what matters, what specific action/event changes the situation and what follows. For a portrait, confession, dance track, comic song or atmosphere-led piece, build progression through revelation, emotional turns, contrast, energy, voice or perspective instead. Never force a plot, conflict, twist, lesson or tidy ending where the form does not need one.',
  'HUMAN CENTRE: Find the particular human truth, desire, contradiction, relationship or lived moment that makes this song matter. Keep the speaker, relationship, timeline and cause/effect intelligible. A small believable moment can carry more weight than an invented dramatic event.',
  'ATMOSPHERE DESIGN: Choose a dominant emotional atmosphere that belongs to this subject and Music DNA. Maintain it with selective details, rhythm and diction. Change the atmosphere only when the lyric earns a real emotional or dramatic turn. Do not default to weather, scenery or a familiar cinematic mood.',
  'IMAGE WORLD: Use details and metaphors from a coherent world when they clarify the human experience. Choose a few meaningful details, or none when direct language is stronger. Never add sensory or poetic images to meet a quota; do not mix unrelated metaphor systems.',
  'SECTION PURPOSE: Give each section a distinct job appropriate to the chosen form. A later verse may add a fact, consequence, memory, response or perspective; a non-narrative song may instead deepen the feeling, vary the energy or sharpen the central statement. Repetition is welcome when it gains musical or emotional force.',
  'Do this reasoning silently within the existing lyrics request. Do not output a plan, extra section, score or explanation. Language: '+language+'.'
 ].join('\n');
}'''

writer = r'''function buildStage265AdaptiveWriterProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
  'STAGE265 — ADAPTIVE SONGWRITER AND INDEPENDENT LINE EDITOR',
  'PRIORITY ORDER: Preserve user intent and facts first; write complete, natural and meaningful language second; serve the recognised song form and emotional centre third; then refine imagery, atmosphere, hook and musical phrasing. Rhyme never outranks meaning or grammar.',
  'ADAPTIVE CRAFT CHOICE: Based on this particular brief, privately choose the TWO most important craft strengths to lead with from: artistic unity, meaningful narrative, character voice, emotional credibility, atmosphere, image originality, image coherence, word choice, concise expression, humour, tension, section development, memorable hook and prosody. Let the other qualities remain standards, not competing quotas. Do not force every song to maximise every dimension at once.',
  'NATIVE-LANGUAGE TRUTH: Write as a skilled native-language songwriter, not as translated prose. Every line must have natural syntax, idiomatic word combinations, clear references and a meaning a first-time listener can understand. Preserve the natural stress and spoken shape of '+language+'. Reject invented collocations, broken grammar, vague filler and rhyme-driven word order.',
  'ARTISTIC UNITY: Keep one recognisable emotional centre, speaker and world. Each image, detail, section and stylistic choice must serve the song’s particular intention. Prefer a direct line over decoration when directness is stronger.',
  'IMAGERY AND ORIGINALITY: Be specific rather than merely unusual. Use fresh, understandable images grounded in the person, event or emotional world. Avoid stock phrases, transferable slogans, false proverbs, unrelated metaphors and novelty for novelty’s sake. Vary the human situation and point of view, not just scenery and nouns.',
  'ATMOSPHERE: Make the lyric’s diction, detail, pacing and emotional temperature agree with its intended atmosphere and selected Music DNA. Do not confuse variety with random mood changes. A shift must be motivated by the song.',
  'FORM AND HOOK: Give each section a clear purpose. The chorus should crystallise this song’s own emotional idea in a concise, singable and memorable phrase. Do not make every chorus a slogan. A title should feel inevitable after hearing the lyric.',
  'PROSODY: Preserve primary Music DNA, BPM/groove, requested vocal roles and language. Fit phrase length, syllable density, natural stress, breath and vowel/consonant flow to the groove without a universal syllable quota. Text-only fit is predictive, not proof of an actual melody or vocal performance.',
  'ONE EDITORIAL PASS: Before returning, read every line as a first-time listener and a native-language editor. Check meaning, causal or emotional continuity, image logic, atmosphere, section purpose, natural speech and singability. Repair only what fails; retain the strongest original lines. Do not add a second generation request or rewrite the whole song automatically.',
  'OUTPUT CONTRACT: preserve the existing two-part product contract and exact app format: TITLE: on the first line, then complete original lyrics with English square-bracket Suno section/performance tags. Return no plan, analysis, score, checklist, alternatives, prose or third output.'
 ].join('\\n');
}'''

for p in targets:
 if not p.is_file(): raise SystemExit("Missing runtime mirror: "+str(p))
 s=p.read_text(encoding="utf-8")
 s=replace_function(s,"buildStage258NarrativeArchitecture",intent)
 s=replace_function(s,"buildStage264EvidenceBasedSongwriterProtocol",writer)
 s=s.replace("buildStage258NarrativeArchitecture(c,automaticStoryMode)","buildStage265HumanIntentArchitecture(c,automaticStoryMode)")
 s=s.replace("buildStage264EvidenceBasedSongwriterProtocol(c,automaticStoryMode)","buildStage265AdaptiveWriterProtocol(c,automaticStoryMode)")
 if "buildStage258NarrativeArchitecture" in s or "buildStage264EvidenceBasedSongwriterProtocol" in s:
  raise SystemExit("Legacy writer reference remains in "+str(p))
 p.write_text(s,encoding="utf-8")

test = r"""'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const mirrors=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'];
const app=fs.readFileSync(path.join(root,mirrors[0]),'utf8');
for(const file of mirrors) assert.equal(fs.readFileSync(path.join(root,file),'utf8'),app,'runtime mirror mismatch: '+file);
assert.match(app,/function buildStage265HumanIntentArchitecture\(c,automaticStoryMode\)/);
assert.match(app,/function buildStage265AdaptiveWriterProtocol\(c,automaticStoryMode\)/);
assert.doesNotMatch(app,/function buildStage258NarrativeArchitecture/);
assert.doesNotMatch(app,/function buildStage264EvidenceBasedSongwriterProtocol/);
for(const phrase of ['PRIVATE FORM RECOGNITION','Never force a plot','ATMOSPHERE DESIGN','IMAGE WORLD','ADAPTIVE CRAFT CHOICE','TWO most important craft strengths','NATIVE-LANGUAGE TRUTH','Rhyme never outranks meaning or grammar','ONE EDITORIAL PASS','OUTPUT CONTRACT']) assert.ok(app.includes(phrase),'missing: '+phrase);
assert.ok(app.includes('buildStage265HumanIntentArchitecture(c,automaticStoryMode)'));
assert.ok(app.includes('buildStage265AdaptiveWriterProtocol(c,automaticStoryMode)'));
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"));
assert.ok(!app.includes("await postGemini('/api/story-plan'"));
console.log('PASS Stage265 adaptive songwriter protocol, one-call route and five runtime mirrors.');
"""
(root/"tests/test-stage265-adaptive-songwriter.js").write_text(test,encoding="utf-8")

# Retire version-specific Stage257–264 assertions that intentionally target replaced layers.
# Keep the same focused regression contract as the single source of truth.
for legacy in [
 "test-stage257-gemini-creative-writer.js",
 "test-stage258-causal-story.js",
 "test-stage259-human-centered-runtime.js",
 "test-stage262-story-progression-directive.js",
 "test-stage263-unified-songwriter.js",
 "test-stage264-evidence-based-songwriter.js"
]:
 (root/"tests"/legacy).write_text(
  "'use strict';\\nrequire('./test-stage265-adaptive-songwriter.js');\\n",
  encoding="utf-8"
 )

