# MelodiDNA Turkish Lexical Libraries

## Scope

The unified lexical system contains 16 separate JSON collections and 279 curated records:

- Stage293 traditional core: Folk/Ozanlık (23), TSM/Güfte (13), Arabesk (20)
- Stage298 shared and traditional silos: Living daily Turkish (30), Folk (40), Arabesk (25), TSM (20)
- Stage299 modern genre lexicons: Pop (12), Hip-hop/Rap (12), Modern Trap (12), Emotional Trap/Melodic Rap (12), Rock (12), Dance Pop (12), House (12), Afro House (12), Electronic (12)

These are curated, contextual starter libraries, not a complete dictionary or statistically frequency-ranked corpus. Individual expressions are not claimed to be frequent merely because they are included. Research notes and scope limits are recorded in `modern-genre-research-index.json` and the Stage299/Stage300 quality reports.

## Record model

The selector normalizes the existing library formats into a common runtime record:
- expression and plain-language meaning
- emotion/theme labels
- genre/tradition and register
- language tag (`tr`, `en`, or `tr-en`)
- communicative/music function
- provenance/source note
- contextual usage guidance

`source-attested` means documented usage, not authorship or coinage. `general-language` means a common expression, not artist attribution. `curated-guidance` / `curated-genre-editorial` are editorial retrieval cues, not quotations or fixed traditional idioms.

## Retrieval and production integration

`selector.js` exports:
- `detectGenre(musicDNA, requestText)`
- `detectThemes(requestText)`
- `retrieveLexicalPacket({ musicDNA, requestText, region, tradition, limit })`

The existing Stage288 prompt synthesis already calls the Stage293 global selector at the lyric prompt assembly stage. The generated browser bundle remains `stage293-lyric-language-libraries.js`, so the existing script loading path and Stage288 API are preserved. No second Gemini request is added.

Primary Music DNA selects the vocabulary family. A shared living-Turkish collection is available alongside the matching genre library. Traditional and ritual vocabulary remains separated from modern genres. The selector is deterministic, theme/emotion-aware and capped at six records; Stage288 currently requests five.

English/hybrid expressions are optional and limited to one candidate per packet. The model is told not to use any expression unless it fits the narrator, meaning and story naturally. Meaning and natural Turkish take priority over rhyme.

## Rebuild browser runtime

From the repository root:

```bash
python scripts/build-stage293-lexical-runtime.py .
```

The build script validates all 16 source collections and regenerates `stage293-lyric-language-libraries.js` from the Node-compatible selector and JSON files.

## Tests

Run the Stage300 selector regression tests with:

```bash
node --test tests/test-stage300-unified-lexical-engine.js
```

The test suite covers library integrity, genre routing, cross-genre contamination, English/hybrid cap, browser bundle compatibility and the unchanged Stage288 selector contract.

## Quality and cultural safeguards

- Expressions are retrieval candidates, never mandatory lyric tokens.
- Do not force rhyme, awkward grammar, inversions or unnatural slang.
- Do not inject English merely to make a lyric sound modern.
- Do not infer or fabricate regional dialect.
- Alevi-Bektashi ritual terminology is used only when that specific tradition is explicitly selected and contextually appropriate.
- Afro House vocal patterns are treated as performance devices; do not invent African-language or ritual phrases.
- Do not copy existing song lyrics or imitate a living artist's distinctive style.
- No scoring, story engine, UI, Render backend, Android package identity or output-count change is part of Stage300. Render Stage252 remains the sole approved backend reference.

## Research references

Modern genre research is indexed in `modern-genre-research-index.json`. Traditional-language research is documented in the Stage298 report and the source notes of the original libraries. The research supports genre-level language distinctions and contextual retrieval; it does not establish statistical frequency for every individual entry.
