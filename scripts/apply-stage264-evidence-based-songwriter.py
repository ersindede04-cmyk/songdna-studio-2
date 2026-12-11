#!/usr/bin/env python3
"""Apply Stage264's evidence-informed songwriter protocol to a Stage263 source archive."""
from pathlib import Path
import hashlib
import sys

root=Path(sys.argv[1])
targets=[
 root/"app.js",
 root/"www/app.js",
 root/"android-wrapper/app/src/main/assets/app.js",
 root/"android-wrapper/app/src/main/assets/www/app.js",
 root/"android-wrapper/app/src/main/assets-runtime/www/app.js",
]
helper=r'''function buildStage264EvidenceBasedSongwriterProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const authority=automaticStoryMode
  ? 'The selected category is only a broad human-experience territory. Discover a particular human truth and original angle; do not default to a profession, workplace, object or location as the subject.'
  : 'The user’s story, facts, relationships, requested events, point of view, language and exclusions are authoritative. Deepen the telling without replacing the premise.';
 return [
  'STAGE264 — EVIDENCE-INFORMED HUMAN SONGWRITER AND EDITOR',
  'CREATIVE AUTHORITY: '+authority,
  'ARTISTIC INTENTION: Find what is emotionally at stake for these particular people. Let feelings emerge through needs, contradictions, choices, gestures, omissions and consequences—not a repeated list of emotion words. Do not manufacture tragedy, conflict, surprise or closure. A quiet recognition can carry a complete song.',
  'SMALL MOMENT → HUMAN MEANING: Choose one or a few precise sensory details only when they locate the listener in this person’s experience or reveal the emotional truth. Sensory detail is a tool, never a quota or inventory. Let verses show the particular moment; let the chorus express why it matters. A plain, direct line may be stronger than an ornamental image.',
  'NARRATIVE AND FORM: Preserve the causal human reality established above, but do not force every song into one plot arc. Adapt scene-setting, tension, section density and progression to the selected genre and song form. Verse 2 must add a new fact, action, response, memory, consequence or perspective when the form calls for development; it must not merely restate Verse 1. Repetition is valid when it gains musical or emotional meaning.',
  'VOICE, DIRECT ADDRESS AND SUBTEXT: Choose first person, direct “you”, or third person according to the relationship and dramatic distance. Address someone directly only when the speaker has a believable reason to speak to them. Let what remains unsaid create tension; do not explain every implication or assign thoughts the user has not supplied.',
  'IMAGE AND METAPHOR DISCIPLINE: Use fresh, understandable images that belong to the same emotional world. A metaphor must sharpen meaning or connect a detail to the character’s inner experience; it must not conceal unclear logic. Not every line needs imagery. Avoid generic slogans, stock metaphors, false proverbs and obscure phrasing used only to appear original.',
  'PROSODY AND MUSIC: Preserve the primary Music DNA, tempo, groove, language and requested vocal roles. Preserve the natural shape and stress of '+language+'. Fit syllable density, phrase length, breath, strong/weak stresses and vowel/consonant flow to the requested groove without imposing a universal syllable count. The words, emotional intention and musical identity should support one another. Text-only fit is a prediction, not proof of an actual melody or vocal performance.',
  'NATIVE-LANGUAGE EDIT — inspect EVERY line: complete natural syntax; clear subject and pronoun references; idiomatic word combinations; coherent image logic; and phrasing a native speaker could say aloud. Repair rhyme-driven word order, false collocations, vague filler and grammatical fragments. Clarity and meaning outrank perfect rhyme.',
  'HOOK, TITLE AND ENDING: The chorus hook must crystallise this song’s particular emotional truth, not merely name its topic. Keep it concise, memorable, complete and singable. Let the title arise from the song’s identity. The final section must deepen, resolve, complicate or deliberately leave open something the song has prepared; do not announce an unearned transformation.',
  'LISTENER-TEST EDIT: Hear the lyric as someone who has never seen the prompt. Can they follow the speaker, relationship and emotional movement? Does each section add or deepen something? Does every distinctive detail earn its place? Is any line present only for rhyme or decoration? Remove or rebuild lines that fail, while preserving the strongest phrases and every user-supplied anchor.',
  'ORIGINALITY: Vary the underlying human situation, relationship dynamic, event, narrator stance and emotional movement—not just nouns or scenery. Use available story memory as a contextual warning, never as a fabricated comparison or a rigid banned-word list. Ordinary life and nature remain available when they genuinely belong.',
  'OUTPUT CONTRACT: keep the existing two-part product contract and exact app format: TITLE: on the first line, then complete original lyrics with English square-bracket Suno section/performance tags. Return no prose, analysis, score, checklist, alternative draft or third output.'
 ].join('\n');
}'''
for p in targets:
 if not p.is_file(): raise SystemExit(f"Missing runtime mirror: {p}")
 s=p.read_text(encoding="utf-8")
 a=s.find("function buildStage263UnifiedSongwriterProtocol(c,automaticStoryMode){")
 if a<0:
  if "function buildStage264EvidenceBasedSongwriterProtocol(c,automaticStoryMode){" in s: continue
  raise SystemExit(f"Stage263 function missing in {p}")
 b=s.find("function buildStage257CreativeWriterDirective(c,automaticStoryMode){",a)
 if b<0: raise SystemExit(f"Stage257 wrapper missing in {p}")
 s=s[:a]+helper+"\n\n"+s[b:]
 s=s.replace("buildStage263UnifiedSongwriterProtocol(c,automaticStoryMode)","buildStage264EvidenceBasedSongwriterProtocol(c,automaticStoryMode)")
 p.write_text(s,encoding="utf-8")

