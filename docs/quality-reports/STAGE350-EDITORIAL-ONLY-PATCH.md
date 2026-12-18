# MelodiDNA Stage350 — Editorial-only patch

## Scope
This patch is limited to the editorial trigger after lyric generation. The established single-button orchestration remains unchanged.

## Correct user interaction
- The user presses only the master `LYRICMIND · Tüm Motorlarla Denetimi Başlat` button.
- That single action starts the existing specialist workflow.
- The four existing specialist engines run in their established sequence: LYRICMIND, independent story review, Cultural DNA Fit when applicable, and Music Fit.
- The workflow does not require separate manual buttons for each specialist. No per-engine buttons are added.
- After the specialist reports are ready, the existing final Gemini editor compares the reports, resolves evidence-based disagreements and prepares phrase-level suggestions.
- Original lyrics remain unchanged until the user explicitly applies a suggestion.

## Finding
The Stage349 generation handler called `window.SongDnaRunLyricsCoherenceAudit()` immediately after lyrics and Styles were ready. This started a standalone LYRICMIND audit without the user's explicit master-button action.

## Change
- Removed only that post-generation automatic audit invocation and its now-unused local result variables.
- Kept the master Lirik Mind button and the existing unified sequential specialist workflow intact.
- Kept the four existing specialist reviews and final Gemini adjudication intact.
- Updated the completion status so it no longer claims an automatic score was produced.
- Synchronized the existing Android/web `app.js` mirrors.
- Added regression assertions for the one-button entry point, sequential specialist order, absence of per-engine manual buttons, and final Gemini adjudication.

## Explicit non-changes
- No lyric generation prompt, generation request, output format or production flow changes.
- No backend, API contract, Render configuration or deployment changes.
- No new engine, no new automatic Gemini request, no automatic rewrite.
- No UI redesign, navigation change, tablet-layout change or theme change.
- No changes to the four-engine sequence or their responsibilities.

## Validation
The Stage350 workflow rehydrates the checksum-verified Stage347 source artifact, applies the existing Stage348 and Stage349 patches unchanged, then applies this minimal Stage350 patch. It runs the existing regression suite plus Stage350 orchestration-isolation tests, checks runtime mirrors, and builds/verifies the Android debug APK.
