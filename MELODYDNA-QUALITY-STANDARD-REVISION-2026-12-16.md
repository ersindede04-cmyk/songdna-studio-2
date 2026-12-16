# MelodiDNA Quality Standard Revision — Natural Language & Story Craft
**Date:** 2026-12-16  
**Stage:** 325  
**Branch:** `stage325-natural-turkish-expression-governance`  
**Status:** Quality-governance revision; runtime code changes are not included in this document.

## 1. Purpose

This revision responds to the latest lyric evaluations, especially **BAŞKA BİR SÖZ** (Turkish Pop, editorial score 6.5/10; natural-language score 6.5/10), and the repeated observation that story diversity is improving faster than natural expression.

The goal is not to make every lyric plain or conversational. The goal is to prevent artificial wording while preserving poetic freedom, genre identity, emotional depth, and singability.

## 2. Governing order

Apply the existing songwriting architecture in this order:

1. **Stage270 — editorial craft:** meaning first; natural phrasing; grammar and causal consistency; fit to melody, stress, breath and rhythm; rhyme last.
2. **Stage302 — story architecture:** character, desire, obstacle, consequential event, change and decision/outcome.
3. **Stage303 — semantic story diversity:** vary the human situation across event, relationship, conflict, choice, stakes, outcome, narrative lens and point of view. Do not treat prop changes as story diversity.
4. **Stage279 — genre adaptation:** adapt diction, phrasing, energy and poetic density to the selected primary genre without allowing secondary influences to override it.
5. **Final editorial audit:** check every line for natural language, meaning, context, progression and singability.

These are complementary responsibilities, not a requirement to add a new Gemini call for each stage.

## 3. Mandatory natural-language rule

### 3.1 Core rule

Use natural, living language that a fluent native speaker could plausibly say or sing in the given emotional and genre context.

Do not use a word, collocation, phrase or sentence merely because it sounds poetic, rhymes, fills a rhythmic slot or appears literary. If the expression feels constructed rather than genuinely meant, rewrite it.

This rule applies to every supported lyric language. Judge naturalness according to that language's own native usage; do not translate Turkish examples literally into other languages.

### 3.2 What must be corrected

Correct any line that contains one or more of the following:

- Unnatural word combinations or collocations.
- Grammatically possible but semantically implausible constructions.
- Metaphors whose components do not form a coherent image.
- Abstract or ornate wording that obscures the intended emotion.
- Inverted syntax used only to force rhyme or meter.
- Filler words, awkward repetitions or incomplete clauses added to fit rhythm.
- A rhyme-led phrase that changes or weakens the intended meaning.
- A line that sounds like a slogan, explanation or generic moral rather than this character's own voice.

Do not repair only one word when the sentence structure itself is the problem. Rebuild the whole line when needed.

### 3.3 What must not be prohibited

- Do not ban metaphor, poetic language, inversion, dialect, colloquial speech or unusual imagery categorically.
- Do not flatten all genres into everyday prose.
- Do not remove a distinctive phrase solely because it is uncommon; retain it when its meaning is clear, contextually earned and natural in the song's artistic register.
- Do not force every line to sound like ordinary conversation. Lyrics may be heightened, but they must remain intelligible and emotionally credible.

### 3.4 Mandatory line-level test

For every lyric line, ask:

1. Would a native speaker plausibly express this thought this way in this context?
2. Is the meaning immediately understandable without the writer's private explanation?
3. Do the words naturally belong together?
4. Does the image or metaphor make coherent sense?
5. Is the line serving the character, story, emotion, hook or musical phrasing?
6. Has rhyme or rhythm distorted the sentence?

If a line fails because of artificial wording, unclear meaning or broken collocation, revise it before delivery. Preserve lines that pass; do not rewrite the whole song unnecessarily.

## 4. Story quality standard

The five story questions remain a planning scaffold, not a quality guarantee:

- Who is the character?
- What do they want?
- What stands in their way?
- What consequential event changes the situation?
- What do they understand, decide or do by the end?

A complete story must also show causal progression. The character's decision should arise from something that happens, not merely from a theme being explained.

### Section functions

- **Verse 1:** establish a specific human situation, character perspective and tension.
- **Pre-chorus:** intensify the unresolved question or emotional pressure; do not merely restate Verse 1.
- **Chorus:** express the song's central emotional truth in memorable, singable language; avoid summarizing the plot or delivering a generic lesson.
- **Verse 2:** introduce a consequential development, new information, changed action or new cost. Do not paraphrase Verse 1.
- **Bridge:** change perspective, reveal a truth, raise the stakes or make the decisive emotional turn. Do not repeat the chorus thesis with new metaphors.
- **Outro:** provide a purposeful final image, decision or emotional release; avoid generic promises and abstract closure.

