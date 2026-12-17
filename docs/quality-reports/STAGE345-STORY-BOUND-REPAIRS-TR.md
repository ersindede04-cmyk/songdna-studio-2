# MelodiDNA 8.5.85 — Stage345 quality continuation

## Reference
- Baseline: 8.5.84 / Stage343 / versionCode 184.
- Stage345 target identity: 8.5.85 / versionCode 185.
- Preserve Stage343's 402 curated lexical records, 16 genre/language collections, Stage344 false-positive protection, Stage341 hook/chorus and Music Fit standards, Stage333 five-point story integrity, Stage336 independent story review and Stage339 ordered editorial audit.

## Implemented changes
1. **Safe Turkish inflection retrieval:** restore exact curated-expression matching for meaningful Turkish roots with a bounded suffix list. Generic one-token overlap remains disabled; modern/classical genre routing remains authoritative.
2. **Story-bound LYRICMIND corrections:** focused correction receives the approved story anchors and complete song, not only a three-line excerpt. Suggestions must fix the flagged phrase without changing the topic, narrator, relationships, events, chronology, conflict or emotional direction.
3. **Independent story editor:** localized repair suggestions must preserve the approved premise and story causality; if no safe, relevant repair is clear, the suggestion must be empty.
4. **Automatic line repair:** full lyrics and expanded story context are supplied read-only; only explicitly targeted lines may change. Off-topic edits must be omitted.
5. **Runtime parity:** regenerate the lexical browser runtime and synchronize the updated review engine across the root, web and Android asset mirrors.

## Architecture preserved
- No new audit engine or scoring layer.
- No additional Gemini request in the generation/audit chain.
- No automatic correction or full-song rewrite on initial generation.
- Existing specialist ownership, audit order, line evidence, score calibration and user-controlled application remain unchanged.
- Existing primary Music DNA and secondary fusion behavior remain unchanged.

## Validation
- Selector/lexical regressions: 26/26 pass in CI.
- Verified Stage343 source-package regression suite: includes new story-bound correction tests plus Stage333, Stage334, Stage336 and Stage339 suites.
- APK build and install validation are separate release gates; Stage345 is not represented as a released APK until those gates pass.
