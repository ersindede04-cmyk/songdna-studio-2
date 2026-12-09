# Stage252 Story System Baseline QA

Date: 2026-12-09
Target development identity: Stage252 / 8.1.1
Base application source: Stage251 / 8.1.0

## Source archive integrity

| Archive | Size | SHA-256 | ZIP entries | CRC |
|---|---:|---|---:|---|
| MELODYDNA_8_1_0_STAGE251_UNIFIED_IDEA_TABLET_SOURCE.zip | 10,104,080 bytes | bd470958a6e1d74a52ad3b6e47e464c5e4118a425023a3b6915f1c2918eb85a9 | 1,513 | PASS |
| MELODYDNA_8_1_0_STAGE251_ADLIB_METADATA_PHASE6_SOURCE.zip | 10,141,767 bytes | 83d3e7b2606aaadfb7f955919b574638e691a162a2b587def2e14bb2de055975 | 1,513 | PASS |

The Phase6 archive is the later candidate and includes the current unified idea/tablet UI. The following runtime files are byte-identical between the two archives and therefore do not need a blind overlay: app.js, index.html, story-dna-engine.js, story-diversity-engine.js, original-story-memory-engine.js. The four root story/runtime files also match their active Android assets and www mirrors in the Phase6 source.

## Story-system baseline tests

- Story/history regression tests: 15/15 PASS after adapting one obsolete Stage233 test in the isolated working copy to the current Stage251 single-field story brief.
- JavaScript syntax: app.js, story-dna-engine.js, story-diversity-engine.js, original-story-memory-engine.js — 4/4 PASS.
- Combined targeted result: 19/19 PASS.
- Before the isolated test adjustment, the old Stage233 test failed because it still expected the removed separate userStoryRequest/songCreationMode controls and the obsolete 7.97.0 / versionCode 83 release identity. This was a stale test contract, not evidence of a current runtime failure.
- The updated test copy has not yet been committed into a Stage252 source archive or GitHub repository.

## Current story pipeline observed

- A non-empty canonical naturalCommand brief bypasses automatic story planning and is sent as the highest-priority user story direction.
- Empty brief activates the local 32-slot story diversity cycle.
- Automatic seeds are compared against Story DNA branch history and cross-song original-story memory before Lyrics generation.
- Approved story anchors are added to the Lyrics prompt.
- Blocked default motif output can trigger one repair generation.
- Story memories are saved only after lyrics are delivered; the 32-slot cycle is not advanced for failed generations.
- Stage198 /api/story-plan exists in the preserved backend, but the current frontend deliberately uses local planning because the backend system instruction still contains a conflicting legacy five-song policy. No backend change was made.

## Open product-quality work

1. Improve causal/semantic coherence between independently selected automatic seed components (character, setting, inciting event, conflict, turning point and ending).
2. Strengthen verification that generated lyrics actually preserve the approved story plan, not merely that the plan passed pre-generation similarity checks.
3. Verify that user-provided stories remain intact through the final Lyrics output and that automatic cycle/memory writes occur only on successful delivery.
4. Exercise real Gemini/Render and Android/WebView paths only after source-level fixes are complete; no live service call, APK or device test was performed in this baseline audit.

## Protection status

Stage198 Render backend, API/auth contract, Render configuration and single GEMINI_API_KEY were not changed. No runtime source file was modified in this baseline audit. No APK was built and no live deployment was performed.
