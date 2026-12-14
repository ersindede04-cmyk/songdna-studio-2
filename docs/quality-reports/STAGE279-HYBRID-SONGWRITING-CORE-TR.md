# Stage279 — Evidence-led hybrid songwriting core

## Base and scope
Stage279 is built directly on Stage278 (8.5.22 / code 122). It preserves the Stage270 natural-language and meaning-first discipline and the Stage278 Organic Afro House human-story core.

## Profile decisions
- Organic Afro House: exact Stage278 guidance is retained; no Stage279 overlay is added.
- Modern Trap / Drill: a compact profile overlay focuses on a credible narrator, a song-specific hook, rhythmic contrast and avoidance of borrowed stereotypes or catchphrase piles.
- Melodic Trap / Emotional Trap / Cloud Rap: a compact overlay focuses on emotional specificity, the rap-to-melody transition, a distinctive chorus and genre-appropriate progression without forcing a plot.
- Melodic Rap / Hip-Hop / R&B, Turkish Pop / Slow and other profiles: unchanged pending matched evidence.

## Product guardrails
No production DNA, Styles, BPM, instruments, groove, arrangement, energy, vocal roles or user selections are changed. The app keeps its existing single /api/lyrics request, validation/retry/audit flow, Styles + Lyrics contract, and no extra planner/API call, score gate, automatic full-song rewrite or third output.

## Backend and deployment decision
- Render Stage252 is the sole approved backend reference and the only backend baseline for all ongoing and future MelodiDNA development.
- Preserve Stage252's verified runtime behavior, API contract, configuration and compatibility. New updates must build on Stage252 and must not silently replace, fork away from, or regress its working behavior.
- Do not add new code, configuration, workflows, deployment steps or dependencies for any superseded Render backend.
- Any backend change requires explicit scope review, regression tests against the Stage252 contract and verification before deployment.
- Stage279 lyric-writing changes do not alter the Render backend or perform a deployment, service deletion, branch switch or configuration change.

## Validation interpretation
Focused tests verify routing, profile preservation, mirror identity and Android version identity. These are implementation tests, not proof of improved lyric quality. The quality claim must be assessed with matched prompts and blind editorial scoring; prior sample averages are not controlled comparisons.

## Build identity
- App version: 8.5.23
- Android versionCode: 123
- Application ID: com.songdna.studio
- Gradle: 8.9
- Build type: Android Debug APK