# Keep successor tests aligned with the consolidated live protocol.
p=root/"tests/test-stage263-unified-songwriter.js"
s=p.read_text(encoding="utf-8").replace("buildStage263UnifiedSongwriterProtocol","buildStage264EvidenceBasedSongwriterProtocol")
s=s.replace("'NATIVE-LANGUAGE LINE EDIT','complete and syntactically natural','clear on first hearing','idiomatic collocations','REAL PROGRESSION','DETAIL CONTINUITY','CHORUS AND TITLE','soft signal','not a word blacklist','SIX-PASS SONGWRITING AND EDITORIAL METHOD','SHOW, DO NOT EXPLAIN','beautiful-sounding line','two-part product contract'","'NATIVE-LANGUAGE EDIT','complete natural syntax','clear subject and pronoun references','idiomatic word combinations','SMALL MOMENT → HUMAN MEANING','Verse 2 must add','DIRECT ADDRESS AND SUBTEXT','PROSODY AND MUSIC','Text-only fit is a prediction','LISTENER-TEST EDIT','two-part product contract'")
s=s.replace("Stage263 unified authoring protocol, line-level native-language edit, story progression, hook, motif freedom, five mirrors and unchanged generation contract.","Stage264 evidence-informed songwriter protocol, prosody, sensory selectivity, narrative freedom, line edit, five mirrors and unchanged generation contract.")
p.write_text(s,encoding="utf-8")

p=root/"tests/test-stage257-gemini-creative-writer.js"
s=p.read_text(encoding="utf-8")
s=s.replace("for(const phrase of ['SIX-PASS SONGWRITING AND EDITORIAL METHOD','SHOW, DO NOT EXPLAIN','TITLE AND ARTISTIC IDENTITY','random food, object, shop, time or location','beautiful-sounding line'])assert.ok(app.includes(phrase),'missing '+phrase);","for(const phrase of ['SMALL MOMENT → HUMAN MEANING','PROSODY AND MUSIC','NATIVE-LANGUAGE EDIT','LISTENER-TEST EDIT','OUTPUT CONTRACT'])assert.ok(app.includes(phrase),'missing '+phrase);")
s=s.replace("PASS Stage257: Gemini owns story authorship; paired 32-slot cycle preserved; six-pass editor and artistic title contract wired into production.","PASS Stage257 architecture: Gemini owns story authorship; paired 32-slot cycle preserved; Stage264 evidence-informed editor wired into production.")
p.write_text(s,encoding="utf-8")

