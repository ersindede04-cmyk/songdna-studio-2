# MelodiDNA — Trilingual Musical Language Library v1.0 (Research Seed)

## Scope
Initial language-specific seed libraries for Turkish (tr), English (en), and Spanish (es), covering love, separation, longing, betrayal, loneliness, and reunion.

## Files
- `turkish-emotional-language.v1.json`
- `english-emotional-language.v1.json`
- `spanish-emotional-language.v1.json`

## Data model
Each record stores an expression, meaning, thematic tags, genre profiles, register, language, region, linguistic function, provenance, and usage guidance. Library-level metadata stores research basis and usage policy.

## Copyright and source policy
The libraries do not store copyrighted lyric lines, choruses, or distinctive lyric excerpts. Song lyric sites and recordings may be investigated for linguistic patterns only where access and terms permit. Store independently written language notes, meanings, common idioms/collocations, and original usage guidance. Do not scrape or bulk-copy lyric websites. Use public-domain or explicitly licensed material when a textual corpus is needed.

## Retrieval rules
1. Select exactly one lyric language unless the user explicitly requests multilingual lyrics.
2. Filter by selected primary genre, theme, register, and region.
3. Treat every expression as optional; never force lexical insertion.
4. Prefer native collocations and coherent story language over rhyme or keyword density.
5. Do not mix regional Spanish forms casually; default to broadly understandable Spanish until a region is selected.
6. Do not imitate a living artist's distinctive style or reproduce identifiable lyric passages.

## Research notes
The seed is informed by corpus and academic work on emotion annotation in lyrics, song topic/emotion extraction, metaphor in Spanish/English commercial hits, Spanish reggaeton vocabulary and regional variation, Turkish folk-song metaphor, and corpus-based collocation/idiom guidance. See each JSON file's `researchBasis` array for references.

## Status
This is a curated research seed, not a complete dictionary and not yet wired into the production selector. Existing Turkish libraries and the current selector must be audited and integrated before enabling these files in generation.
