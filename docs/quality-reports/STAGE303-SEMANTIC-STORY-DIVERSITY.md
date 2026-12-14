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

## Safety and compatibility
- Existing 16 non-love / 16 paired-love cycle remains authoritative.
- Custom story requests remain separate from automatic story planning.
- No additional Gemini/API calls, new generation gate, low-score rejection or full-song automatic rewrite.
- No backend, API contract, Render service, environment or deployment changes.
- Android application ID remains `com.songdna.studio`; release identity is 8.5.45 / versionCode 145.

## Validation target
The Stage303 workflow runs the Stage302 architecture tests plus checks for semantic signature dimensions, successful-only motif memory, soft cooldown behavior, repeated-story guidance, runtime mirror equality, backend hash preservation and Android Debug APK packaging. Passing those tests verifies implementation integrity; it does not by itself prove better real-world lyrics. Matched generations across different Music DNA profiles and user listening review remain necessary.


### Stage303 quality-policy cleanup
- Removed the legacy 9/10 delivery threshold and automatic repair-pass instruction from the active LYRICMIND audit prompt.
- Removed motif-triggered second-generation retries; story motif cooldowns remain advisory.
- Kept score reporting advisory, with natural word substitution and user-selected-section Gemini editing under user control.