(root/"tests/test-stage259-human-centered-runtime.js").write_text('''\\'use strict\\';
const assert=require(\\'node:assert/strict\\');
const fs=require(\\'node:fs\\');
const path=require(\\'node:path\\');
const root=path.resolve(__dirname,\\'..\\');
const mirrors=[\\'app.js\\',\\'www/app.js\\',\\'android-wrapper/app/src/main/assets/app.js\\',\\'android-wrapper/app/src/main/assets/www/app.js\\',\\'android-wrapper/app/src/main/assets-runtime/www/app.js\\'];
const app=fs.readFileSync(path.join(root,mirrors[0]),\\'utf8\\');
for(const file of mirrors) assert.equal(fs.readFileSync(path.join(root,file),\\'utf8\\'),app,\\'runtime mirror mismatch: \\'+file);
assert.doesNotMatch(app,/function buildStage259HumanCenteredSongwritingDirective/);
assert.match(app,/function buildStage258NarrativeArchitecture\\\\(c,automaticStoryMode\\\\)/);
assert.match(app,/function buildStage264EvidenceBasedSongwriterProtocol\\\\(c,automaticStoryMode\\\\)/);
for(const phrase of [\\'ARTISTIC INTENTION\\',\\'SMALL MOMENT → HUMAN MEANING\\',\\'VOICE, DIRECT ADDRESS AND SUBTEXT\\',\\'LISTENER-TEST EDIT\\']) assert.ok(app.includes(phrase),\\'Human-centred principle not represented in consolidated Stage264 writer: \\'+phrase);
assert.ok(app.includes("postGemini(\\'/api/lyrics\\',prompt)"));
assert.ok(!app.includes("await postGemini(\\'/api/story-plan\\'"));
console.log(\\'PASS Stage259 human-centred principles retained in the consolidated Stage264 writer; no duplicate prompt layer.\\');
''',encoding="utf-8")

(root/"tests/test-stage262-story-progression-directive.js").write_text('''\\'use strict\\';
const assert=require(\\'node:assert/strict\\');
const fs=require(\\'node:fs\\');
const path=require(\\'node:path\\');
const root=path.resolve(__dirname,\\'..\\');
const mirrors=[\\'app.js\\',\\'www/app.js\\',\\'android-wrapper/app/src/main/assets/app.js\\',\\'android-wrapper/app/src/main/assets/www/app.js\\',\\'android-wrapper/app/src/main/assets-runtime/www/app.js\\'];
const source=fs.readFileSync(path.join(root,mirrors[0]),\\'utf8\\');
for(const file of mirrors) assert.equal(fs.readFileSync(path.join(root,file),\\'utf8\\'),source,\\'runtime mirror mismatch: \\'+file);
assert.match(source,/function buildStage258NarrativeArchitecture\\\\(c,automaticStoryMode\\\\)/);
assert.match(source,/function buildStage264EvidenceBasedSongwriterProtocol\\\\(c,automaticStoryMode\\\\)/);
assert.doesNotMatch(source,/function buildStage259HumanCenteredSongwritingDirective/);
assert.doesNotMatch(source,/function buildStage262StoryProgressionDirective/);
assert.ok(source.includes(\\'buildStage258NarrativeArchitecture(c,automaticStoryMode),\\'));
assert.ok(source.includes(\\'buildStage264EvidenceBasedSongwriterProtocol(c,automaticStoryMode)\\'));
assert.ok(source.includes("postGemini(\\'/api/lyrics\\',prompt)"));
assert.ok(!source.includes("await postGemini(\\'/api/story-plan\\'"));
console.log(\\'PASS Stage262 progression requirements remain represented in the consolidated Stage264 writer; no duplicate Stage259/262 layers.\\');
''',encoding="utf-8")

