# MelodiDNA Stage310 — Story Concept and Prompt-Memory Integrity

## Purpose
Stage310 is a narrow repair to the existing Stage302/303 story system. It does not replace the 32-slot paired category rotation, introduce another planner, add a Gemini request, or redesign the songwriting prompt.

## Verified Stage309 defects
- A 500-sample inspection found Stage302 storyBrief lengths from 750 to 1,082 characters (mean 891); Stage287 passed only the first 700 characters to the writer.
- The old combined story guidance was 3,926 characters in the inspected empty-history case: Stage237 guidance 1,989, original-story memory 1,424 and Stage302 memory 513. Stage287 kept only the first 900 characters, so the Stage302 memory at the end was entirely omitted.
- All 16 paired-love cards are two-element records, while Stage302 read card[2] for the story-centre description. This produced undefined in every love-card brief.
- Relationship, event, conflict, choice and outcome were sampled independently. The generator could pair a non-romance card with a romantic relationship and could produce unrelated event/choice/consequence combinations.

## Stage310 changes
1. Correct love-card description lookup while retaining all 16 paired-love cards and the existing 16 non-love cards.
2. Select relationships from theme-aligned pools. Love cards receive explicit romantic relationship types; non-love cards do not receive romantic relationship types.
3. Select event, conflict, choice and outcome together from one of 16 coherent arc bundles. Narrative lens, narrator, human stake and ending remain variable.
4. Increase the automatic story-brief input allowance from 700 to 1,400 characters. The Stage309 500-sample observed maximum was 1,082; after the card-description repair, a new 500-sample run ranged from 874 to 1,104 characters (mean 954), all below the 1,400-character limit and all passing the coherent-concept validator.
5. Compact the two useful existing memory sources and order them by value: Stage302's recent event/relationship/choice patterns first, followed by cross-song originality memory. The combined input is capped at 1,200 characters. The old 32-slot rotation still selects and advances categories as before.
6. Keep the existing single /api/lyrics request, current primary-DNA recipes, selected language, user story priority, advisory scores and user-controlled editing.

## Regression coverage
- A 500-concept generated sample must pass the coherent-arc validator and keep every complete brief below 1,400 characters.
- Every paired-love card must have a real story-centre description.
- Non-love cards must not select romantic relationship types.
- Event/conflict/choice/outcome must pass the coherent-arc validator.
- Full story brief and both prioritized memory sources must survive the active Stage287 prompt limits.
- Existing runtime mirrors and Android application identity must remain synchronized.

## Evidence boundary
These tests verify concept integrity, prompt-input preservation, source consistency and packaging. They do **not** prove that Gemini's resulting lyrics are artistically better. Actual lyric quality must be evaluated using matched genre/language prompts and the same blind editorial rubric before Stage310 can be called a songwriting-quality improvement.

## Release identity
- Version: 8.5.53 / Stage310 / versionCode 153
- Android application ID: com.songdna.studio
- Base: Stage309
- Render/backend: unchanged; not deployed.