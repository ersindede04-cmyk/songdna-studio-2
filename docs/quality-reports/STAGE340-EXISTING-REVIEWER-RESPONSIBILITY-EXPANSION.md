# Stage340 — Existing Reviewer Responsibility Expansion

## Non-negotiable architecture decision

Stage340 does **not** add, replace, rename, remove, merge or demote any reviewer. The established Stage339 actors remain the only review chain and retain every existing responsibility:

1. LYRICMIND — language and lyric craft.
2. Independent Story Editor — narrative causality and story development.
3. Cultural DNA Fit — selected-tradition and cultural accuracy, when applicable.
4. Music Fit — musical usability, vocal delivery and arrangement fit.
5. Final Gemini — evidence adjudication across the four specialist reports; it is not a scoring engine.

Stage340 adds one bounded responsibility to each existing actor. It does not create a sixth motor or an additional audit stage.

## Added responsibility map

### 1. LYRICMIND — phrase-level Turkish naturalness owner

**Existing responsibility retained:** multilingual language quality, lyric craft, grammar, meaning, line-level expression, rhyme/flow and songwriting criteria.

**Additional responsibility:** perform a high-priority phrase-level natural Turkish review when the selected lyric language is Turkish.

Check complete phrases and their surrounding lines, not isolated tokens:
- case suffixes, possessives, person/tense agreement, subject–predicate relation and attachment ambiguity;
- idiomatic collocations, verb-object compatibility, natural word order and reference clarity;
- whether the wording sounds like something a native speaker could plausibly say or sing in this context;
- translated syntax, artificial word combinations, report-like phrasing, empty abstraction and rhyme-led grammatical distortion;
- whether a line is understandable on first hearing.

Do not automatically reject inversion, dialect, slang, ellipsis, poetic compression or deliberate ambiguity. Determine whether the choice is intentional, idiomatic in the selected register and meaningful in context. A grammatically valid line can still be unnatural; a non-standard lyric line can still be artistically valid.

When flagging a phrase, return the exact line, a concise reason, severity, a natural replacement that preserves intended meaning, and (when useful) a second alternative with a different register. Do not rewrite the whole song.

For non-Turkish lyric languages, preserve the existing native-language review and apply the corresponding language-specific naturalness criteria; never apply Turkish morphology rules cross-linguistically.

### 2. Independent Story Editor — believable human voice and action

**Existing responsibility retained:** independent seven-dimension narrative rubric, causal coherence, event progression, conflict development, character motivation, emotional arc, resolution strength and originality/cliché resistance.

**Additional responsibility:** verify that the words, reactions and decisions are believable for this narrator and these characters. Check that:
- a character's line or action follows from their known motive and situation;
- the point of view, relationship, time and emotional register remain stable;
- the story does not explain feelings in unnatural, over-explicit or mechanically report-like sentences;
- a new section adds an event, changed option, consequence or perspective when the song's form calls for development.

This is not a second grammar score. If the story works but a phrase is linguistically awkward, record the story function as valid and let LYRICMIND own the wording issue.

### 3. Cultural DNA Fit — natural register within the selected tradition

**Existing responsibility retained:** source-supported tradition, regional, poetic-form and cultural accuracy. Run only when a selected profile is applicable and supported.

**Additional responsibility:** check whether diction, idiom, address forms, imagery and poetic register sound natural inside the *selected* tradition. Distinguish documented traditional language from invented archaism, decorative dialect, generic folklore language or accidental modern/old-register mixing.

Do not infer a region, dialect, makam, usûl, ritual phrase or cultural practice from a broad genre label. Do not impose traditional diction on modern Trap/Rap or flatten a selected tradition into generic pop language. When not applicable, remain not_applicable; do not manufacture a score.

### 4. Music Fit — prosody without language damage

**Existing responsibility retained:** primary Music DNA fit, tempo and phrase flow, vocal delivery, section/hook structure, transitions, arrangement and ad-lib/melodic emphasis.

**Additional responsibility:** assess whether the *natural wording* can be delivered musically without changing its meaning or damaging Turkish grammar:
- lexical stress and phrase accents;
- syllable density, breath points and long-line delivery;
- vowel/consonant clusters and likely articulation difficulty;
- whether a proposed shortening or repetition preserves the natural phrase;
- whether the chorus is memorable and singable without forced suffix rhymes or unnatural inversions.

Music Fit may propose a rhythmically cleaner alternative, but must not reward broken grammar, unnatural collocations or meaning distortion merely because a line scans more easily. If no natural wording fits the current rhythmic space, report the trade-off rather than silently deforming the language.

### 5. Final Gemini — cross-domain reconciliation

