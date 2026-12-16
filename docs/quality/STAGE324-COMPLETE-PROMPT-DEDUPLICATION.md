# Stage324 — Complete client prompt deduplication

## Why
Stage323 already established one active Lyrics composer and one Styles composer, but the actual request still repeated selected settings in the Lyrics envelope and in the creative-input object. The Styles snapshot also repeated values already present in the resolved Styles draft. The editorial brief repeated some of the same natural-language and rhyme checks in both its language section and final edit section.

## Changes
- Lyrics envelope now passes the Stage287 authoritative brief through unchanged. Language, primary Music DNA, BPM, vocal roles and exclusions are sent once in the creative-input object.
- Stage288 keeps one concise owner for user intent, story causality, natural language, primary-DNA recipe, form/hook, story/detail memory, artistry and final consistency.
- The genre recipe remains conditional and unique; Stage319 remains language-specific prosody only; Stage308 remains a conditional delivery contrast.
- Styles snapshot filters out selected values and profile text already present in the resolved Styles draft, retaining missing constraints and complementary production information.
- No Gemini calls, retry passes, audit stages or generation steps are added.

## Local verification
A Turkish Boom Bap fixture was 5,719 characters before this cleanup in the Stage287 prompt and 4,687 characters after cleanup. The former extra Lyrics envelope added 395 characters; it now adds zero. This is a character-level fixture measurement, not a Gemini token measurement or a live production benchmark.

The Stage324 test suite checks single inclusion of the story seed and primary genre recipe, envelope pass-through, deduplicated Styles selections, retained complementary production data, runtime mirror consistency and unchanged API-call count.

## Backend boundary
The client-side change does not silently modify or deploy the active Render backend. Backend Stage254 (PR #58) is the separate compact Lyrics system-contract change. It must be merged into the backend branch and deployed before the remaining Stage253 server-side writing checklist can be considered removed. No merge or Render deployment is performed by this PR.
