# Stage254 Parser Hardening QA — 2026-12-10

## Scope

- Harden assessment payload parsing for JSON strings, malformed JSON, arrays and other non-object payloads.
- Reject duplicate issue evidence and quotes longer than 500 characters.
- Preserve exact source verification for Story Plan, Lyrics and Fidelity findings.
- Resolve the Stage210 LYRICMIND legacy test's calibration dependency and its incorrect zero-score expectation.

## Changes

1. `stage254-story-quality-engine.js`
   - Accepts a JSON object string as an assessment payload.
   - Malformed JSON, missing payloads, arrays and primitive values return `invalid_payload` with null scores and zero assessed domains.
   - Exact issue quotes longer than 500 characters are rejected.
   - Duplicate issues with the same normalized code and exact quote are rejected.
   - Existing source-bound evidence checks remain active.
2. `tests/test-stage254-story-quality-contract.js`
   - Added missing-lyrics source, malformed JSON, non-object payload, invalid domain status/score, duplicate quote, overlong quote and fidelity evidence cases.
3. Stage210 legacy test patch is recorded in `patches/stage254-stage210-calibration-test-fix.patch`.
   - Explicitly loads `score-calibration-engine.js` before the LYRICMIND engine.
   - A single valid dimension with a score of zero remains zero at the dimension level, but the overall score is null because the rubric requires at least four dimensions and 70% coverage. The test now asserts `insufficient` and `review`, rather than incorrectly expecting an overall zero.

## Verification

- Stage254 parser contract: 8/8 targeted scenarios PASS in an isolated JavaScript runtime using the exact committed engine and test source.
- Stage254 test source syntax: PASS.
- Stage210 LYRICMIND editorial test after applying the recorded patch to the verified Stage252 source tree: PASS.
- Independent score calibration tests: PASS.
- Existing Stage252/Stage179/Stage234/Stage237/Stage765/Stage768/Stage223/Stage233/Stage157/Stage198 regression set plus Stage210 and independent calibration: 15/15 PASS on the verified local Stage252 source tree.

## Scope boundaries

- No production calibration behavior was changed.
- No Stage252 runtime engine, app call chain, script order, delivery gate, memory, automatic repair or 32-slot cycle was changed.
- Stage254 engine remains advisory-only and is not yet integrated into runtime mirrors.
- Live Gemini/Render, APK, physical device, WebView and deployment remain NOT TESTED.
- The Stage210 patch is tracked separately; it has been applied to the local verified source tree for test execution, but a new distributable source ZIP has not been generated in this milestone.
