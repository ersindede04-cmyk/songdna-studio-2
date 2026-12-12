# MelodiDNA — Known Build Failures and Recovery Guide

**Scope:** engineering notes from the Stage284 LYRICMIND repair and Android Debug APK pipeline.  
**Observed date:** 2026-12-12 (UTC).  
**Repository branch at time of writing:** `stage284-lyricmind-repair`.  
**Production boundary:** Stage252 Render remains protected. This guide does not authorize Render deploys, production config changes, merges to the default branch, or Android release signing.

This document records failures actually observed in CI, their verified causes where known, and a repeatable recovery procedure. Treat unverified diagnoses as hypotheses, not facts.

---

## 1. Verified Stage284 build outcome

The final Stage284 CI run completed successfully:

- Workflow run: [49037857330](https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/49037857330)
- Version: `8.5.28`
- Android `versionCode`: `128`
- Android `applicationId`: `com.songdna.studio`
- Gradle: `8.9`
- Build type: Android Debug APK
- Focused tests: **5 passed, 0 failed**
- Gradle APK build: **BUILD SUCCESSFUL**
- APK package/version metadata check: passed
- Artifact upload: passed

The APK SHA256 recorded by CI:

```text
fcbb49fc656490eff10fc8e53a46ee026da39f5662be0e2c5b5f44bde0ac6e81  MELODYDNA_8_5_28_STAGE284_LYRICMIND_REPAIR_DEBUG.apk
```

The source ZIP SHA256 recorded by CI:

```text
c7f54cc358b3bc63bfd8f6bfcf377ea06531f9f57014f8fb7a7880e81d532ffc  MELODYDNA_8_5_28_STAGE284_LYRICMIND_REPAIR_SOURCE.zip
```

These hashes are copied from the generated `SHA256SUMS.txt` inside the successful artifact. Recompute them after downloading before relying on a local copy.

**Important:** CI success does not mean all historical tests pass and does not constitute a physical Android device test.

---

## 2. Failure: runtime mirror files were stale after patch application

**Observed in:** failed workflow runs [49037496280](https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/49037496280) and [49037520672](https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/49037520672).

**Exact CI evidence:**

- `AssertionError: www/app.js must mirror app.js`
- Test: `tests/test-stage251-unified-song-idea.js`
- Test: `mirrors and Android identity are synchronized`
- First failed focused run: **3 passed, 2 failed**.

**Verified cause:** the Stage284 patch updated the canonical root `app.js` / `index.html`, but some copies in the web and Android runtime asset trees still contained the older ZIP contents. The workflow then correctly rejected the inconsistent source tree. The problem was not solved by weakening or deleting the mirror test.

**Repair applied:** after applying the patch, the workflow explicitly copies canonical files to all expected runtime destinations before running tests:

- `app.js` → `www/app.js`
- `app.js` → `android-wrapper/app/src/main/assets/app.js`
- `app.js` → `android-wrapper/app/src/main/assets/www/app.js`
- `app.js` → `android-wrapper/app/src/main/assets-runtime/www/app.js`
- `index.html` → corresponding `www`, Android `assets`, `assets/www`, and `assets-runtime/www` copies
- `interface-localization.js` → its existing web/Android runtime copies

**Prevention rule:** whenever a patch changes a canonical runtime file, synchronize every project-defined mirror before testing. Keep byte-for-byte `cmp` checks. Do not remove mirror assertions to make CI green.

Example validation:

```bash
cmp app.js www/app.js
cmp app.js android-wrapper/app/src/main/assets/app.js
cmp app.js android-wrapper/app/src/main/assets/www/app.js
cmp app.js android-wrapper/app/src/main/assets-runtime/www/app.js
```

Also compare every mirrored HTML/localization file that the project test suite treats as canonical.

---

## 3. Failure: repeated workflow runs and duplicate builds

**Observed in:** Stage284 runs `49037836244` and `49037857330` ran close together and both reached successful APK upload.

**Cause:** more than one push/commit triggered the same branch workflow while an earlier run was still queued or running. The result was duplicated CI work and two artifacts for the same intended release.

**Prevention:**

1. Before pushing a “trigger” commit, query the branch's latest Actions runs.
2. If a run is already queued or in progress for the intended commit, wait for it; do not create a no-op commit just to retrigger.
3. Compare each run's `head_sha` with the branch head. Only treat an artifact built from the intended commit as the release candidate.
4. Prefer a workflow concurrency group for one build per branch/ref, with a deliberate cancellation policy. Do not cancel a useful in-progress build without checking its state.
5. When duplicate successful artifacts exist, use the newest intended commit's artifact and verify its embedded `BUILD-INFO.txt` and `SHA256SUMS.txt`.

---

## 4. Historical suite: 57 failures must be classified, not hidden

The Stage284 workflow ran the complete historical suite and preserved its output:

- Total: **278**
- Passed: **221**
- Failed: **57**

The workflow step itself completed successfully because it is configured to retain the full-suite report without suppressing failures. This is **not** a claim that all 278 tests passed.

### 4.1 Tests with old fixed-version or fixed-stage assumptions

Examples observed in the log:

- Stage107 production-hardening expected `versionCode = 83`.
- Stage177 expected the exact `6.2.0 postGemini` contract.
- Stage206 / Stage229 release identity and integrity assertions.
- Stage236 brand cleanup and localization assertions, including a test expecting all 28 interface locales.
- Stage70 deployment config and Stage766 Render contract expected an old Android version code.
- Stage88 / Stage92 / Stage93 Android compatibility tests expected older release identities.

