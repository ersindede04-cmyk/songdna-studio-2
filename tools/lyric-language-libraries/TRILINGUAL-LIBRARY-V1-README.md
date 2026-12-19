# MelodiDNA — Trilingual Musical Language Library v1.0 (Research Seed)

## Scope
Language-specific research libraries for Turkish (tr), English (en), and Spanish (es). Turkish is being expanded first; its current file contains 1000 records spanning love, separation, longing, betrayal, loneliness, reunion, family, friendship, hope, justice, identity, spirituality, life struggle, contemporary spoken language, and pop/rap discourse. English and Spanish remain initial seed libraries.

## Files
- `turkish-emotional-language.v1.json`
- `english-emotional-language.v1.json`
- `spanish-emotional-language.v1.json`
- `multilingual-selector.v1.js` (isolated retrieval adapter; not production-wired)
- `RESEARCH-SOURCES-AND-METHOD-V1.md`

## Data model
Each record stores an expression, meaning, thematic tags, genre profiles, register, language, region, linguistic function, provenance, and usage guidance. Library-level metadata stores research basis and usage policy.

## Copyright and source policy
The libraries do not store copyrighted lyric lines, choruses, or distinctive lyric excerpts. Song lyric sites and recordings may be investigated for linguistic patterns only where access and terms permit. Store independently written language notes, meanings, common idioms/collocations, and original usage guidance. Do not scrape or bulk-copy lyric websites. Use public-domain or explicitly licensed material when a textual corpus is needed.

## Retrieval rules
1. Select exactly one lyric language unless the user explicitly requests multilingual lyrics.
2. Filter by selected primary genre, theme, register, and region. Region-specific dialect records are excluded unless the user explicitly selects a matching region. The isolated selector recognizes common hybrid labels such as Melodic Trap, Modern Trap, Afro House, Drill, Boom Bap, Arabesk Rap, Turkish Pop, and Turkish Art Music. Genre recognition does not imply that every genre already has a dedicated lexical collection.
3. Treat every expression as optional; never force lexical insertion.
4. Prefer native collocations and coherent story language over rhyme or keyword density.
5. Do not mix regional Spanish forms casually; default to broadly understandable Spanish until a region is selected.
6. Do not imitate a living artist's distinctive style or reproduce identifiable lyric passages.

## Research notes
The seed is informed by corpus and academic work on emotion annotation in lyrics, song topic/emotion extraction, metaphor in Spanish/English commercial hits, Spanish reggaeton vocabulary and regional variation, Turkish folk-song metaphor, and corpus-based collocation/idiom guidance. See each JSON file's `researchBasis` array for references.

## Status
- Turkish research library: 1000 records (research batches 01–40); first milestone: 1,000 validated records.
- Research batch 07 adds 20 contemporary rap/pop discourse patterns based on thematic/content-analysis studies. Research batch 08 adds 22 everyday spoken-language expressions and collocation patterns. Research batch 09 adds 25 contemporary spoken-language, pop and rap expression patterns. Research batch 10 adds 20 contemporary conversational expressions and collocations around misunderstanding, self-respect, empathy, resilience and everyday conflict. These additions are editorially curated, not individually attested lyric phrases.
- English and Spanish: initial seed only; expansion is intentionally deferred until the Turkish phase is mature.
- Selector adapter: expanded theme and genre matching, explicit primary-genre precedence, and compatibility handling for selected hybrid genres. Forty-three direct runtime checks have passed; the committed Node test file is available for repository-side execution. Still isolated and not production-wired.
- Data quality: 270 phrase forms are marked source-attested in folk-repertoire and regional-dialect research; 730 are independently curated. Of the meanings, 350 are editorial glosses and 25 are paraphrased from explicit source definitions. Records include both source-attested phrase entries and independently curated usage guidance. A source cited for general linguistic research does not automatically attest every phrase. Editorial review, per-entry evidence, and automated retrieval tests remain required.
- Production: no production generation call site has been changed. Existing Turkish libraries and the current selector must be audited and integration tested before enabling these files in generation.
