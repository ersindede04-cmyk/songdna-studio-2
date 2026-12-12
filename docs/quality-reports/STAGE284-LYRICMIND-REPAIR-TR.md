# MelodiDNA Stage284 — LYRICMIND Read-only Repair

Stage284 is based on Stage283. It changes only lyric review and the song-idea field, preserving the Android package ID, Stage283 hybrid Music DNA guidance, two-output generation contract, and Stage198 Render production pin.

## LYRICMIND
- The primary button sends one focused /api/lyrics-audit request.
- It shows pending, completed, and failure states.
- It does not call independent score engines, automatic phrase correction, story-quality follow-up, or full-song rewrite.
- Existing phrase highlighting and user-controlled suggestion/replacement UI remains.
- Audit failure preserves generated lyrics and never blocks delivery.

## Song idea field
A dedicated Clear button empties only naturalCommand, refreshes the counter/help through the input event, and leaves the field focused.

## Identity
Version 8.5.28, versionCode 128, applicationId com.songdna.studio, Gradle 8.9, Android Debug APK.

## Validation
Focused tests: 5 passed, 0 failed. Android Debug APK build and package/version verification passed in [workflow run 49037857330](https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/49037857330). The full historical suite reported 278 tests, 221 passed, and 57 failed; these failures are retained for classification rather than hidden. Stage283 baseline was 274 tests, 221 passed, and 53 failed. See [Known Build Failures and Recovery Guide](../engineering/KNOWN_BUILD_FAILURES.md) for observed causes, evidence, and prevention steps. A CI pass is not a substitute for physical Android device testing. No Stage252 Render production or default-branch changes.
