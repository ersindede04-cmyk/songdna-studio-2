# MelodiDNA Stage338 — Human-First Story and Object-Neutral Review

## Preserved foundation
- Stage270 natural, idiomatic language; meaning before rhyme; genre-dependent artistry.
- Stage291/Stage334 coherent protagonist, relationship, opening event, goal, obstacle, development, motivated decision, reason, consequence and POV.
- Stage327 cross-song semantic memory and the 32-position love/non-love cycle.
- Stage337 four independent specialist scores, no averaging/cross-domain adjustment, Final Gemini evidence adjudication without a score, two-touch phrase correction and complete post-edit re-audit.

## Stage338 changes
- Generation now begins with human agency, relationships, competing needs, consequential events and choices.
- Objects/settings are optional, not forbidden. They are retained when they change an action, provide necessary evidence or carry earned emotional meaning.
- Object-neutral check: if removing a decorative prop erases the conflict or choice, the story must be rebuilt around human action; replacing one prop with another does not count as originality.
- Independent story review evaluates plot function and does not penalize incidental or meaningful objects. Final Gemini verifies object function and may not impose a prop quota.
- No new API request, Gemini generation call, scoring layer, endpoint or automatic rewrite. Prompt remains under the existing 5,000-character regression budget.

## Validation
The Stage320–Stage337 editorial/story/calibration regression set plus Stage338 tests must pass in CI. This is source-level validation; live Gemini quality and physical-device installation require separate verification.

## Release
- Version: 8.5.79; Stage: 338; versionCode: 179.
- Application ID: `com.songdna.studio`.
- Gradle 8.9, Android SDK 35, Debug APK.
- Backend/Render: unchanged; not deployed.
