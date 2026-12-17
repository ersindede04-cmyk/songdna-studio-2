# Stage334 — Story Intelligence and Evidence-Backed Editorial Audit

## Root-cause findings
Stage332 verified the 16-love/16-non-love alternation and category-area rotation, not 32 distinct narratives. The active Stage315 planner still had only 12 loose mechanisms per category for 16 positions, and sampled event, relationship, conflict, choice and ending cues independently. The existing editorial-story memory guidance was not connected to the active Lyrics prompt. Recent lyric tests also showed repeated apology-question and mentor-role-reversal premises.

## Stage334 changes
- Replaces the loose mechanism pool with 16 coherent love arcs and 16 coherent non-love arcs.
- Each arc defines protagonist, relationship, opening event, goal, obstacle, development, decision, decision reason, consequence and POV.
- Story axes are derived from one selected arc; no incompatible cue combinations.
- Avoids reusing an arc within the latest 15 successful songs of the same category. The 16 positions in each category cycle receive distinct arc IDs.
- Keeps explicit user story requests authoritative.
- Connects Stage315 editorial-story guidance and Stage327 actual-lyric memory to the existing single Lyrics request.
- Stores actual Verse 1, Verse 2, chorus and outro evidence for cross-song comparison.
- Adds an exact-line five-part LYRICMIND story evidence map: opening event, conflict, development, decision reason and outcome. Invalid or missing evidence makes an automatic story-led review incomplete and prevents a trusted overall score. Non-narrative pieces remain exempt.
- Music Fit suggests localized, meaning-preserving alternatives for verified musical mismatches; LYRICMIND remains responsible for language and story edits.
- No extra Gemini calls, new engine layers, API endpoints, backend changes or Render deployment.

## Validation
Local Node regression suite: **99 tests passed, 0 failed**. It includes the 32-position cycle with 16 unique arcs per category, prompt delivery and budget, active memory integration, exact-line story evidence, Music Fit alternatives and existing editorial regressions.

These are source-level regression results, not proof of live Gemini lyric quality. Matched live Gemini generations and physical Android installation still require separate validation.

## Release target
- Product: MelodiDNA
- Stage: 334
- Version: 8.5.75
- Android versionCode: 175
- Base source: Stage333 artifact, workflow run 49940380866
- Backend unchanged; Render not deployed.
