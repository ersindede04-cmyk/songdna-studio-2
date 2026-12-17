# Stage336 — Independent Editorial Control and User-Owned Corrections

## Purpose
Stabilize the five-stage editorial audit, restore phrase-level user control across every specialist report, and make score ownership genuinely independent.

## Audit sequence
1. LYRICMIND — native-language and phrase-level review.
2. Gemini Independent Review — a fresh, independent whole-song review.
3. Cultural DNA Fit — runs only when a documented cultural profile applies; otherwise explicitly not applicable and never blocks completion.
4. Music Fit — review against the selected primary Music DNA, tempo, vocal delivery and section role.
5. Final Gemini — reviews the full lyrics and prior issue evidence, verifies exact quotations, rejects false positives, adds missed defects and produces its own independent score.

## Final Gemini reliability
- One final request is bounded to 85 seconds, with no automatic duplicate retry.
- Empty responses are failures, not successful completion.
- A final response is complete only when parsing succeeds and the exact physical-line ledger and scoring requirements pass.
- A changed lyric or context invalidates the in-flight audit; the interface reports that the old run is stale.
- Final Gemini receives previous issue evidence and summaries but not specialist scores, preventing score anchoring.

## Independent scoring
- Every specialist retains its own domain rubric and calibrated score.
- No arithmetic mean, consensus score or cross-engine score adjustment is calculated.
- Score spread may be displayed descriptively; it never changes any specialist score or blocks generation.
- A score above 7 still requires strong core naturalness and story dimensions; repeated verified defects, issue density and weak core dimensions cap the result.

## User-owned phrase corrections
- Every report with a verified repair suggestion exposes the same two-step interaction.
- First tap applies the motor's exact anchored suggestion.
- Second tap lets the user enter a custom word, phrase or complete line.
- Manual input is rebased against the current lyric text and exact line anchor; ambiguous or stale anchors are rejected.
- Every accepted edit invalidates all previous audit reports and scores.
- A safe undo restores the immediately previous lyric text; up to 20 correction states are retained during the active session.
- No correction is automatic and no full-song rewrite is triggered by the audit.

## Preserved writing architecture
- Stage270 natural-language simplicity and no-forced-rhyme principle.
- Stage285 high-performing genre recipes.
- Stage291+ unified human story architecture, Stage315 story memory, Stage319 language/genre adaptation and Stage334 structured causal story arcs.
- No object blacklist: story-specific imagery remains allowed; originality is measured at the human situation, conflict, motivation, choice and outcome level.
- Existing Styles + Lyrics output contract, selected language and primary Music DNA remain authoritative.

## Verification limits
Automated tests and Android package identity validate software contracts and packaging. They do not prove improved live Gemini lyric quality. Matched live generations by genre, language and brief, followed by editorial review, are still required. Physical-device installation is a separate validation step.
