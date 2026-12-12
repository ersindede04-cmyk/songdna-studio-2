#!/usr/bin/env python3
"""Apply Stage266 human-language-first songwriting to verified Stage265 source."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
targets = [
    root / "app.js",
    root / "www/app.js",
    root / "android-wrapper/app/src/main/assets/app.js",
    root / "android-wrapper/app/src/main/assets/www/app.js",
    root / "android-wrapper/app/src/main/assets-runtime/www/app.js",
]

def replace_function(source, name, replacement):
    start = source.find("function " + name + "(")
    if start < 0:
        raise SystemExit("Missing function: " + name)
    ends = [
        p for p in (
            source.find("\nfunction ", start + 1),
            source.find("\nasync function ", start + 1),
        ) if p >= 0
    ]
    if not ends:
        raise SystemExit("Missing function boundary: " + name)
    return source[:start] + replacement + source[min(ends):]

intent = r'''function buildStage266HumanLanguageFirstArchitecture(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const authority=automaticStoryMode
  ? 'The chosen topic is only a starting point. Find a specific human concern, relationship, choice or moment; do not force a job, location, object or plot.'
  : 'The user’s premise, facts, relationships, events, point of view, language and exclusions are authoritative.';
 return [
  'STAGE266 — HUMAN-LANGUAGE-FIRST SONGWRITING',
  'Read the actual brief, selected primary Music DNA, mood, vocal setup and language. '+authority,
  'PHASE 1 — HUMAN MEANING BEFORE LYRICS: Before composing lines, silently determine what the speaker is genuinely trying to say in ordinary, natural '+language+'. Identify the central feeling or thought, who it concerns, what has happened or is being experienced, and why it matters. Do not rhyme, decorate, invent metaphors or write song sections yet.',
  'PHASE 2 — LIVED HUMAN ANCHOR: Find one or more specific, believable details that belong to this person and situation: a small action, choice, habit, object, exchange, omission, contradiction or remembered moment. Use only details that make sense for the brief. Do not manufacture a cinematic scene or add scenery as filler.',
  'PHASE 3 — SONGWRITING TRANSFORMATION: Shape the meaning into the requested song form. Compress, rearrange and heighten the natural-language source into singable lines, but preserve its actual meaning and human truth. Artistic language is welcome when it makes the thought clearer, sharper or more memorable; never replace meaning with decorative poetry. Rhyme is optional and subordinate.',
  'PHASE 4 — FORM AND EMOTIONAL MOVEMENT: Use causal events only when the brief calls for a story. Otherwise develop through a change in understanding, emotional pressure, contrast, intimacy, energy, voice or perspective. Each section must add or intensify something; do not force a plot, twist, moral or resolution.',
  'ATMOSPHERE AND IMAGE DISCIPLINE: Establish an atmosphere that belongs to the subject and Music DNA. Keep images in a coherent world. Prefer a few motivated details or direct language over a catalogue of sensory images. Avoid stock scenery, stock phrases and interchangeable metaphors.',
  'Do all four phases privately inside the existing lyrics request. Never output the plain-language draft, planning notes, analysis or checklist. Language: '+language+'.'
 ].join('\n');
}'''

writer = r'''function buildStage266HumanLanguageFirstWriterProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
  'STAGE266 — HUMAN-LANGUAGE-FIRST SONGWRITER AND EDITOR',
  'SOURCE OF TRUTH: The song’s meaning must exist in clear, natural human language before it is shaped into lyric lines. Do not begin by chasing rhyme, metaphor, clever wording or a chorus slogan.',
  'MEANING PRESERVATION: Every lyrical transformation must preserve the intended thought, event, relationship, speaker and emotional logic. You may compress, reorder or artistically intensify wording, but do not change what happened or what the speaker means.',
  'NATIVE-LANGUAGE STANDARD: Write idiomatic '+language+' with natural grammar, word order, collocations, references and spoken stress. Ask whether a real person could naturally say the thought. Reject broken syntax, invented expressions, vague filler and words selected only to rhyme.',
  'LIVED DETAIL: Prefer a small, precise human action or detail that reveals character or relationship over generic declarations. Do not add a detail merely because it sounds poetic. Never reduce a person to an occupation, stereotype or plot device.',
  'ARTISTIC TRANSFORMATION: Do not leave the result as prose. Turn the human-language source into concise, musical, emotionally charged lyrics. Use image, metaphor, repetition, sound and rhyme only when they deepen or sharpen the meaning. Direct language can be the strongest line.',
  'PLAIN-LANGUAGE PARAPHRASE TEST: Silently explain each line in ordinary language. If its meaning cannot be stated clearly, repair it or remove it. A listener should not need to invent a meaning to rescue a line.',
  'SUBTRACTION TEST: Silently remove each questionable line. If nothing meaningful is lost in emotion, character, image, event, thought or musical function, it is likely filler; replace it with something purposeful or omit it.',
  'CHORUS INDEPENDENCE TEST: Read the chorus by itself. It must communicate this song’s own central feeling or idea and be memorable without depending on the verses to explain an empty slogan. Keep the hook natural and singable.',
  'ARTISTIC UNITY AND PROGRESSION: Keep one coherent emotional world and a recognisable speaker. Each section should reveal, deepen, contrast or intensify something appropriate to the form. Do not repeat the same thought with different synonyms.',
  'MUSIC DNA AND PROSODY: Preserve the selected primary Music DNA, BPM/groove, requested vocal roles and language. Fit phrase length, syllable density, natural word stress, breath and vowel/consonant flow to the groove without rigid quotas. Text-only fit is not proof of an actual melody or vocal performance.',
  'ONE PASS, ONE CALL: Perform the four phases and editorial tests privately within the existing single lyrics-generation request. No separate planner/API call, no second Gemini request, no score gate, no blocking, no automatic full-song rewrite. Repair only weak passages and retain strong lines.',
  'OUTPUT CONTRACT: Preserve the existing two-part Styles + Lyrics product contract and exact lyric format: TITLE: on the first line, then complete original lyrics with English square-bracket Suno section/performance tags. Return no plain-language draft, plan, analysis, score, checklist, alternatives, prose or third output.'
 ].join('\n');
}'''

for path in targets:
    if not path.is_file():
        raise SystemExit("Missing runtime mirror: " + str(path))
    source = path.read_text(encoding="utf-8")
    source = replace_function(source, "buildStage265HumanIntentArchitecture", intent)
    source = replace_function(source, "buildStage265AdaptiveWriterProtocol", writer)
    source = source.replace(
        "buildStage265HumanIntentArchitecture(c,automaticStoryMode)",
        "buildStage266HumanLanguageFirstArchitecture(c,automaticStoryMode)",
    )
    source = source.replace(
        "buildStage265AdaptiveWriterProtocol(c,automaticStoryMode)",
        "buildStage266HumanLanguageFirstWriterProtocol(c,automaticStoryMode)",
    )
    if "buildStage265HumanIntentArchitecture" in source or "buildStage265AdaptiveWriterProtocol" in source:
        raise SystemExit("Stage265 writer reference remains in " + str(path))
    path.write_text(source, encoding="utf-8")

test = r"""'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '..');
const mirrors = [
  'app.js',
  'www/app.js',
  'android-wrapper/app/src/main/assets/app.js',
  'android-wrapper/app/src/main/assets/www/app.js',
  'android-wrapper/app/src/main/assets-runtime/www/app.js'
];
const app = fs.readFileSync(path.join(root, mirrors[0]), 'utf8');
for (const file of mirrors) {
  assert.equal(fs.readFileSync(path.join(root, file), 'utf8'), app, 'runtime mirror mismatch: ' + file);
}
assert.match(app, /function buildStage266HumanLanguageFirstArchitecture\(c,automaticStoryMode\)/);
assert.match(app, /function buildStage266HumanLanguageFirstWriterProtocol\(c,automaticStoryMode\)/);
assert.doesNotMatch(app, /function buildStage265HumanIntentArchitecture/);
assert.doesNotMatch(app, /function buildStage265AdaptiveWriterProtocol/);
for (const phrase of [
  'HUMAN MEANING BEFORE LYRICS',
  'LIVED HUMAN ANCHOR',
  'SONGWRITING TRANSFORMATION',
  'PHASE 4 — FORM AND EMOTIONAL MOVEMENT',
  'PLAIN-LANGUAGE PARAPHRASE TEST',
  'SUBTRACTION TEST',
  'CHORUS INDEPENDENCE TEST',
  'MEANING PRESERVATION',
  'ONE PASS, ONE CALL',
  'OUTPUT CONTRACT'
]) assert.ok(app.includes(phrase), 'missing Stage266 contract: ' + phrase);
assert.ok(app.includes('buildStage266HumanLanguageFirstArchitecture(c,automaticStoryMode)'));
assert.ok(app.includes('buildStage266HumanLanguageFirstWriterProtocol(c,automaticStoryMode)'));
assert.ok(app.includes("postGemini('/api/lyrics',prompt)"), 'existing lyrics endpoint changed');
assert.ok(!app.includes("await postGemini('/api/story-plan'"), 'separate planner call introduced');
console.log('PASS Stage266 human-language-first protocol, one-call lyrics route and five runtime mirrors.');
"""
(root / "tests/test-stage266-human-language-first.js").write_text(test, encoding="utf-8")

# Keep the Stage265-era compatibility test entry point aligned with the new writer contract.
(root / "tests/test-stage265-adaptive-songwriter.js").write_text(
    "'use strict';\nrequire('./test-stage266-human-language-first.js');\n",
    encoding="utf-8",
)
print("Stage266 patch applied to five runtime mirrors and focused regression tests.")
