# Stage335 — Sequential Collaborative Editorial Audit

## Purpose
Turn the existing Unified Audit into a four-stage sequential review chain. Each stage receives verified source findings from earlier stages as candidate evidence, rechecks them within its own specialty, and adds new findings. Specialist scores remain independent and are never passed to later prompts.

## Ordered stages
1. **Natural Language — LYRICMIND**: full line-by-line native-language, phrase, idiom, syntax and semantic-naturalness review. A current matching automatic LYRICMIND report is reused rather than requested again.
2. **Story — Stage254 Story Quality**: opening event, conflict, development, motivation, decision reason, consequence, chronology, POV and story-plan fidelity. Prior language findings are candidates only; language-only findings are not copied into the story issue list.
3. **Editorial — Gemini Independent Review**: a fresh whole-song editorial scan. It rechecks prior candidates, rejects false positives, identifies missed issues and produces its own independent score.
4. **Music Fit**: final musical review against the selected primary Music DNA, BPM, vocal delivery and section function. It receives all previous issue evidence but may only confirm or reject musical mismatches and propose meaning-preserving musical alternatives.

Cultural DNA Fit remains available through its existing dedicated action and is not inserted as a fifth stage into this four-stage chain.

## Shared finding contract
- Every candidate finding must retain the exact quote and physical lyric line number.
- The registry groups duplicate findings by physical line and normalized exact quote.
- It records source engines, reasons, severity, confidence and every distinct replacement proposal.
- Repeated findings are corroborated; distinct replacement proposals remain explicit conflicts.
- No majority vote is used. Conflicting alternatives are shown to the user rather than silently choosing one.
- Prior scores, dimension scores and aggregate scores are never included in the handoff payload.

## Independent scoring
Each engine scores only its own specialty. The story assessment retains separate story-plan, lyrics-story and fidelity scores. Editorial and Music Fit retain their own calibrated scores. The coordinator does not average, modify or use one engine's score to influence another.

## Correction behavior
- The original lyric text remains unchanged during all four audits.
- The final report presents a merged, de-duplicated correction list with line, source engines, reasons, severity and candidate alternatives.
- A user may apply any single suggestion explicitly.
- The batch button includes only findings corroborated by more than one specialist, with one unambiguous proposal and a verified line anchor.
- Conflicting proposals are excluded from batch application and require the user's choice.
- Every applied correction invalidates the old audit state; the user must run the audit again on the changed lyrics.
- No automatic full-song rewrite is introduced.

## Technical boundaries
- Reuses the existing `/api/lyrics-audit` endpoint and existing specialist engines.
- Four sequential requests maximum; a matching LYRICMIND cache reduces this to three.
- No additional generation request, API endpoint, engine layer, backend change or Render deployment.
- Existing Styles + Lyrics output, selected song language, primary Music DNA, Stage334 story arcs and semantic memory remain unchanged.
- Android application ID remains `com.songdna.studio`.

## Acceptance tests
- Exact source-line handoff and no score leakage.
- Duplicate grouping and conflict preservation.
- Story prompt validates language findings without taking over language scoring.
- Editorial prompt independently verifies prior findings.
- Music Fit receives prior findings for musical review only.
- Correct four-stage execution order and cache reuse.
- No automatic mutation, no extra endpoint and synchronized runtime mirrors.
- Full Stage320–Stage335 regression suite and Android Debug APK identity validation.

## Quality evidence limitation
Passing source tests and a successful APK build prove the workflow contract and packaging. They do not prove improved live Gemini lyric quality. Before claiming quality improvement, compare matched live generations under the same language, primary Music DNA, BPM and user brief, and inspect the final lyrics manually.
