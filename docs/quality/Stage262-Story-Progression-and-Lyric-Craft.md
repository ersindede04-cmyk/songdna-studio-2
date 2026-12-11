# Stage262 — Story Progression and Lyric Craft

**Product:** MelodiDNA  
**Target release:** 8.5.6 / Stage262 / Android versionCode 105  
**Base:** Stage261 verified Android source workflow; Stage258 causal narrative architecture; Stage259 human-centred songwriting layer  
**Backend:** unchanged. Live Render Stage252 remains the compatibility target.

## Evidence from six user-provided lyric tests

The six valid first-draft samples were evaluated editorially. The fifth test, a duplicate pasted sample, was excluded at the user's request. The six valid titles/themes and scores were:

| Sample | Theme/title | Score |
|---|---|---:|
| 1 | Intergenerational family story — “Başka Bir Evde” | 6.6 |
| 2 | Awkward first encounter — “Ters Köşe Gülüşler” | 6.9 |
| 3 | Friendship and solidarity — “Zemin” | 5.8 |
| 4 | Quietly growing romance — “Sessiz Büyüyen” | 6.7 |
| 5 | Aging craftsperson and legacy | 7.0 |
| 6 | Reconciliation in a long relationship — “Yeniden Başlamak” | 6.8 |

**Mean editorial score: 6.63/10.** These are qualitative human assessments of the supplied lyrics, not automated benchmark measurements. LYRICMIND edits must be evaluated separately from the original Gemini first draft.

## Diagnosed gaps

1. **Emotional description substitutes for events.** Lyrics often tell us what the narrator feels but do not show the action, choice, exchange or consequence that makes the feeling specific.
2. **Verse two does not reliably progress.** It often paraphrases the first verse with a new set of metaphors instead of adding information, reaction, memory, decision or a changed perspective.
3. **Specific details are introduced and abandoned.** An opening detail may create a believable human scene but rarely returns with a changed meaning or useful payoff.
4. **Generic poetic language weakens identity.** Familiar metaphors and slogan-like lines make unrelated songs sound interchangeable.
5. **Hooks state the theme instead of crystallising the song.** The chorus needs a concise, singable phrase that could belong to this particular story and no other.
6. **Some lines sound written for rhyme rather than spoken or sung naturally.** Collocations, syntax, logic, stress and idiomatic phrasing need a stronger final language pass.
7. **Endings announce transformation without earning it.** The last section should deepen, complicate, resolve or echo the opening with changed meaning.

## Stage262 implementation

A new writing directive is integrated into the existing creative-writer prompt, after the Stage259 human-centred layer. It focuses on:

- causal, believable movement where the song form calls for narrative;
- meaningful verse-to-verse progression even in non-linear forms;
- continuity and payoff for distinctive details;
- character motive, action and consequence;
- a story-specific, memorable chorus hook;
- originality filtering without replacing natural language with obscure metaphors;
- idiomatic language, natural syntax and singable stress;
- artistic restraint and form freedom;
- title and final-section payoff.

## Architectural constraints

- Preserve the existing Stage258 narrative architecture and Stage259 human-centred layer.
- Keep the primary selected Music DNA, tempo, groove and requested vocal roles.
- Preserve user-specified story facts, relationships, viewpoint, theme and exclusions.
- Keep one existing lyrics-generation Gemini call.
- Do not add a separate Gemini story-planning call or second full-song generation.
- Keep the two-output product contract: Suno Styles and Lyrics only.
- Do not block initial lyric generation on a subjective score.
- Keep LYRICMIND and independent audit engines as post-generation tools.
- Do not alter Render Stage252 or backend source.

## Validation required

The Stage262 workflow must:
- verify all five app.js runtime copies are present and byte-identical;
- assert the Stage262 directive is wired into the live writer;
- assert Stage258 and Stage259 layers remain present;
- assert the existing lyrics API route remains unchanged;
- assert no separate story-plan Gemini call was added;
- run the existing Stage259 runtime regression test;
- run the existing syntax, narrative, fidelity and Android build checks inherited from Stage261;
- build Android Debug APK with Gradle 8.9;
- verify application ID `com.songdna.studio`, versionName `8.5.6`, versionCode `105`;
- package source and SHA-256 checksums.

An Actions build is not a real-device test. User installation and listening tests remain necessary.


## Stage262 CI build and artifact verification — 2026-12-11

- GitHub Actions run: `48842192939` — **completed successfully**.
- Stage258 parser hotfix, Stage259 human-centred writing layer and Stage262 progression layer all applied successfully.
- Stage262 directive regression test: PASS.
- Existing Stage257, Stage258, Stage252, Stage254, Stage256, Stage237, Stage233, Stage234, independent-score, specialist-parser and LYRICMIND tests: PASS in the workflow.
- Five runtime `app.js` mirrors, five HTML mirrors and five `data-backup.js` mirrors verified identical in the packaged source.
- Gradle: `8.9`; clean Android Debug APK build: PASS.
- APK identity: `com.songdna.studio`; versionName `8.5.6`; versionCode `105`; Stage `262`.
- GitHub Actions artifact ID: `16552918673`.
- Artifact name: `MELODYDNA-8.5.6-STAGE262-QUALITY-GOVERNANCE-ANDROID-DEBUG`.
- APK SHA-256: `540347c2cc5ec571a3567ea3a90f0cf4b7aca000281fe70f8bedcd566e5500a5`.
- Source ZIP SHA-256: `3d7873440441a4068672a1c69222de35baf3c6a922fac289ca2878c4899834fe`.
- Both checksum files were verified against the downloaded artifact and passed.
- Packaged source inspection confirmed the Stage262 writing directive and regression test, the Stage262 quality document, all mirror/release-identity checks, and removal of the obsolete selected-section rewrite UI while preserving LYRICMIND and the other quality engines.
- **Real-device testing has not been performed.** This is an installable Debug beta APK; installation and real user listening tests remain required.

Build run: https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/48842192939
