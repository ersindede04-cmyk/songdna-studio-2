# Stage309 — Historical Genre Recipe Integration

## Base and release identity
- Base: Stage308 (`556728dae494eb4f6306cf0b6bad70d55736f1c1`).
- Release: 8.5.52 / Stage309 / Android versionCode 152.
- Android application ID remains `com.songdna.studio`.
- Render/backend configuration is not modified or deployed.

## Changes
1. Replaced the generic Stage287 genre lens with seven compact, historically tested primary-DNA recipes: Organic Afro House, Turkish Pop, Emotional Trap/Cloud Rap, Boom Bap/Soul Hip-Hop, Melodic Rap/Hip-Hop/R&B, Melodic Trap, and Modern Trap/Drill. Arabesk and traditional fallbacks remain explicit.
2. Primary Music DNA is authoritative; secondary tags cannot replace it.
3. Stage302 `storyBrief` remains available to the lyric writer, but is creative direction rather than a checklist. The appended `writerDirective` is removed from the final prompt.
4. Both automatic and custom routes now construct one final `buildGeminiInstructionEnvelope('lyrics', currentContext, makeLyricsPrompt(currentContext))`; the redundant preflight envelope and Stage285 prompt append are removed.
5. Stage288 remains available as a standalone ordered composer but no longer overwrites the Stage285 global symbol.
6. Stage308's conditional melodic-chorus editorial is also integrated into the active Stage287 lyrics prompt for melodic primary profiles; Stage288 retains its standalone implementation without aliasing Stage285.
7. Runtime copies and manifests are synchronized. Android package identity is unchanged; versionCode increments to 152.

## Preserved constraints
- One `/api/lyrics` generation request (existing language-repair behavior remains unchanged).
- No extra planner or additional Gemini call introduced by this change.
- No low-score generation/delivery gate and no automatic full-song rewrite.
- Styles + Lyrics product scope and selected production DNA remain unchanged.
- No Render service, backend archive, secret, environment variable, or deployment change.

## Validation
Focused automated tests are defined in `build-stage309.yml`; this report must be updated with the actual GitHub Actions run and artifact SHA after CI completes. A successful CI build does not substitute for physical Android installation testing.
