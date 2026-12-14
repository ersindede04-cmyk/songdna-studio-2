# MelodiDNA Stage302 — Human-event-first story architecture

## Structural change
Stage301 retained a 32-production paired category rotation, but the automatic lyric route primarily passed a broad creative territory to Gemini. The rotation itself was not the missing piece: the missing piece was a concrete, differentiated human-story concept before lyric writing. Stage302 changes the automatic story brief, not the Music DNA catalogue or lyric scoring system.

## Automatic-story flow
1. The existing Stage237 rotation remains authoritative: 16 non-romance categories, each followed by its paired romance story. Only successfully delivered automatic lyrics advance the rotation.
2. Stage302 selects a human-centered concept for that exact cycle slot. Each concept defines a meaningful human situation rather than a profession, location or object list.
3. The concept varies human stakes, narrator point of view, narrative lens and possible ending tone. The selected ending is guidance, not a forced outcome.
4. The lyric prompt requires causal progression: what the person wants, why the event matters now, what decision is made and what changes because of it.
5. Settings and objects are optional. They may appear only when they reveal character, cause an event, change a relationship or carry necessary emotion.
6. Profession is background when relevant; lyrics must not become technical descriptions of tools, workshops or routine work.
7. Successfully delivered automatic songs are recorded in separate Stage302 memory. Failed, cancelled and custom-request generations do not advance this memory.
8. User-entered story requests remain on their existing path and are not overwritten by automatic concepts.

## Preserved behavior
- Existing 16 non-love / 16 paired-love rotation.
- Existing Music DNA profiles, genre adaptation and vocal direction.
- Existing natural-language and singability standards.
- Existing independent editorial scoring dimensions and calibrated Music Fit assessment remain untouched.
- Existing manual word-substitution and user-selected-section Gemini rewrite workflow remain untouched.
- No new generation gate, low-score rejection or full-song automatic rewrite is introduced.
- Story guidance explicitly subordinates itself to the selected Music DNA and established lyric-quality standards.
- Existing editorial scoring remains advisory and does not block lyric delivery.
- Existing backend/API contract and Android application ID `com.songdna.studio`.
- No Render deployment, branch, environment, backend or API configuration change.
- No additional Gemini/API call; the new concept is assembled locally and added to the existing lyrics prompt.

## Validation
Stage302-specific tests cover the 16+16 concept inventory, correct love/non-love pairing, event-first prompt rules, successful-only memory, narrative variation, automatic-only integration, runtime mirror equality and synchronized release identity. Focused legacy story suites cover Stage190, Stage197, Stage252, Stage258, Stage765 and Stage768.

The historical `tests/test-stage237-story-architecture.js` fails on the pristine Stage301 baseline because its hard-coded Stage198 backend SHA-256 (`c90bc5...`) does not match the Stage301 source archive's existing `backend/server.js` hash (`7c8e54...`). This was reproduced against the unmodified Stage301 ZIP before applying Stage302. The Stage302 patch does not modify backend files; the stale historical test is not used as a Stage302 regression gate.

## Release identity
- Stage: 302
- Version: 8.5.44
- Android versionCode: 144
- Android application ID: `com.songdna.studio`
- Render: unchanged / not deployed
- APK: not built as part of the initial Stage302 source implementation
