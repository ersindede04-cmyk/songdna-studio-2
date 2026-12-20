# Stage353 — Genre-aware Turkish lexical packet expansion

## Goal
Increase the amount of useful, genre-matched Turkish language material available to the existing Gemini lyric writer without replacing the human-story architecture or adding another model call.

## Verified Stage352 baseline
- 535 records across 26 JSON collections.
- Stage288 already calls the Stage293 lexical selector and inserts the selected packet into the existing lyric prompt.
- Primary Music DNA selects the lexical family; selected folk form, tradition and region remain separate routing dimensions.
- Each candidate carries an expression, meaning and usage guidance.
- Stage288 previously requested five candidates; the selector capped the result at six.

## Stage353 change
- Stage288 requests up to 15 context-matched candidates.
- The selector allows up to 15 candidates.
- Exact duplicate expressions are removed across overlapping collections.
- Candidates remain optional. Gemini is instructed to use, adapt or omit them according to meaning, narrator, story and selected genre.
- Existing story engine, prompt ordering, specialist audits, API/backend and single lyric-generation request are preserved.

## Verification
- 45 targeted lexical, traditional-form, Arabesk Rap and Stage353 tests passed locally.
- Full Stage335–Stage353 regression suite: 97 passed, 1 skipped, 0 failed.
- Static checks confirm no additional Gemini request or backend endpoint.
- Live Gemini token/input inspection and physical-device acceptance remain pending the built APK and a real production test.

## Important measurement
The 15 is a maximum candidate packet, not a promise that every generation receives 15. Theme relevance may return fewer candidates. Gemini is not required to use all candidates; actual usage must be measured from generated lyrics separately.
