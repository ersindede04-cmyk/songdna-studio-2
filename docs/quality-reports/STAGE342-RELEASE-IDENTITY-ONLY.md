# Stage342 — Release identity only

- Exact base: checksum-verified Stage341 / 8.5.82 source package from Actions run 50116587193.
- New identity: 8.5.83 / Stage342 / Android versionCode 183.
- Scope is strictly metadata: Gradle versionName/versionCode, About-screen release label, build/package manifests and release assertions in tests.
- No writer prompt, lyrics engine, Music Fit, LYRICMIND, Cultural DNA Fit, scoring, API, story, UX or backend behavior is changed.
- Stage341 gains remain intact: API guards, natural Turkish, causal story rules, song-specific hook, tempo-aware flow, primary-groove Music Fit, independent specialist scores and non-scoring Final Gemini.
- This version label is intentionally exactly 8.5.83 as requested; Android versionCode advances to 183 to keep the install/update sequence monotonic.
- Validation: inherited Stage341 regression suite, Stage342 release identity test, runtime mirror parity, source ZIP integrity and Android Debug APK package identity.
- Live Gemini quality and physical-device installation are separate validations.


- CI follow-up: corrected the checksum-list newline formatting after the first workflow exposed a shell quoting issue; no application source or runtime behavior changed.

- Regression correction: inherited Stage341 test assertions remain historical and unchanged; Stage342 identity is verified only by the dedicated Stage342 test.


Workflow note: Stage342 patch script now declares the release label before mirror replacement; rerun required after this correction.
