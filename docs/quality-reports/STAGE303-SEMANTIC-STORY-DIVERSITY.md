# MelodiDNA Stage303 — Semantic story and motif diversity

## Why Stage302 needs this refinement
Stage302 added event-first instructions and a successful-song memory, but its memory mainly compared a narrow signature (theme card, lens, stake and point of view). It did not explicitly compare the underlying event, relationship dynamic, conflict mechanism, character choice and outcome. Its motif guidance also did not detect recurring concrete images in delivered lyrics.

## Stage303 changes
- Expands each automatic story concept into eight comparable dimensions: event, relationship, conflict, choice, outcome, narrative lens, stakes and point of view.
- Scores candidate concepts against recent successful automatic songs and prefers combinations that differ in their underlying human situation, not just their vocabulary or setting.
- Stores the semantic signature with the delivered lyric only after successful automatic delivery.
- Extracts a restrained set of repeated motifs from recent delivered lyrics (for example domestic props, familiar weather/landscape images and recurring nostalgia anchors).
- Applies soft cooldown guidance to repeated motifs. They are not banned; a motif remains available when the particular story genuinely needs it.
- Explicitly warns against replacing a repeated cup with another decorative prop. Novelty must come from the human event and relationship, not object substitution.
- Requires each verse to add a new fact, action, decision or changed understanding.
- Preserves natural Turkish, semantic clarity, singability, genre-specific expression, primary Music DNA, independent editorial scoring, calibrated Music Fit and the existing selected-section Gemini workflow.

## Canonical quality policy and legacy cleanup
- `docs/GENERAL-SONGWRITING-AND-EDITORIAL-QUALITY-STANDARD.md` is the binding repository-wide standard for every current and future stage.
- Removed the legacy 9/10 delivery gate and automatic repair-pass instructions from active LYRICMIND audit prompts.
- Removed motif-triggered second Gemini calls and automatic full-song rewrite behavior.
- Scores are advisory; initial lyrics are not blocked by low scores. Natural word substitution and user-selected-section Gemini editing remain user-controlled.
- Historical reports and benchmarks remain evidence, not active prompt rules.

## Safety and compatibility
- Existing 16 non-love / 16 paired-love cycle remains authoritative.
- Custom story requests remain separate from automatic story planning.
- No additional Gemini/API calls, new generation gate, low-score rejection or full-song automatic rewrite.
- No backend, API contract, Render service, environment or deployment changes.
- Android application ID remains `com.songdna.studio`.
- Final Android release identity: **8.5.46 / versionCode 146**.

## Verified build and tests
- GitHub Actions run: [49408152431](https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/49408152431) — completed successfully.
- Java 17, Android SDK 35, Gradle 8.9, Android Debug APK build and artifact upload all passed.
- Independent source-package syntax checks passed.
- Focused story and quality regression suite: **23/23 tests passed** on repeat verification. The Stage252 coherence test is randomized; one initial run failed its weak-seed assertion, then five consecutive isolated runs and the complete suite passed.
- APK SHA-256: `7939102d3bc062ef18f56cc7b73b0c52852952cad0c2d179aaebc791fa877c22`.
- Source ZIP SHA-256: `1ce6e3a5f5275ee39f8b2e2f3341851db633338c99507d601110bf70df8935ed`.
- APK and source ZIP archives passed integrity checks; embedded checksums match the computed file hashes.
- Render Stage252 was not changed or deployed.

Passing implementation tests verifies technical integration, not improved real-world lyric quality. Matched generations across different Music DNA profiles, actual phone installation and user listening review are still required.
