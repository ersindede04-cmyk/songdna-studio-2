# Stage314 — Gemini-Originated Story in the Existing Lyrics Request

## Goal
When the user supplies a story idea, preserve its premise, people, relationships, facts and intended emotion. When no story idea is supplied, Gemini itself originates a fresh, coherent human-experience premise and writes the lyrics from it in the same existing `/api/lyrics` request.

## Implementation
- Remove Stage302 local story-seed generation from the active lyric-generation path.
- Stop loading and packaging the Stage302 local story generator in web and Android runtime assets.
- Remove the local story-seed and story-directive fields from the Stage287 selected-input payload.
- Make the Stage288 automatic-story instruction explicit: Gemini originates the premise inside the same response, then writes the song.
- Preserve Stage285's seven historically tested primary-genre recipes and Stage288's ordered natural-language/editorial priorities.
- Keep user-provided story ideas authoritative.
- Keep selected song language, primary Music DNA, BPM, vocal identity, Styles + Lyrics output, advisory scoring and user-controlled section rewrite unchanged.
- Do not add a planner, a second Gemini request, another API route, a new quality gate or automatic full-song rewriting.

## Verification
Focused regression tests cover automatic story origination, user-brief priority, all seven Stage285 genre recipes, removal of the local story engine, and synchronized web/Android runtime mirrors.

## Scope
Client-side only. Render backend, API routes, authentication, environment variables and deployment configuration are unchanged. An APK build and real lyric-artistry review are reported separately by the Stage314 workflow and subsequent matched-genre lyric tests.