These tests may be stale because the project has moved beyond the historical version they assert. **Do not automatically mark them obsolete.** Review whether they still protect a live compatibility contract. Update an assertion only when the intended current contract is documented and independently verified.

### 4.2 Tests that may represent real behavior or contract regressions

The same historical run also reported failures involving:

- Stage210 LYRICMIND editorial scoring assumptions.
- Stage225 / Stage226 quality, originality, cultural fit, and Music Fit contracts.
- Stage241 editorial gate and natural-command placement.
- Stage242 lyric preservation and Gemini transient retry behavior.
- Stage242 Android package compatibility.
- Stage244 / Stage245 Gemini fallback pool, cooldown, and retry behavior.
- Stage244/245 Render overlay assumptions involving the pinned Stage198 archive.
- Stage246 advisory-only editorial review and generation-only prompt assumptions.
- Stage247–249 release identity, runtime mirrors, and Stage198 Render pin.
- Stage251 audit recommendation/drawer and release-integrity tests.
- Stage254 runtime integration.
- Stage267–277 automatic generation route and songwriting guidance activation.
- Stage280/281/283 production-route and mirror synchronization checks.

These are not safe to dismiss as historical noise. For each failure, inspect the assertion and current implementation, determine whether the feature/contract is still required, and either repair the implementation or update the test with an explicit rationale. Preserve a failure report for comparison.

### 4.3 Full-suite failure inventory

The Stage284 `full-test-suite.log` contains the exact assertion text and stack context. The failed test identifiers included:

```text
Stage107
Stage177
Stage206
Stage210
Stage225
Stage226 (two checks)
Stage229
Stage231
Stage236 (two checks)
Stage241 (two checks)
Stage242 (three checks)
Stage244 (three checks)
Stage245 (three checks)
Stage246
Stage247
Stage248
Stage249
Stage251 audit recommendation and release integrity
Stage254
Stage267
Stage268
Stage269
Stage269A
Stage270
Stage271
Stage272
Stage273
Stage274
Stage275
Stage276
Stage277
Stage280
Stage281
Stage283
Stage70 deployment config
Stage766 Render contract
Stage88 Android upgrade compatibility
Stage92 backup version compatibility
Stage93 final release version
```

The inventory is grouped by stage and does not replace the detailed log. Some stages contain multiple independent failing assertions; this is why the count of failed tests is larger than the number of stage labels above.

---

## 5. Required pre-build checklist for future stages

Run these checks in order. Stop and fix the first real failure rather than skipping it.

1. **Protect production:** confirm the intended branch is isolated. Do not deploy or modify Stage252 Render. Keep the Stage198 Render pin unchanged unless explicitly authorized.
2. **Confirm source base:** record the exact base commit, source artifact ID, and source ZIP SHA256. Never assume an artifact name alone proves its contents.
3. **Apply patch once:** fail clearly if the patch target or expected insertion point is missing. Avoid silently applying partial edits.
4. **Synchronize mirrors:** copy canonical app/HTML/localization assets to all expected web and Android runtime destinations.
5. **Check mirror equality:** use byte-for-byte `cmp` checks and preserve the tests.
6. **Check Android identity:** verify `applicationId = com.songdna.studio`, expected versionName/versionCode, and Gradle 8.9. Do not change package identity to make an old test pass.
7. **Run focused tests:** include the new stage tests and the relevant existing contract tests. Report the exact count.
8. **Run historical suite:** retain full logs and report passed/failed counts honestly. Classify failures; do not hide or blanket-ignore them.
9. **Build APK:** use the project's configured Gradle wrapper and expected task. Stop if Gradle fails.
10. **Inspect APK metadata:** use `aapt dump badging` or equivalent to verify package name, versionCode, and versionName inside the APK—not only in Gradle source.
11. **Hash deliverables:** generate `SHA256SUMS.txt` for APK and source ZIP after build. Recompute locally after download.
12. **Upload and inspect artifact:** ensure the artifact contains APK, source ZIP, hash file, build info, test summary, and full test log.
13. **Device test disclosure:** state explicitly whether a real Android device install/launch/generation test was performed. A CI build alone is not a device test.
14. **No premature success claim:** do not provide a download link until the artifact is uploaded and its exact path/identity has been verified.

---

## 6. LYRICMIND-specific regression guard

The Stage284 repair intentionally made the audit read-only and user-controlled:

- One focused `/api/lyrics-audit` request from the LYRICMIND button.
- Visible pending, success, and failure states.
- No automatic phrase replacement, full-song rewrite, score gate, or extra Stage254 story-quality request from this button.
- Preserve the generated lyrics if the audit fails.
- Preserve existing issue highlighting and user-controlled suggestions/replacements.
- The “Temizle” control clears only the song-idea text field.

Future changes must not restore automatic whole-song rewriting or block lyric generation as a side effect of an editorial audit. Add tests for the request count, state transitions, non-destructive behavior, phrase selection, and isolated clear action.

---

## 7. Production and release boundary

- Stage252 Render is retained and was not changed by the Stage284 repair.
- Stage198 Render overlay/pin is a compatibility contract in the historical test set; verify it before any future backend work.
- No default-branch merge was performed as part of Stage284.
- The generated APK is a Debug beta artifact, not a signed Play Store release.
- No physical Android device test was performed by CI.

**Rule for future agents:** when encountering a similar failure, consult this file first, reproduce the failure, inspect its evidence, and fix the underlying cause. Never bypass a test solely to obtain a green workflow.
