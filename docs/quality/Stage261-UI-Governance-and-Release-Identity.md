# Stage261 — UI Governance and Release Identity

**Date:** 2026-12-11  
**Branch:** `stage261-quality-governance`  
**Base:** Stage258 causal-story source + Stage259 human-centred writing layer  
**Target app release:** MelodiDNA 8.5.5 / Stage261 / Android versionCode 104  
**Backend:** unchanged; Render Stage252 remains the live compatibility target.

## Why this stage exists

The verified Stage259 APK source archive was extracted and inspected before editing. The five active HTML runtime copies were byte-identical, as were the five app.js copies. The source contained multiple conflicting release identities:

- HTML document title and footer: `8.1.1 · Stage252`.
- About panel: `8.0.2 · Aşama 243`.
- Source Gradle metadata before the build workflow's override: `8.1.0 / versionCode 96`.
- The APK workflow later overrode Gradle to `8.5.4 / versionCode 103`, but it did not update the title, footer, About panel or local-backup appVersion.
- Active `data-backup.js` copies contained different appVersion values (7.96.0, 7.97.0 and 7.98.0).

This explains why the installed app could show an old About version even when the APK itself had a newer Android package version.

## Implemented Stage261 changes

1. Remove the bottom **“Seçili Bölümü Gemini ile Yeniden Yaz”** UI field from all five HTML runtime copies.
2. Remove its now-unreachable JavaScript controller, state and click binding from all five app.js copies.
3. Preserve all existing quality controls:
   - LYRICMIND
   - Unified Creative Audit
   - Gemini Independent Review
   - Cultural DNA Fit
   - Music Fit
   - Suno compatibility checks
4. Synchronize document title, footer and About panel with the release values supplied to the build.
5. Synchronize all active local-backup `APP_VERSION` values with the same release version.
6. Refuse to patch if runtime mirrors have diverged or expected source anchors are missing.
7. Verify that all five HTML copies, all five app.js copies and all five backup metadata copies are byte-identical after patching.

The release identity is generated from build inputs, not manually maintained text:
- `VERSION_NAME=8.5.5`
- `STAGE_NUMBER=261`
- `VERSION_CODE=104`

The About panel displays all three values. The app version and backend version remain separate; this stage does not alter the live backend.

## Local validation performed against the downloaded Stage259 source artifact

- Stage261 patch script: PASS.
- Five HTML mirrors synchronized: PASS.
- Five app.js mirrors synchronized: PASS.
- Five data-backup.js mirrors synchronized: PASS.
- JavaScript syntax checks for all app.js and data-backup.js copies: PASS.
- Required quality controls remain in HTML: PASS.
- Obsolete rewrite UI/controller references removed: PASS.
- About/title/footer and backup version aligned to 8.5.5 / Stage261 / versionCode 104: PASS.

These are source-level checks. They are not an Android build, emulator test or real-device test.

## Known repository issue not changed in this stage

The separate Stage259 backend contract workflow (`48815067294`) failed at `node --check backend/server.js`; its later tests were skipped. The current `backend/server.js` blob is 20,064 bytes and its final source line is incomplete, ending mid-string. This backend source is separate from the Android app source archive used by the APK workflow. It must be recovered from a known-good backend revision and reviewed before any backend deployment. Stage261 does not replace Render Stage252 or attempt to repair this backend by guessing.

## Release acceptance requirements

- Run the Stage261 GitHub Actions build.
- Verify the Android APK package ID remains `com.songdna.studio`.
- Verify APK metadata is exactly `8.5.5 / versionCode 104`.
- Verify APK SHA-256 and source ZIP SHA-256.
- Verify the build report and uploaded source artifact.
- Do not claim real-device testing until the user installs and tests the APK.


## Stage261 CI build and artifact verification — 2026-12-11

- GitHub Actions run: `48838348091` — **completed successfully**.
- Gradle: `8.9`; clean Android Debug APK build succeeded.
- APK package identity: `com.songdna.studio`.
- APK version: `8.5.5`; Android `versionCode=104`; Stage `261`.
- GitHub Actions artifact ID: `16551833838`.
- Artifact name: `MELODYDNA-8.5.5-STAGE261-QUALITY-GOVERNANCE-ANDROID-DEBUG`.
- APK SHA-256: `642640261a982287a96e050b0292ba42cd8863f47662514865b73a336d08fce0`.
- Source ZIP SHA-256: `5131fa59d8a94028b3e75d110d8e0b0bc66d6a187ae3f78576e4587478e5c8dd`.
- Both checksums were independently checked against the downloaded artifact and passed.
- The packaged source ZIP contains this Stage261 governance document and the Stage261 patch script.
- Post-package inspection confirmed all five HTML, app.js and data-backup.js mirrors are identical; About/title/footer, backup metadata, Android version and application ID match; obsolete rewrite UI/controller is absent; all existing quality controls remain.
- **Real-device testing has not yet been performed.** This is an installable Debug beta APK; user installation and hands-on testing remain the next validation step.

Build run: https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/48838348091