(root/"tests/test-stage264-evidence-based-songwriter.js").write_text('''\\'use strict\\';
const assert=require(\\'node:assert/strict\\');
const fs=require(\\'node:fs\\');
const path=require(\\'node:path\\');
const root=path.resolve(__dirname,\\'..\\');
const mirrors=[\\'app.js\\',\\'www/app.js\\',\\'android-wrapper/app/src/main/assets/app.js\\',\\'android-wrapper/app/src/main/assets/www/app.js\\',\\'android-wrapper/app/src/main/assets-runtime/www/app.js\\'];
const app=fs.readFileSync(path.join(root,mirrors[0]),\\'utf8\\');
for(const file of mirrors) assert.equal(fs.readFileSync(path.join(root,file),\\'utf8\\'),app,\\'runtime mirror mismatch: \\'+file);
assert.match(app,/function buildStage258NarrativeArchitecture\\\\(c,automaticStoryMode\\\\)/);
assert.match(app,/function buildStage264EvidenceBasedSongwriterProtocol\\\\(c,automaticStoryMode\\\\)/);
assert.doesNotMatch(app,/function buildStage263UnifiedSongwriterProtocol/);
const start=app.indexOf(\\'function buildStage264EvidenceBasedSongwriterProtocol\\');
const end=app.indexOf(\\'function buildStage257CreativeWriterDirective\\',start);
const directive=app.slice(start,end);
for(const phrase of [\\'SMALL MOMENT → HUMAN MEANING\\',\\'sensory detail is a tool, never a quota\\',\\'do not force every song into one plot arc\\',\\'DIRECT ADDRESS AND SUBTEXT\\',\\'PROSODY AND MUSIC\\',\\'natural shape and stress\\',\\'Text-only fit is a prediction\\',\\'NATIVE-LANGUAGE EDIT\\',\\'clarity and meaning outrank perfect rhyme\\',\\'LISTENER-TEST EDIT\\',\\'ORIGINALITY\\',\\'two-part product contract\\']) assert.ok(directive.toLowerCase().includes(phrase.toLowerCase()),\\'Missing Stage264 principle: \\'+phrase);
assert.ok(directive.includes(\\'+language+\\'));
const wrapperStart=app.indexOf(\\'function buildStage257CreativeWriterDirective\\');
const wrapperEnd=app.indexOf("$('aiGenerate').type='button'",wrapperStart);
const wrapper=app.slice(wrapperStart,wrapperEnd);
assert.ok(wrapper.includes(\\'buildStage258NarrativeArchitecture(c,automaticStoryMode)\\'));
assert.ok(wrapper.includes(\\'buildStage264EvidenceBasedSongwriterProtocol(c,automaticStoryMode)\\'));
assert.ok(app.includes("postGemini(\\'/api/lyrics\\',prompt)"));
assert.ok(!app.includes("await postGemini(\\'/api/story-plan\\'"));
console.log(\\'PASS Stage264 research-informed writer is wired into the existing lyric route; five runtime mirrors and output contract preserved.\\');
''',encoding="utf-8")

