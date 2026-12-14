# Known Build Failures and CI Guardrails

Last reconstructed: 2026-12-13
Applies to: MelodiDNA Android source packages and GitHub Actions build workflows.

This document was recreated after the repository copy could not be found. It records only failures and constraints that were actually observed in the available Stage285 artifact and Stage286 preparation. It is not a claim that every historical failure in the project has been catalogued.

## 1. Confirmed historical observations

### Stage285 full-suite result
- The Stage285 workflow produced a Debug APK successfully using Gradle 8.9.
- Its archived full test suite reported 288 tests: 232 passed and 56 failed.
- Review notes from that run identify stale version assertions (some tests expected older app versions such as 7.97.0 while the source package identified a newer version) among the failures.
- Therefore, a non-zero legacy full-suite result must not be silently described as a clean pass. Preserve the complete log and classify failures individually before deciding whether they are release-blocking.
- A successful APK build does not imply that the entire historical test suite passed.

### Stage286 focused source validation
The prepared Stage286 source package was previously checked outside GitHub:
- Focused Stage252 story-fidelity, Stage285 genre-approach, and Stage286 human-songwriting tests: 18 passed, 0 failed.
- JavaScript syntax checks passed for app.js, stage286-human-songwriting-core.js, backend/server.js, and root server.js.
- `npm --prefix backend run check` passed.
- Runtime asset mirrors and root/backend server copies were verified identical.
- Source ZIP integrity and its recorded SHA-256 were verified at that time.
- These checks do not prove that an Android APK builds, that Gemini live requests work, or that the app passes physical-device testing.

### Stage286 build environment limitation
- The local build environment used during preparation had Java 21 but no Gradle executable, no Gradle wrapper in the prepared source archive, no Android SDK, and no `aapt`.
- Downloading a Gradle distribution was blocked by DNS/network resolution.
- Consequently, no local Stage286 APK was produced and no Android build result should be inferred from JavaScript tests.

## 2. Repository and source-package hazards

- The GitHub branch `stage286-human-songwriting-apk` was found to be a partial overlay, not a complete Stage286 source snapshot.
- The branch's Stage286 helper and backend differed from the locally validated Stage286 package.
- The branch did not contain the Stage286 package manifest, Android Gradle app configuration, or a Stage286-specific build workflow when inspected.
- The default branch's `.github/workflows/build.yml` was identified as a Stage254 workflow. It must not be repurposed by changing only its display name or a few version strings.
- The locally prepared Stage286 ZIP was not present in the current repository tree at the time of this document's reconstruction. A build workflow must verify the exact Stage286 source archive and checksum before extracting or building it.

## 3. Mandatory pre-build checks

A Stage286 build workflow must fail early unless all of the following are true:

1. The source archive exists and its SHA-256 matches an explicitly pinned expected value.
2. ZIP CRC validation succeeds.
3. Extraction rejects absolute paths, parent traversal (`..`), and symbolic-link entries.
4. The extracted project contains its Stage286 package manifest, `app.js`, `backend/server.js`, `backend/package.json`, `android-wrapper/settings.gradle.kts`, `android-wrapper/app/build.gradle.kts`, Android manifest, and Stage286 focused tests.
5. The manifest, Gradle config, and package metadata agree on Stage286, version 8.5.30, versionCode 130, and applicationId `com.songdna.studio`.
6. The Android build uses the project's specified Gradle 8.9 toolchain and compatible Java/Android SDK setup.
7. The Stage286 focused tests and JavaScript/backend syntax checks run against the extracted Stage286 project, not an unrelated repository overlay.
8. The generated APK is checked for package identity and version, then SHA-256 is calculated and included in the build artifact.
9. The artifact includes the APK, exact source archive, build information, checksum file, and test summary/log.

## 4. Preservation and safety constraints

- Do not deploy to Render as part of an Android APK build.
- Render tarafında Stage252 tek onaylı backend referansıdır. Bu Android build işlemi Stage252 üretim servisini değiştirmez; servis değişikliği ayrı ve açık onay gerektirir.
- Do not change the default application branch, merge the Stage286 branch, or publish/release the APK without explicit user approval.
- Do not overwrite a known-good Stage285 artifact.
- Do not mark a build successful until the workflow reports success and the APK artifact is downloaded and independently checksum-verified.
- If source identity, package metadata, or checksum is missing or inconsistent, stop rather than guessing.

## 5. Failure reporting

For every failed build, retain:
- workflow run URL and commit SHA;
- failing job and step;
- relevant error excerpt;
- source archive SHA-256;
- whether failure occurred during source validation, tests, Gradle configuration, dependency resolution, compilation, packaging, or artifact upload.

Separate legacy test failures from new Stage286 regressions. Never suppress or relabel failures merely to obtain a green workflow.
