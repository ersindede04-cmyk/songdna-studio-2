# Stage341 — Natural Language, Hook, Chorus and Flow Upgrade

## Verified base

Built on the exact source ZIP produced by the successful Stage340 / 8.5.81 / versionCode 181 workflow artifact. Stage329 / 8.5.72 is not used as the base.

## Changes

- Active Gemini lyric writer: adds a spoken-language read-aloud gate, a song-specific hook recall gate, a chorus anchor/development test, and genre-aware flow/breath guidance.
- LYRICMIND: checks idiomatic phrasing in full context and requires the reviewer to identify the exact chorus hook instead of rewarding a generic thematic summary.
- Music Fit: owns BPM, groove, phrase density, natural stress, breath/pause placement, cadence and musical hook function. Adds genre-aware Afro House and Emotional/Melodic Trap checks without fixed syllable quotas.
- Cultural DNA Fit retains its separate source-grounded cultural responsibility. Independent specialist scores remain separate; Final Gemini remains non-scoring.

## Preserved

Stage340 story causality, human-first writing, object neutrality, API guards, two-touch phrase editing, runtime mirrors, low-score advisory behavior, one lyric generation request and no automatic full-song rewrite.

## Release

- Version: 8.5.82
- Stage: 341
- Android versionCode: 182
- Application ID: com.songdna.studio
- Render: unchanged / not deployed

## Additional P1 — Context-Locked Editorial Suggestions

A fluent replacement is not a good correction when it belongs to another subject or scene. Every suggestion must be checked against the actual topic, story plan, protagonist, relationships, conflict, point of view, chronology, setting, atmosphere, emotional progression and adjacent lines.

- LYRICMIND preserves the same local semantic role and song-specific vocabulary field.
- Independent Story Editor cannot introduce a new prop, character, place, event, motive or unsupported resolution.
- Music Fit may improve cadence and breath, but cannot change the subject, action, scene or story meaning.
- Cultural DNA Fit cannot inject unsupported dialect, regional words or decorative tradition markers.
- Final Gemini receives the topic/scene/mood/atmosphere/story-plan context and rejects semantically drifting suggestions, even if they are fluent.
- The active writer chooses words from the actual topic and story arc; interchangeable filler is not accepted.
- If no clearly better, context-faithful replacement exists, the engine leaves the suggestion empty rather than inventing one.

This is an editorial constraint, not a fifth score or a new Gemini generation call. Four specialist scores remain independent; Final Gemini remains non-scoring.

Validation note: the active writer prompt remains within the inherited 5,000-character budget; the focused and inherited regression suite passes locally.

CI rerun requested after compacting the active prompt to remain under the 5,000-character regression limit.

Final CI base: exact Stage340 artifact checksum verified before applying this patch; prompt remains under 5,000 characters.