**Existing responsibility retained:** inspect all four reports and complete line ledgers; resolve conflicts with evidence; preserve minority findings; distinguish contradiction from different domain scope, missing evidence and unresolved disagreement; never score, average, normalize or raise specialist scores.

**Additional responsibility:** explicitly reconcile natural-language and musical/story findings line by line. In particular:
- a valid story function does not prove that its wording is natural;
- a grammatically correct phrase does not prove that it sounds idiomatic;
- a musically convenient phrase does not excuse broken language;
- a poetic inversion is not an error solely because it is inverted;
- a cultural-register concern applies only when that tradition is selected and supported.

For every disputed line, preserve each specialist's position and criterion, state whether both findings can be true at different levels, and provide a supported resolution or leave it unresolved. Never use majority vote. Never suppress a valid specialist issue because another specialist gave a higher score.

## Ordered review contract

Keep the established Stage339 sequence and existing request flow. Each existing specialist receives the complete lyrics and selected context, performs its original review plus its new bounded responsibility, and returns its own line-level evidence. The Final Gemini receives the complete specialist reports and reconciles them.

The new duties are added *inside* the existing actors. They are not separate stages, extra Gemini calls, extra endpoints, retry loops, hidden score multipliers or automatic whole-song rewrites.

## Score and correction invariants

- Keep each specialist's rubric and score independent.
- Do not average scores or let one domain compensate for another.
- Do not introduce a composite score or a score bonus for agreement.
- A severe natural-language finding remains visible even if Music Fit or Story Editor scores highly.
- Findings are advisory for the first draft; they do not block generation.
- Preserve the existing two-touch phrase correction: first action applies the proposed wording; the second opens custom wording. The user can edit multiple lines before explicitly starting the full second audit.
- The second audit runs the same existing review chain against the complete edited lyrics.
- Preserve strong original lines; only change a line when there is a specific, evidence-backed weakness.

## Regression and acceptance tests

Stage340 implementation is accepted only when tests verify all of the following:

1. The four existing specialist names, calls, order, schemas and score ownership remain intact.
2. No new specialist, review stage, endpoint or extra Gemini request is introduced.
3. LYRICMIND receives phrase-level naturalness criteria, with Turkish morphology/collocation checks enabled only for Turkish.
4. LYRICMIND distinguishes natural poetic inversion, colloquial usage and deliberate ellipsis from genuine language errors.
5. Independent Story Editor retains its seven narrative dimensions and adds believable voice/action checks without acquiring LYRICMIND's grammar rubric.
6. Cultural DNA Fit adds selected-tradition register checks and remains not_applicable when no supported profile is selected.
7. Music Fit checks stress, breath, syllabic density and articulation without rewarding unnatural grammar or meaning distortion.
8. Final Gemini receives the new findings and reconciles cross-domain disagreements without scoring or majority voting.
9. Independent scores remain unchanged by other reviewers' scores; no averaging or hidden score adjustment appears.
10. Existing two-touch correction and explicit full post-edit re-audit remain functional.
11. Prompt-size limits, single-generation request contract, app/runtime mirrors, release manifests and Android package identity remain valid.
12. Tests include real failure-shaped Turkish examples and positive controls for valid inversion, dialect/colloquial phrasing and genre-appropriate poetic language.

Static tests establish wiring and invariants, not literary improvement. Final quality acceptance requires matched live lyric tests across modern Trap/Rap, Afro House, Pop and at least one selected traditional/Arabesk profile, with blind line-level review and calibrated scores.

## Known failure-shaped Turkish examples for regression fixtures

Use these as examples to test *detection behavior*, not as a fixed blacklist:
- "Haksızlıklar hâlâ canlı" — check whether the collocation is meaningful and idiomatic in context.
- "Soğuk bir mürekkeple imzaladım" — check whether the action and image have a clear, plausible referent.
- "İster kazan, ister kaybet; ben kendi adaletimle sağ kalan" — check syntax, semantic relation and natural predicate construction.
- "Gerçeğim boğazımda, sessizliğim boyumu aştı" — check whether stacked metaphors create a coherent image or obscure meaning.
- "Performansı kusursuz, teknik desen mükemmel, şaşılacak şey" — check whether the register has slipped into an unnatural report-like statement.

Positive controls must include meaningful devrik lyrics, natural spoken Turkish, concise poetic compression, and idiomatic genre-specific traditional language. A test suite that only flags unusual wording would overcorrect the writer and is not acceptable.

## Implementation note

This document defines the Stage340 responsibility contract. Runtime prompt and report wiring must be implemented against the actual Stage339 source package and verified by CI before describing the new duties as active in the APK. Backend deployment and Android release are separate gates; neither is implied by this document.
