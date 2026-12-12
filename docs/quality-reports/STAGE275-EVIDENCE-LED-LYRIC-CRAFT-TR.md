# MelodiDNA 8.5.19 — Stage275 Evidence-led Lyric Craft

## Why this stage exists
Seven user-submitted lyric evaluations after Stage274 exposed recurring weaknesses: occasional unclear or unnatural phrasing, decorative details without narrative purpose, people reduced to roles, generic or misleading hooks/titles, rhyme-led lines, weak section progression and inconsistent duet continuity.

The seven-text sample is descriptive, not a controlled comparison against earlier versions. The 8.0+ target remains an editorial goal, not a claimed result.

## Stage275 changes
- Plain-meaning test before poetic ornament.
- Idiomatic native voice and precise verbs.
- Every detail must serve character, action or emotion.
- Character beyond occupation or symbolic role.
- Form-aware story progression without forcing plot into loops/vignettes.
- One song-specific chorus thought and title.
- Rhyme subordinate to meaning and natural stress.
- Primary Music DNA, BPM, energy and vocal roles preserved.
- Duet facts and object ownership tracked.
- Smallest-effective repair only.

## Guardrails
One existing /api/lyrics request; existing validation/retry/audit; Styles + Lyrics only; no extra planner/API, no score gate, no generation blocking, no automatic full-song rewrite, no third output. Android package remains com.songdna.studio. Render and default branch remain untouched.

## Validation boundary
CI verifies source transformations, tests, mirrors, backend check, Gradle 8.9 Debug APK and package/version metadata. It does not prove better lyrics. A blind matched six-brief comparison across Stage270, Stage272, Stage274 and Stage275 remains necessary. Audio claims require audio samples.