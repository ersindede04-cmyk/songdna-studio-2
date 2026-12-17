# MelodiDNA Turkish Lexical Libraries

## Scope
The unified lexical system contains 16 separate JSON collections and **402 curated records** after Stage343 (previously 279; +123 new entries).

Stage343 added original, research-guided expressions and phrase groups across all 16 collections:
- Anadolu Halk/Ozanlık: 23 → 31
- Türk Sanat Müziği/Güfte: 13 → 21
- Türk Arabesk: 20 → 28
- Yaşayan günlük Türkçe: 30 → 38
- Türk Halk Müziği söz varlığı: 40 → 48
- Arabesk ek kütüphanesi: 25 → 33
- TSM ek kütüphanesi: 20 → 28
- Modern Pop: 12 → 20
- Hip-hop/Rap: 12 → 18
- Modern Trap: 12 → 20
- Emotional Trap/Melodic Rap: 12 → 19
- Rock: 12 → 19
- Dance Pop: 12 → 20
- House: 12 → 19
- Afro House: 12 → 20
- Electronic: 12 → 20

These are curated, contextual lexical libraries, not a complete dictionary or statistically frequency-ranked corpus. Individual expressions are not claimed to be frequent merely because they are included. Stage343 additions are original editorial candidates informed by public linguistic, cultural and genre research; they are not copied song lyrics.

## Record model
The selector normalizes existing formats into a common runtime record:
- expression and plain-language meaning
- emotion/theme labels
- genre/tradition and register
- language tag (`tr`, `en`, or `tr-en`)
- communicative/music function
- provenance/source note
- contextual usage guidance

`source-attested` means documented usage, not authorship or coinage. `general-language` means a common expression, not artist attribution. `curated-guidance` / `curated-genre-editorial` are editorial retrieval cues, not quotations or fixed traditional idioms.

## Retrieval and production integration
The selector API remains unchanged:
- `detectGenre(musicDNA, requestText)`
- `detectThemes(requestText)`
- `retrieveLexicalPacket({ musicDNA, requestText, region, tradition, limit })`

Stage288 prompt synthesis continues to call the existing selector. No additional Gemini request, audit engine, or runtime layer is added. Primary Music DNA selects the vocabulary family; shared living Turkish is available alongside the matching genre library. Traditional and ritual vocabulary remains separately routed from modern genres.

The selector is deterministic, theme/emotion-aware and capped at six records; Stage288 currently requests five. Added records expand the candidate pool, not the number of words forcibly injected into prompts.

## Research method and limits
Research references are indexed in `modern-genre-research-index.json`. TDK and Turkish corpus resources support idiom verification and natural-language usage; folk repertoire and academic güfte studies inform traditional registers; genre studies inform modern genre distinctions. Sources support the editorial method and genre-level distinctions, not statistical frequency for every added phrase.

All Stage343 additions use `curated-guidance` unless a record's prior provenance is explicitly documented. No frequency ranking is claimed without a representative, licensed corpus. Existing-song lyrics are not copied. Living artists' distinctive styles are not imitated.

## Rebuild browser runtime
```bash
python scripts/build-stage293-lexical-runtime.py .
```
The script validates all 16 source collections and regenerates `stage293-lyric-language-libraries.js`.

## Tests
```bash
node --test tests/test-stage300-unified-lexical-engine.js
```
Tests cover library integrity, genre routing, cross-genre contamination, English/hybrid cap, browser bundle compatibility and the unchanged Stage288 selector contract.

## Cultural safeguards
- Expressions are retrieval candidates, never mandatory lyric tokens.
- Meaning and natural Turkish take priority over rhyme.
- Do not force awkward grammar, inversions or unnatural slang.
- Do not inject English merely to make a lyric sound modern.
- Do not infer or fabricate regional dialect.
- Alevi-Bektashi ritual terminology is used only when that specific tradition is explicitly selected and contextually appropriate.
- Afro House vocal patterns are treated as performance devices; do not invent African-language or ritual phrases.
- Do not copy existing song lyrics or imitate a living artist's distinctive style.
- No scoring, story engine, UI, backend or Android package identity changes are part of Stage343.
