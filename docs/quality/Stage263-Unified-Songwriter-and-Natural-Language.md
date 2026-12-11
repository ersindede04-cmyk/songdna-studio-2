# Stage263 — Unified Songwriter and Natural-Language Craft

**Product:** MelodiDNA  
**Target release:** 8.5.7 / Stage263 / Android versionCode 106  
**Base:** Verified Stage262 source artifact (8.5.6 / versionCode 105)  
**Backend:** unchanged; live Render Stage252 remains untouched  
**Android identity:** `com.songdna.studio`

## Why Stage263 exists

The six independent Stage262 first-draft tests averaged **6.15/10**. Emotion was the strongest dimension (6.83), while originality (5.75), hook strength (5.80) and Turkish naturalness (5.82) were the weakest. The lyrics often carried an emotional idea but did not consistently turn it into a believable human moment. Verse 2 repeated rather than progressed, distinctive details were abandoned, some Turkish lines were syntactically or semantically unnatural, and hooks could be transferred to unrelated songs.

A source inspection found that the live writer prompt stacked Stage258, Stage259, Stage262 and Stage257 instructions. Several rules were repeated in slightly different wording. Adding another long layer would increase instruction volume without addressing the underlying prompt-design problem.

## Stage263 change

Stage263 **consolidates rather than adds**:

- Keeps the Stage258 causal human-story blueprint and its user-story authority.
- Replaces the separate Stage259 and Stage262 prompt layers with one concise Stage263 unified songwriter/editor protocol.
- Retains the existing Stage257 call-site wrapper so production generation routing does not change.
- Preserves the broad human-centred subject range, causal story movement, detail continuity, originality, chorus identity, title discipline, Music DNA fidelity and singability requirements in one ordered protocol.
- Adds an explicit line-by-line native-language test: complete syntax, clear references, idiomatic word combinations, coherent imagery and natural spoken/sung phrasing. A line that fails must be rewritten in clear natural language, not hidden behind a more obscure metaphor.
- Makes motif diversity a **soft contextual preference**, not a banned-word list. Nature, sea, rain, roads, houses, work and everyday objects remain valid when requested or genuinely relevant; they should not become automatic repeated defaults.
- Keeps a single normal lyrics-generation route and adds no story-planning request, third output, score gate or automatic full-song rewrite.

## Production protocol priorities

1. A recognisable human situation and believable motives.
2. Verse-to-verse movement through new information, action, response, memory or changed perspective.
3. Distinctive details that are developed or deliberately released rather than forgotten.
4. Natural, idiomatic language at every line; clarity before rhyme.
5. One coherent image world and original, situation-specific phrasing.
6. A concise hook that belongs to this particular song.
7. An earned final section and a title that grows from the song's identity.
8. Primary Music DNA, tempo, groove and requested vocal roles remain authoritative.

The protocol is creative guidance, not a rigid plot template. A song may be a confession, portrait, vignette, dialogue, memory, sequence of moments or causal narrative. It must not be forced into a manufactured twist or tidy resolution.

## Compatibility constraints

- Preserve Stage258 story architecture and current user-story authority.
- Preserve the existing `POST /api/lyrics` production route and the current two-output contract.
- No separate Gemini story-planning request or extra full-song generation is added.
- Preserve primary Music DNA and user-specified tempo, groove, vocal roles, language and exclusions.
- Do not change Render Stage252, backend source, credentials or deployment configuration.
- Preserve Android application/package identity `com.songdna.studio`.
- Keep all five distributed `app.js` runtime copies byte-identical.

## Validation

The Stage263 workflow must verify:
- the unified Stage263 protocol is present and wired into the live writer;
- Stage258 causal story design remains active;
- redundant Stage259 and Stage262 prompt layers are no longer separately concatenated;
- all five runtime mirrors are byte-identical;
- native-language, story progression, detail continuity, hook, motif freedom and output-contract assertions pass;
- existing Stage257, Stage258, Stage252/254/256 and other inherited regression tests pass;
- Node syntax checks and Gradle 8.9 Android Debug build pass;
- package identity, versionName 8.5.7 and versionCode 106 are correct.

A passing source test or APK build does **not** establish improved songwriting quality. The next quality decision requires six new, unique user lyric tests using the same seven independent scoring dimensions. First-draft scores remain separate from any later LYRICMIND edits. One consolidated GitHub report is published only after all six tests are complete.

## Honest status

This document defines the Stage263 implementation target. It does not claim the workflow, APK, live Gemini output or real-device tests have passed until their actual results are verified.
