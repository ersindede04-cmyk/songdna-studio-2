# Stage253 — Story-first prompt quality update

Date: 2026-12-10  
Branch: `stage253-parallel-backend`  
Source commit under test: `30e4fd918bc5bec8e25e86c627b05bd1e20e7f0c`

## Scope

The first backend quality pass prioritizes story construction and human-sounding lyrics. It does not change the Android client, the old `songdna-ai-api` service, API authentication, endpoint paths, request shape, or successful response field names.

## Implemented

- Added `backend-stage253/quality-prompts.js` as a separate, testable quality-instruction module.
- Connected the module to the existing `/api/story-plan`, `/api/lyrics`, and `/api/lyrics-audit` task paths.
- Story planning now explicitly requires a protagonist, goal/need, inciting event, meaningful conflict, consequential turning point, and earned ending in a causal chain.
- Story planning is instructed to maintain narrator, character, relationship, setting, time, and event-order consistency; avoid generic/recycled plot skeletons; and preserve requested theme and language.
- Lyrics generation is instructed to preserve the approved/user story, advance the narrative by section, use idiomatic target-language phrasing, avoid forced rhyme and filler, and fit syllable density/stress/phrasing to supplied BPM and primary Music DNA.
- Children-song, advertising-jingle, slogan-hook and mechanical-repetition patterns are explicitly disallowed unless the user asks for that style.
- Lyrics audit remains an audit-only task; its instruction now calls for separate, evidence-based review of story fidelity, originality, natural language, singability, DNA fit, cliché and jingle/children-song risk.
- Story-plan response validation now rejects unsupported `themeType` values rather than returning a malformed plan.
- Existing endpoint and response contracts remain unchanged.

## Verification

- GitHub Actions run: `48618480932`
- Commit: `30e4fd918bc5bec8e25e86c627b05bd1e20e7f0c`
- Node.js: 22.23.5
- `npm run check`: PASS
- `npm test`: 13/13 PASS, 0 FAIL
- Tests use a local Gemini mock. They do not validate real model output.

## Not tested / not changed

- Real Gemini generation using the new prompts: NOT TESTED.
- Deployment of this updated commit to Render: NOT PERFORMED. The existing parallel Render service remains on its previously deployed baseline; auto-deploy is disabled.
- Stage252 Android client integration with `/api/story-plan`: NOT VERIFIED. The complete Stage252 client source archive still needs recovery/inspection before claiming end-to-end wiring.
- Actual lyrics story-fidelity audit/repair orchestration in the new backend: NOT IMPLEMENTED in this pass.
- APK, physical Android device, WebView, and 14-language UI: NOT TESTED / OUT OF SCOPE.

## Next priority

1. Recover and inspect the exact Stage252 client source to trace the story-plan and lyrics request chain without guessing.
2. Build a bounded story-plan acceptance/diversification step that respects the existing 32-slot cycle, 8-success cooldown, user-story priority, and success-only memory writes.
3. Add post-generation story-fidelity checks against the approved plan, with one limited repair for clear high-confidence deviations. A low general quality score must never delete or block the first valid lyric output.
4. Add deterministic regression cases for causal coherence, narrator/character continuity, chronology, ending fidelity, duplicate motifs, and failed-delivery memory/cycle invariants.
5. Only after source-level and mock verification, schedule a separately approved live Gemini/Render validation. Keep the old backend and rollback route untouched.