# Method note embedded in the packaged source.
doc='''# Stage264 — Evidence-Based Human Songwriter Method

**Base:** MelodiDNA 8.5.7 / Stage263. Runtime change replaces the Stage263 writer layer in the existing prompt wrapper; Stage258 human-story authority, existing lyric route, two-output contract, Render Stage252 and Android identity are preserved.

## Evidence translated into craft

- Alberhasky & Durkee (2024) analysed 12,280 lyrics and a 2,823-song hits subset. They found recurring scene-setting, progression and mid-song cognitive tension, with genre differences. This is a descriptive pattern, not a universal plot rule. We test progression where appropriate without forcing one arc. DOI: 10.1371/journal.pone.0303188.
- Berklee Online songwriting pedagogy recommends concrete sensory details in verses and a chorus that articulates why the moment matters. We use selective details, never sensory quotas or decorative inventories. Sources: Andrea Stolpe, *How to Use Sensory Language in Song Lyrics* and *Song Lyrics: Writing with Small Moments*.
- Berklee's Pat Pattison describes prosody as the alignment of song elements with central emotion and idea. We preserve natural language stress, breath, phrase length and groove; text-only fit remains a prediction until audio is heard. Source: *Prosody in Music and Songwriting*.
- Psycholinguistic research shows readers retrieve conceptual metaphors in poetry, but does not prove that more or obscure metaphors improve lyrics. Use fresh, comprehensible images. Rasse, Onysko & Citron (2020), DOI 10.1017/langcog.2019.47.
- Tanberg, Yeung & Fernandes (2025) report temporal and emotional alignment between song cues and evoked autobiographical memories. Use memory cues only when they belong to the character or user-provided story; never invent personal facts. DOI 10.3758/s13421-025-01717-w.
- Schiavio et al. (2025) compared writer self-ratings, expert raters and computational measures. Keep model diagnostics separate from blinded human evaluation. DOI 10.1177/20592043251364625.
- BMI professional craft guidance supports story payoff, listener comprehension and rigorous rewriting; it is not controlled experimental proof.

## Stage264 writing method

1. Understand user intention, facts, relationships, language and exclusions.
2. Find the particular human truth and distinctive angle; do not manufacture drama.
3. Build only the causal human reality the chosen song form needs.
4. Select a few sensory details that reveal character or meaning; no quota.
5. Give sections distinct functions. Verse 2 adds new information or perspective when appropriate; repetition is valid when it gains meaning.
6. Choose point of view and direct address according to the relationship; use subtext without obscuring basic meaning.
7. Use coherent, understandable images; not every line needs a metaphor.
8. Align natural language stress, syllable density, breath and phrasing with primary Music DNA. Do not claim actual vocal fit without audio.
9. Edit every line for native syntax, idiom, clear reference, semantic logic and singability. Meaning outranks perfect rhyme.
10. Hear the lyric as a first-time listener; remove decorative lines, generic hooks and unearned endings while preserving strong phrases and user anchors.

## Runtime and validation

This replaces the Stage263 writer layer; it is not a third prompt layer. Stage258 remains active. No new planning route, extra generation call, score gate or automatic full-song rewrite is added. Render Stage252 and package identity remain unchanged.

Engineering tests prove prompt wiring and mirror integrity only. Literary quality requires six new paired prompts, identical settings, anonymised/randomised Stage263 and Stage264 outputs, independent ratings across story coherence, naturalness, originality, emotional credibility, artistry, progression, hook/title, text-based prosody and Music DNA fit. Keep first drafts separate from edited outputs. Six samples are a directional pilot, not statistical proof. Actual singability requires rendered-audio listening.

## References

- Alberhasky & Durkee (2024), PLOS ONE, DOI 10.1371/journal.pone.0303188.
- Schiavio et al. (2025), Music and Science, DOI 10.1177/20592043251364625.
- Tanberg et al. (2025), Memory & Cognition, DOI 10.3758/s13421-025-01717-w.
- Rasse, Onysko & Citron (2020), Language and Cognition, DOI 10.1017/langcog.2019.47.
- Berklee Online: https://online.berklee.edu/takenote/how-to-use-sensory-language-in-lyrics/ ; https://online.berklee.edu/takenote/small-moments-write-the-song/ ; https://online.berklee.edu/takenote/prosody-in-music-and-songwriting/ ; https://online.berklee.edu/takenote/direct-address-in-songwriting-writing-lyrics-that-feel-like-conversations/.
- BMI: https://www.bmi.com/advice/tips-for-writing-a-great-story-song ; https://www.bmi.com/advice/the_art_of_rewriting_songs.
'''
(root/"docs/quality/Stage264-Evidence-Based-Human-Songwriter-Method.md").write_text(doc,encoding="utf-8")

digests={hashlib.sha256(p.read_bytes()).hexdigest() for p in targets}
if len(digests)!=1: raise SystemExit("Five runtime mirrors are not byte-identical")
print("PASS Stage264 source patch; five runtime mirrors identical.")
