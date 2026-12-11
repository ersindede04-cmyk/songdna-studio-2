# MelodiDNA 8.5 — Stage257 Gemini Creative Writer Architecture

**Status:** runtime patch and regression tests prepared; real Gemini-output validation remains pending.  
**Base:** Stage256 verified source artifact.  
**Primary objective:** stop preassembling disconnected plot fragments and give Gemini clear authorship of the story, while preserving the existing 32-slot category/love rotation and two-output contract.

## 1. Verified Stage256 finding

The production path selected character, setting, inciting event, conflict, turning point, ending, emotional mode and narrative form independently from separate pools. A lexical coherence score then ranked combinations. The selected fragments were assembled into a synthetic approved story plan and passed to Gemini as mandatory story facts.

This design can create combinations that are individually plausible but do not belong together. The lyric model is then instructed to preserve every fragment, reducing its ability to create a naturally motivated story. This is a source-code finding; it is not yet a controlled proof that it explains every weak Gemini output.

## 2. Stage257 production change

- The existing 32-slot rotation remains: 16 non-romance categories, each followed by a love category.
- The production selector now passes only the broad category/theme to Gemini. It does not preselect a character, place, event, conflict, twist or ending.
- Gemini authors the people, situation, event, motivation, emotional movement and ending as one coherent creative act.
- The existing POST /api/lyrics request remains the generation route. No new Gemini request or extra generation round is added.
- The legacy component-based generator remains available for compatibility, but the production lyric path uses generateCreativeDirection.
- Automatic generation no longer mislabels a synthetic component bundle as an approved story plan. Therefore the authoritative story-plan/fidelity check is not run for automatic stories until a genuine model-authored plan exists. User-provided story briefs retain their existing authority and fidelity path.
- Successful-only cycle accounting and the existing story-memory guidance remain in place.

## 3. Six-pass songwriter/editor method

The final creative instruction adapts the user's six-stage reference:

1. Emotional core and selected Music DNA fit.
2. Natural, idiomatic language without artificial ornament.
3. Show rather than explain; details must earn their place.
4. Remove empty repetition, clichés and forced rhyme.
5. Check stress, breath, rhythm and singability.
6. Ensure every section develops the same story; chorus and bridge have meaningful functions.

The title is selected after the story and chorus have an identity. A food, object, shop, time or location is not forbidden as a title, but it must carry genuine narrative or emotional weight. Cute, childish, slogan-like and novelty-single titles are rejected by the creative brief.

The app still returns only TITLE and LYRICS. No third output or explanatory editorial text is introduced.

## 4. Safety and compatibility

- User-supplied story facts, phrases, relationships and requested outcomes remain authoritative.
- Selected Music DNA remains sound/arrangement guidance, not a reason to invent an unrelated story.
- The 32-slot category/love cycle and successful-only advancement are preserved.
- Existing backend routes, Render configuration, Android application ID and package continuity are not changed by this patch.
- All five distributed app.js copies and all distributed story-diversity-engine.js copies must remain byte-identical.

## 5. Verification status

Stage257 regression checks cover:
- category-only automatic story direction;
- absence of synthetic plot assembly in the production path;
- preservation of the 32-slot cycle and love pairing;
- six-pass editorial and artistic-title instructions;
- unchanged two-output contract;
- user-story priority and runtime mirror integrity.

A passing source test does not prove literary quality. Before calling the creative improvement successful, generate and review a fresh, varied sample set with the live Gemini backend and compare it against the six 8.5.1 samples using the same independent rubric. Do not inflate scores or claim quality improvement from unit tests alone.
