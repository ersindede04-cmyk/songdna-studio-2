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
- Stage252 (`stage252-development`) is the current and only primary backend reference for ongoing MelodiDNA development.
- Render Stage198 is the old backend. It is **not the active backend and must not be treated as an active development target**; it is parked as a standby legacy/rollback alternative for older clients only.
- Do not add new code, configuration, workflows or dependencies targeting Stage198. If an old Stage198 command, URL or path appears in the repository, treat it as legacy and verify its relationship to Stage252 before using it.
- Stage279 lyric-writing changes do not depend on Stage198. No Render service deletion, deployment, branch switch or configuration change is performed by this Stage279 work.
- No Render service deletion, deployment, branch switch or configuration change is performed by this Stage279 work.

## Validation interpretation
Focused tests verify routing, profile preservation, mirror identity and Android version identity. These are implementation tests, not proof of improved lyric quality. The quality claim must be assessed with matched prompts and blind editorial scoring; prior sample averages are not controlled comparisons.

## Build identity
- App version: 8.5.23
- Android versionCode: 123
- Application ID: com.songdna.studio
- Gradle: 8.9
- Build type: Android Debug APK
