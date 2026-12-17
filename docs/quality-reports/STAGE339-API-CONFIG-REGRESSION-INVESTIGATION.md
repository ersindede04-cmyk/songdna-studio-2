# Stage339 API configuration regression investigation

## Report
A user reported that applying a LYRICMIND suggested phrase or saving a manual phrase replacement appeared to alter the configured API base URL and application access token.

## Initial source inspection
- The phrase replacement path writes only to the `lyricsResult` textarea and updates the in-memory lyric snapshot.
- The replacement path dispatches an `input` event on `lyricsResult`; it does not dispatch `change` on `apiBase` or `appToken`.
- The phrase replacement path contains no direct reference to `apiBase`, `appToken`, `songdna_api_base`, or `songdna_app_token`.
- The normal API settings persistence listeners are attached to `apiBase` and `appToken` change events, not to lyric textarea input events.
- The LYRICMIND review call uses the existing `/api/lyrics-audit` route and the configured API client; it does not write API configuration.

## Risk identified
The inherited Stage337 phrase-action listeners do not stop click propagation. Stage339 already adds propagation isolation to the phrase buttons and custom-save button. This must be covered by a regression test so future changes cannot accidentally let phrase actions trigger unrelated surrounding UI controls.

## Required verification
1. Confirm the Stage339 overlay installs `preventDefault()` and `stopPropagation()` on both the suggestion-apply button and manual-save button.
2. Confirm the apply/manual-save handlers do not write API configuration fields or local-storage keys.
3. Confirm the existing API settings and `/api/lyrics-audit` route remain unchanged.
4. Build and test the resulting APK before declaring the issue resolved.

## Status
Source-level inspection found no direct API-key or API-address mutation in the phrase replacement function. The user-reported runtime symptom is not yet reproduced. The regression test and full Stage339 build are required before claiming a fix.
