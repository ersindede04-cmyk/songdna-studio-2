# Stage252 APK — Story Pipeline Static Audit

Date: 2026-12-10  
Artifact: `MELODYDNA-8.1.1-STAGE252-ANDROID-APK`  
GitHub Actions run: `48479219561`  
Artifact ID: `16369506979`  
APK SHA-256: `f074ed638d691b41e1a848cf7392ef814904272a548ff3a0d5df654381a920e7`

## Artifact identity caveat

The artifact name says Stage252 / 8.1.1, but the APK's embedded `assets/BUILD_MANIFEST.json` and `BUILD_PACKAGE_MANIFEST_STAGE251.json` identify version 8.1.0, Stage251, Android versionCode 96, applicationId `com.songdna.studio`. This is an identity mismatch. The APK was therefore used only for read-only runtime inspection, not treated as the canonical editable Stage252 source archive.

## Static integrity checks

- APK extracted from the existing GitHub Actions artifact; SHA-256 matches the recorded artifact value above.
- Root runtime assets and `assets/www/` mirrors are byte-identical for `app.js`, `story-dna-engine.js`, `story-diversity-engine.js`, `original-story-memory-engine.js`, and `lyrics-coherence-engine.js`: 5/5 PASS.
- Node.js syntax checks for those five embedded JavaScript assets: 5/5 PASS.
- This is static inspection of APK-embedded assets, not a source-archive integrity check, app runtime test, device test, or live Gemini test.

## Actual client story flow observed

1. A non-empty `naturalCommand` is the authoritative user story request; it bypasses the automatic story cycle.
2. When the field is empty, the client selects from its local 32-slot paired story schedule and builds a seed locally. Story DNA and cross-song Original Story Memory checks run before lyrics generation.
3. The client builds `approvedStoryPlan` from the seed and includes a detailed `lyricsAnchor` plus memory guidance in the `/api/lyrics` prompt.
4. The client deliberately does **not** call `/api/story-plan`. The embedded comment explains that the old Stage198 server-side five-step story policy conflicts with the client-owned 32-slot schedule.
5. After the first lyrics response, the client checks language/format and blocked automatic motifs. Specific motif/language failures can trigger a bounded repair attempt.
6. If a user story or approved automatic plan exists, the client calls `/api/lyrics-audit` with a strict story-fidelity schema. A material deviation can trigger one limited lyrics repair and a second fidelity audit.
7. If the single repair still fails the story-fidelity gate, the client aborts before writing story memory or advancing the cycle. After successful delivery, the client advances the automatic cycle and writes Story DNA / Original Story Memory.
8. The general editorial audit runs after lyrics are shown; its quality score is advisory and does not gate the first valid lyrics output.

## Implication for Stage253 work

- The client already has a local story cycle, causal-coherence selection, cross-song memory, approved-plan anchoring, post-generation story-fidelity audit and one bounded repair.
- The immediate quality gap is therefore not solved by replacing the 32-slot story cycle or duplicating its memory logic. The highest-value first improvement is to strengthen the backend's `/api/lyrics` and `/api/lyrics-audit` instructions while preserving the exact client request/response contract.
- The new Stage253 quality prompt module is wired to those existing endpoints. It also strengthens `/api/story-plan`, but that endpoint is not called by this inspected client build.
- A future integration of server-assisted story-plan expansion must preserve the client's themeType/category schedule, user-story priority, Story DNA and memory checks, and success-only cycle writes. It must not silently replace the client cycle.
- The complete canonical Stage252 editable source archive was not found in the inspected GitHub branch trees or the Library search. APK assets are useful for diagnosis but are not a safe substitute for the complete source project.

## Status

- APK asset static inspection: COMPLETE.
- Runtime mirror integrity: PASS (5/5).
- JavaScript syntax: PASS (5/5).
- Real Android/WebView execution: NOT TESTED.
- Real Gemini/Render execution of the new Stage253 prompt: NOT TESTED.
- APK source edits or rebuild: NOT PERFORMED.