Objects and settings are allowed when they characterize someone, cause or reveal an event, alter a relationship, or carry a necessary emotional meaning. They must not be inserted merely to decorate a scene. Do not replace one repeated prop with another and call that originality.

## 5. Genre and prosody

- Preserve the user's selected primary genre and main song language.
- Apply secondary genres only as selectable musical layers.
- Match diction and poetic density to the primary genre.
- Preserve natural stress, breath, syllable flow and singability.
- Determine the intended meaning first; shape it to melody and rhythm next; use rhyme last.
- Do not sacrifice natural Turkish or another language's native phrasing for a forced rhyme.

## 6. Editorial repair policy

- Run the natural-language audit within the existing generation/editorial workflow wherever possible.
- Do not add a separate Gemini call solely to repeat the same audit if the existing call can perform it.
- Do not introduce a new delivery gate, motif-triggered retry loop or automatic full-song rewrite.
- Repair only the affected lines or sections; preserve successful story choices, character voice, hooks and user intent.
- A low numeric quality score remains a diagnostic signal and does not block initial lyric delivery.
- Section-level rewrite remains targeted and user-directed.

## 7. Evaluation rubric update

Continue the established eight-dimension evaluation, but make natural-language defects explicit and observable:

1. Native naturalness and idiomatic expression.
2. Story and character coherence.
3. Semantic originality and story diversity.
4. Emotional credibility and impact.
5. Section progression and causal development.
6. Chorus identity and memorability.
7. Prosody, singability and line flow.
8. Primary-genre fit.

A line with an artificial collocation, unclear semantic construction or rhyme-driven distortion must be recorded as a concrete defect, not hidden inside a broad “style” score. Do not inflate scores for a complete five-question outline if the lyric itself remains unnatural or static.

## 8. Evidence and baseline — 2026-12-16

Latest seven evaluated songs:

| Song | Score |
|---|---:|
| DENGE | 6.8 |
| SON KARAR | 6.6 |
| BAŞKA BİR SÖZ | 6.5 |
| EMANET | 6.4 |
| AĞIRLIK | 6.2 |
| YARIM KALAN BAVUL | 6.1 |
| BAŞKA BİR GÜN | 5.9 |
| **Average** | **6.36** |

The most recent song demonstrates a broader story premise (achievement pressure and father–child relationship), but its natural-language score remains 6.5/10. Examples identified for correction include semantically strained or artificial phrases such as “Ben şimdi başka bir yarındayım” and “Dürüstlüğün ağırlığı, en büyük kazancım, bittim”; stronger natural lines such as “Zirve soğukmuş baba, yanında sen yoksan” should be preserved.

These scores are editorial estimates based on text, not audio or vocal-performance measurements.

## 9. Token-efficiency observation

Four reported sessions used 18, 15, 12 and 9 Gemini calls, with total tokens of 111,280; 92,799; 74,377; and 55,468 respectively. Average input per call remained approximately 5.8k tokens in all four sessions.

This indicates that reducing call count reduces total usage, while the per-call context payload has not materially shrunk. Therefore:

- Prefer concise, consolidated instructions over repeating the same rules in multiple prompts.
- Reuse already-established story and quality data where the current workflow safely supports it.
- Do not remove a quality check merely to reduce tokens.
- Measure both lyric quality and token use before accepting an optimization.

## 10. Validation plan

Use the next five lyric tests to validate this revision across different primary genres.

Record for each test:
- Overall editorial score and all eight dimension scores.
- Natural-language score and exact examples of unnatural lines.
- Whether Verse 2 and Bridge add genuine development.
- Whether the story differs semantically from recent songs.
- Whether the primary genre and language remain intact.
- Gemini call count, input tokens, output tokens and total tokens.

Success means fewer artificial expressions and stronger section progression without reducing story originality, genre fit or singability. Do not declare success from one song or from lower token usage alone.

## 11. Scope boundary

This document revises the durable quality standard only. It does not claim that runtime prompts, backend code, APKs or production behavior have already been changed. Implementation should follow after the current prompt ownership and call sequence are inspected, and should avoid adding redundant calls or changing unrelated stages.
