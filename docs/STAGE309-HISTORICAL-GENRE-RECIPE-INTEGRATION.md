# Stage309 — Historical Genre Recipe Integration

## Base and release identity
- Base: Stage308 (`556728dae494eb4f6306cf0b6bad70d55736f1c1`).
- Release: 8.5.52 / Stage309 / Android versionCode 152.
- Android application ID remains `com.songdna.studio`.
- Render/backend configuration is not modified or deployed.

## Changes
1. Replaced the generic Stage287 genre lens with seven compact, historically tested primary-DNA recipes: Organic Afro House, Turkish Pop, Emotional Trap/Cloud Rap, Boom Bap/Soul Hip-Hop, Melodic Rap/Hip-Hop/R&B, Melodic Trap, and Modern Trap/Drill. Arabesk and traditional fallbacks remain explicit.
2. Primary Music DNA is authoritative; secondary tags cannot replace it.
3. Stage302 `storyBrief` remains available to the lyric writer, but is creative direction rather than a checklist. The appended `writerDirective` is removed from the final prompt. The automatic conditional story-fidelity audit and full-lyrics repair loop are removed; the user brief/storyBrief remains in the initial prompt, while user-triggered manual editorial audit tools remain available and scores stay advisory.
4. Both automatic and custom routes now construct one final `buildGeminiInstructionEnvelope('lyrics', currentContext, makeLyricsPrompt(currentContext))`; the redundant preflight envelope and Stage285 prompt append are removed.
5. Stage288 remains available as a standalone ordered composer but no longer overwrites the Stage285 global symbol.
6. Stage308's conditional melodic-chorus editorial is also integrated into the active Stage287 lyrics prompt for melodic primary profiles; Stage288 retains its standalone implementation without aliasing Stage285.
7. Runtime copies and manifests are synchronized. Android package identity is unchanged; versionCode increments to 152.

## Preserved constraints
- One `/api/lyrics` generation request (existing language-repair behavior remains unchanged).
- No extra planner or additional Gemini call is introduced. The automatic conditional story-audit/repair calls are removed; user-triggered manual editorial checks remain. Existing language-validation fallback behavior is unchanged.
- No low-score generation/delivery gate and no automatic full-song rewrite.
- Styles + Lyrics product scope and selected production DNA remain unchanged.
- No Render service, backend archive, secret, environment variable, or deployment change.

## Validation
GitHub Actions run `49494633112` completed successfully on Stage309 commit `ecbbff14f9a06531d7c712f137d956d84344fa7b`.
- Focused regression suite: **38 passed, 0 failed**.
- Android build: Gradle 8.9, Java 17, Android SDK 35.
- APK identity verified by `aapt`: `com.songdna.studio`, version `8.5.52`, versionCode `152`.
- Debug APK SHA-256: `ccc8d0615d38a25dcfbcecba8ddfb96531dd1cdbff36095c27d096342f893e19`.
- Source ZIP SHA-256: `44d5660723886839ada83c4f7537dc6c2430c364563f4774815635024db6a6bc`.
- GitHub Actions artifact ID: `16857601999` (expires 2027-01-14).

The APK was built and its package/version identity verified in CI. It has **not** been physically installed and tested on a phone yet. Render/backend was not modified or deployed.
