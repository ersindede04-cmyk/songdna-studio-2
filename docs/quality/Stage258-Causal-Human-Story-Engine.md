# MelodiDNA 8.5.3 — Stage258 Causal Human-Story Engine

## Why Stage258 exists

Four live lyric samples exposed a recurring failure that Stage257 did not solve: the model can create mood and poetic imagery, but often does not establish what actually happened, why the people acted as they did, or what changed. The fourth sample was more atmospheric and natural, yet the relationship remained undefined and the radio moment caused no consequential change.

Stage257 removed synthetic character/place/event assembly and handed story authorship to Gemini. That was necessary but insufficient: broad thematic freedom alone did not reliably produce a causal human story.

## Actual production change

Stage258 adds a causal story-design layer to the existing Stage257 creative-writer instruction. It is inserted into the prompt used by the existing `POST /api/lyrics` call. It does not add a Gemini call, a new backend route, a third output, or an automatic full-lyric rewrite.

Before drafting, Gemini is instructed to privately settle:
- who wants what now;
- what specific event, exchange, discovery or decision moves the situation;
- why it matters to these particular people;
- how each person responds;
- what changes by the end.

The blueprint is not returned to the user. It is a compact design discipline, not a fixed plot template.

## What is deliberately different

1. **Causality before imagery:** atmosphere alone is not accepted as a story. A consequential event, action, exchange or decision must move the emotional situation.
2. **Character agency:** characters have motives and make choices; a duet's second voice must add information or a distinct response.
3. **Adaptive story scale:** a song may be one decisive encounter, an aftermath, a confession, parallel choices or a longer chain. No mandatory three-act arc or manufactured twist.
4. **Section function:** sections add information or emotional movement rather than restating the theme.
5. **Story-owned chorus:** the hook must belong to this particular story, not be a transferable slogan.
6. **Earned details:** ordinary objects and nature remain allowed, but decorative inventories are discouraged.
7. **Structural originality:** vary the underlying human contradiction, relationship dynamic, initiating event, causal sequence, narrator stance and ending—not just nouns and locations.
8. **Music/lyric separation:** production terms must not leak into lyrics unless explicitly requested.

## Important Stage257 implementation correction

The Stage257 patch used over-escaped newline separators in its creative directive and prompt concatenation. Stage258 normalizes the known separators so the prompt is delivered as readable, distinct instruction paragraphs. This is a source-level correction; the workflow must confirm it against the extracted runtime.

## Preserved behavior

- 32-slot topic rotation and love pairing.
- User-provided story brief authority.
- Selected primary Music DNA and song language.
- Existing single `POST /api/lyrics` production path.
- Existing title + lyrics output contract.
- Successful-only cycle advancement and existing quality/editorial behavior.
- Five distributed `app.js` copies remain byte-identical.
- Android package identity `com.songdna.studio` and Render service configuration are untouched.

## Verification and honest limits

The Stage258 regression test checks prompt wiring, causal-story instructions, one-call routing, output contract and runtime mirror equality. The GitHub workflow also runs the existing story, fidelity, language and runtime tests on the exact extracted source.

Passing source tests do not prove artistic quality. The release gate still requires fresh live Gemini samples across different themes and Music DNA profiles, reviewed against the same independent rubric. Do not claim a quality score increase from prompt assertions alone.
