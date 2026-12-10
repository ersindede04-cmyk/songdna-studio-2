# Stage254 Runtime Integration Design — 2026-12-10

## Inspected source

Verified Stage252 source tree: `/mnt/data/stage252_phase3_source`.

Inspected files:
- `www/app.js`
- `www/index.html`
- `www/lyrics-coherence-engine.js`
- `score-calibration-engine.js`

No production source was changed in this design pass.

## Existing generation and review flow

1. `aiGenerate.onclick` builds the generation context and validates the user's story request.
2. Automatic story mode builds a structured `approvedStoryPlan` locally from the Stage237/Stage252 story seed and existing originality checks. This plan is not full prose fiction; it contains fields such as theme, topic, setting, characters, mainEvent, conflict, turningPoint, ending and storySummary.
3. Lyrics are generated through `postGemini('/api/lyrics', prompt)`.
4. Existing Stage252 story fidelity is checked through `postGemini('/api/lyrics-audit', buildStoryFidelityPrompt(...))`. If needed, one bounded repair is applied and re-audited.
5. The result is rendered and Styles are generated.
6. `window.SongDnaRunLyricsCoherenceAudit` is awaited before successful-story cycle and memory writes. The audit runs LYRICMIND, independent review and Music Fit, optional Cultural DNA Fit, and may apply up to three small verified phrase corrections.
7. Story-cycle and memory commits occur after the editorial audit returns.

The generic `postGemini(path,prompt)` helper already enforces the configured server, app token, model, 150,000-character prompt limit, 150-second timeout, limited transient retry and usage accounting. The backend endpoint `/api/lyrics-audit` is already used for multiple independent audit prompts.

## Script order

In `www/index.html`, `score-calibration-engine.js` loads before `lyrics-coherence-engine.js`; both load before `app.js`. Story memory, diversity and Story DNA engines also load before `app.js`.

Stage254 can be loaded as a standalone browser module before `app.js`. It must not replace or reorder existing engines.

## Recommended first integration boundary

Integrate Stage254 as a separate, advisory-only assessment inside the existing editorial audit orchestration, after the final LYRICMIND correction pass has settled the final Lyrics text.

Recommended request inputs:
- `storyPlan`: only the approved structured plan, when present.
- `lyrics`: the exact final text currently in the Lyrics field.
- `genre`: the selected Music DNA/style context.
- `fidelityReport`: only the verified Stage252 fidelity result, after the generation context preserves its `verified` flag.

Recommended scheduling:
- Start the Stage254 assessment alongside the existing independent reviewer calls, after the primary LYRICMIND report is parsed.
- Use one separate `/api/lyrics-audit` request and parse it with `SongDnaStoryQualityEngine.parseAssessment`.
- If the Stage254 request fails, timeouts, returns malformed JSON or lacks source material, store a non-assessed result and continue the existing audit unchanged.
- Use request ID, current Lyrics snapshot and context revision checks identical in spirit to the existing audit guards. Discard stale responses.

## Strict non-integration boundaries

Stage254 must not:
- be added to `buildEditorialGateReport` or `SongDnaScoreCalibrationEngine.deliveryGate`;
- average Story Plan, Lyrics and Fidelity scores together;
- change `qualityTargetMet`, `deliveryEligible`, `deliveryDecision` or the 9.0 advisory threshold;
- trigger automatic repair, full-song rewrite or any extra correction pass;
- change Story DNA save, Original Story Memory, successful-delivery counters, Music DNA rotation or the 32-slot / 8-success cycle;
- write any Story DNA metadata or archive entry in this first integration;
- treat a short user brief as a full Story Plan.

The three Stage254 scores should be attached as a separate `storyQualityAssessment` object and rendered in a distinct read-only report section. Failure to assess any domain must remain explicit as `insufficient_source` / `invalid_payload`, never as zero.

## Open design detail

The existing `currentContext.storyFidelity` snapshot currently stores sourceType, score, faithful, repairApplied and checkedAt, but does not preserve the parser's explicit `verified` boolean. The smallest safe prerequisite is to retain that boolean in the context snapshot so Stage254 can reuse a verified Stage252 result when its own Fidelity domain has insufficient source. This does not change the Stage252 fidelity decision.

## Acceptance criteria for the next implementation phase

- New module is loaded before `app.js` in all active HTML mirrors.
- Root/www/Android asset copies are byte-identical.
- Stage254 assessment is read-only and advisory-only.
- Stage252 LYRICMIND, independent reviewers, existing fidelity audit and repair behavior remain byte-identical in logic.
- No additional write to story memory, Story DNA library or cycle state.
- Missing plan, manual short brief, empty Lyrics, malformed response, stale response and network failure all preserve existing generation behavior.
- A verified Stage252 fidelity report is reused only when its `verified` flag is true.
- Tests cover independent scores, exact evidence, stale request discard, failure isolation and unchanged delivery/cycle state.

## Status

Design only. Runtime integration, script changes, mirrored asset updates and browser/device tests have NOT been performed.


## Implementation prerequisite completed — Verified Fidelity Context

On 2026-12-10, the Stage252 source ZIP was uploaded and cryptographically verified. The parser already returned an explicit `verified` boolean, but `currentContext.storyFidelity` omitted it. The snapshot now retains it using the conservative mapping `verified: fidelity.verified === true` in all five active `app.js` mirrors. Regression and syntax checks passed. No Stage252 decision or delivery behavior changed.

The next phase remains the advisory-only Stage254 module integration described above.


## Implemented — 2026-12-10

The first advisory-only runtime integration is now implemented in the verified Stage252 source archive:
- Stage254 engine is loaded before app.js in all five active HTML mirrors.
- Assessment runs separately after the final Lyrics editorial audit and is fire-and-forget.
- Results are stored in a separate storyQualityAssessment context property and displayed in a separate advisory report.
- Request ID, audit request ID, context revision and exact Lyrics snapshot guard against stale responses.
- Failure is isolated; existing LYRICMIND output remains available.
- Verified Stage252 Fidelity fallback accepts the runtime snapshot's score property only when verified is exactly true.
- No delivery gate, repair, Story DNA, memory or cycle state is changed.

Source-level regression tests and mirror/syntax checks pass. Live Gemini/Render, APK, physical Android, WebView and deployment remain NOT TESTED. See STAGE254_ADVISORY_RUNTIME_INTEGRATION_QA_2026-12-10.md.
