# MelodiDNA Stage284 — LYRICMIND Read-only Repair

Stage284 is based on Stage283. It changes only lyric review and the song-idea field, preserving the Android package ID, Stage283 hybrid Music DNA guidance, and two-output generation contract. It does not change the Render backend; Stage252 remains the sole approved backend reference.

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
Focused tests cover read-only single-request review, UI states, isolated clear behavior, synchronized mirrors, and Android identity. The full historical suite is reported without suppressing failures. Stage283 baseline: 274 tests, 221 passed, 53 failed. A CI pass is not a substitute for physical Android device testing. No Render production or default branch changes.
