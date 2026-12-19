# MelodiDNA Trilingual Musical Language Library — Research Sources and Method v1

## Purpose
Build an independently curated Turkish, English, and Spanish musical-language resource. The target is 10,000 high-quality records, not 10,000 arbitrary tokens.

## Research sources identified

### Turkish
- TDV İslâm Ansiklopedisi, “Güfte”: defines the lyric text of Turkish musical forms and the poem written to be composed. https://islamansiklopedisi.org.tr/gufte
- Mehmet Sait Halim Gençoğlu (2020), “Türk Müziği’nde Söz-Müzik İlişkisinde Fonetik ve Gramatik Unsûrların Önemi”: discusses phonetic, grammatical, cultural and genre-specific factors in lyric–melody fit beyond prosody alone. https://dergipark.org.tr/tr/pub/itobiad/article/660747
- Turkish Idioms Dictionary (Hulûsi Sadullah Tirişoğlu; edited/published record by Istanbul 29 Mayıs University): 18,480 idioms and 1,886 notes, based on collected spoken language. https://yayin.okuokut.org/catalog/book/94
- LexiTR: corpus-based Turkish collocation tools; reports a 195,603,172-word corpus across four genres, with genre-based collocation evidence. https://lexitr.tscorpus.com/
- Turkish Studies, “Metaphorical Notions in Turkish Idioms” (2024): https://turkishstudies.net/languageandliterature?makale_id=77724&mod=makale_tr_ozet
- Turkish Studies, “The Metaphoric Expression Tradition in the Words of Turkish Folk Music” (2013): https://turkishstudies.net/turkishstudies?essay_lang=yap_en&makale_id=16329&mod=makale_tr_ozet
- Turkish rap lyrics and politeness strategies study: https://dergipark.org.tr/tr/pub/akaded/article/1575500
- Turkish rap discourse transformation, 1990–2025 (80-song thematic analysis): https://dergipark.org.tr/tr/pub/ejmd/article/1660396
- Turkish pop content analysis of 50 most-streamed 2022 songs: https://dergipark.org.tr/tr/pub/ijsi/article/1344585
- Turkish dialect idioms in Karabük and Niğde, based on regional informants and dictionary sources (2025): https://dergipark.org.tr/tr/pub/dilarastirmalari/article/1511610
- TRT folk-song repertoire idioms not listed in the TDK idiom dictionary (2025): https://dergipark.org.tr/tr/download/article-file/5762528
- Idiom frequency in 152 folk songs performed by Musa Eroğlu (2026): https://dergipark.org.tr/tr/pub/aeusbed/article/1924609
- Risk themes in popular Turkish rap lyrics (2025): https://dergipark.org.tr/tr/pub/josc/article/1578636

- Research batch 07 adds 20 contemporary rap/pop discourse patterns informed by Özer & Özer (2025), a thematic analysis of 80 Turkish rap songs from 1990–2025, and Girgin, Küçük & Uca (2024), a content analysis of 50 popular Turkish songs. These records are original editorial guidance, not copied lyric lines or phrase-level quotations. Rap research indicates changing emphases across decades: protest and social critique, individual struggle and self-assertion, and more recent personal, romantic, fame and social-media narratives. See https://dergipark.org.tr/tr/pub/ejmd/article/1660396 and https://dergipark.org.tr/tr/pub/ijsi/article/1344585.

Research batch 08 adds 22 independently curated everyday Turkish spoken expressions and collocation patterns, including conversational hesitation, boundaries, conflict, acceptance, trust and decision-making. The curation approach is informed by Bülent Özkan's work on a collocation dictionary for Turkey Turkish and MEB conference findings on metaphor, idioms, formulaic expressions and everyday language in song texts. These references support the method, not phrase-level attestation: none of the 22 new expressions is claimed as individually extracted or verified from those sources. See https://turkoloji.cu.edu.tr/pdf/bulent_ozkan_esdizim_sozlugu.pdf and https://ttkbyayin.meb.gov.tr/yayin/365.

### English
- Corpus of Contemporary American English (COCA): approximately one billion words, distributed across multiple genres. https://www.english-corpora.org/coca/
- British National Corpus 2014: contemporary British English corpus with written and spoken material; access and reuse conditions must be respected. https://cass.lancs.ac.uk/bnc2014/
- MAGPIE idiom corpus: more than 50,000 annotated instances of potentially idiomatic expressions. https://aclanthology.org/2020.lrec-1.35/
- Oxford Collocations Dictionary methodology: corpus-attested word combinations and contextual usage. https://www.oxfordlearnersdictionaries.com/about/collocations/introduction.html

### Spanish
- ASALE Diccionario de americanismos: 70,000 lexical items and multiword expressions, 120,000 senses, with geographic/social/cultural usage information. https://www.asale.org/obras-academicas/diccionarios/diccionario-de-americanismos
- ASALE corpus portal / CORPES XXI: https://www.asale.org/corpus
- Reggaeton vocabulary study comparing Puerto Rico, Cuba, and Colombia: https://topling.ukf.sk/index.php/topling/article/view/104
- Academia Puertorriqueña de la Lengua Española database directory, including CREA, CORDE, CORDIAM and CORPES: https://www.academiapr.org/bases-de-datos/

## Development priority and phased targets

The approved development order is sequential:
1. Turkish first: reach 1,000 validated records as the first milestone, then work toward 3,500.
2. English second: begin after the Turkish first milestone and quality process are established; target 3,500.
3. Spanish third: begin after the English phase; target 3,000, with region/dialect tagging.

Do not expand all three libraries in parallel. The total long-term target is 10,000 curated records. These are project targets, not claims about completed data. Each phase must pass editorial, duplicate, provenance, and retrieval tests before moving to the next language.

## Curation method
Each candidate record should include:
- expression (word, idiom, collocation, phrase pattern, or rhetorical device)
- meaning and emotional nuance
- language and region/dialect
- theme tags
- genre profiles
- register (spoken, literary, colloquial, street, regional, traditional, etc.)
- linguistic function
- natural-use guidance and avoid/misuse notes
- provenance/source reference and confidence
- separate evidence labels for phrase-form attestation and meaning interpretation (`source-attested` vs `editorially-curated-not-individually-attested`; meanings remain editorial glosses unless separately defined by a source)
- duplicate/near-duplicate key

## Quality rules
1. Verify that the expression is genuinely used in the target language and region.
2. Prefer attested collocations and phrase patterns over isolated keyword lists.
3. Do not translate a Turkish expression and treat the translation as native English or Spanish usage.
4. Do not mix regional Spanish forms without explicit region tags.
5. Do not force a genre's traditional vocabulary into modern genres.
6. Treat lexical entries as optional creative context for Gemini, not mandatory insertion.
7. Reject clichés, weakly supported expressions, duplicates, and unnatural combinations.
8. Measure the selector's output and lyric quality in controlled generation tests.

## Copyright and licensing
Do not bulk scrape or store copyrighted song lyrics, choruses, or distinctive lyric excerpts. Use lyric materials only where access and terms permit, and analyze broad linguistic patterns. Store independently written definitions, semantic notes, collocation guidance, and original phrase patterns. Prefer public-domain, openly licensed, or explicitly permitted corpora for textual examples. Record source and licence/provenance for every imported dataset.

## Current progress (2026-12-19)
- Turkish library has 1000 records across forty research batches; 170 phrase forms are marked source-attested (145 folk-repertoire forms plus 25 regional-dialect forms) and 205 records are marked as editorially curated without individual phrase-level attestation. All 350 editorially curated meaning notes are explicitly marked as editorial glosses. The first 1,000-record milestone is not yet reached.
- The Turkish additions include source-attested folk expressions where a source table was available, plus independently authored modern usage guidance. These provenance classes must not be conflated.
- Research batch 06 added 30 exact phrase forms selected from Bülent Aras (2025), Table 1, which identifies 368 idioms found in the TRT folk-song anthology but absent from the TDK online idiom dictionary. The article's source universe comprises 5,298 folk songs; the phrase forms are source-attested, while our meanings, genre mappings, register labels and usage notes are editorial interpretations because the article does not define each listed idiom. No song lyric lines are stored.
- Research batch 08 added 22 everyday spoken-language expressions and collocation patterns as original editorial guidance. The collocation dictionary study and MEB conference findings support the method (natural word combinations; idioms, formulaic expressions and daily language in song texts) but do not attest these exact 22 records. They carry `editorially-curated-not-individually-attested` phrase evidence and `editorial-gloss` meaning evidence.
- Research batch 09 added 25 contemporary spoken-language, pop and rap expression patterns. Research batch 10 added 20 independently curated conversational expressions and collocations focused on interpersonal misunderstanding, self-respect, empathy, resilience, decision-making and everyday conflict. The TDK idiom resource, Turkish collocation-dictionary work, MEB song-language findings and Turkish rap pragmatics study informed the curation approach and register notes; they do not individually attest these exact phrase forms. No copyrighted lyric lines are stored. The 2025 rap discourse and pragmatics studies, MEB conference findings and Turkish collocation dictionary work informed the selection of thematic areas and usage guidance. They do not individually attest these exact 25 phrases. No copyrighted lyrics or profanity-based examples were stored.
- The 2025 dialect study supports region-aware curation for Karabük and Niğde, but no region-specific phrase should be added from an abstract alone; individual forms must be checked in the full article or source dictionary.
- The 2026 Musa Eroğlu study reports 340 idioms across 152 songs, but this project does not copy song lines or claim to have ingested its full table.

- Batch 08 validation: 200 unique Turkish record IDs and expressions; 70 source-attested phrase forms and 130 editorially curated records; all 200 meanings marked as editorial glosses. All record-level source references resolve to an existing research-basis entry. A theme-tag normalization pass removed the duplicate spelling variant `yakınlık`/`yakinlik`. Ten direct runtime checks passed after batch 09. The checks include retrieval of the new everyday spoken-language collocations under Turkish Pop and new rap/pop expression patterns under Boom Bap, as well as library counts, evidence labels, source references and theme-tag format. This is not a full `node --test` execution.
- The isolated selector was expanded for theme coverage, specific/hybrid genre matching, and explicit primary-genre precedence. Twelve direct runtime checks passed in the latest regression run; the committed Node test file is available for repository-side execution. Production call-site integration is still pending.

## Status
This document records an evolving source survey and curation protocol. It does not mean that any external corpus has been downloaded, licensed, ingested, or exhaustively analyzed. The libraries remain research prototypes and are not yet connected to production generation.

## Production integration audit (2026-12-19)
- The Stage253 parallel backend route accepts a prebuilt `input.prompt` and forwards it to Gemini with task-level system instructions; the backend does not construct the lyric prompt or call a lexical-library selector. Therefore the multilingual lexical packet must be integrated at the client/app prompt-construction call site, not injected blindly into the backend's generic system instruction.
- The legacy `tools/lyric-language-libraries/selector.js` remains Turkish-centric and includes a limited mixed-language selection policy. It is not a safe substitute for the new trilingual selector because it can include a non-Turkish hint and does not enforce the new one-language-per-request contract.
- The app's actual prompt-construction source is not present as editable source files in the inspected repository tree; the repository currently contains source archives rather than the full Android/client source tree. No production call site was modified, and no integration or APK build is claimed. Next integration step requires inspecting the exact source archive/client prompt builder and threading the selected language, explicit primary Music DNA, theme and region into `retrieveMultilingualLexicalPacket` before the Gemini prompt is sent.


## Latest selector audit (2026-12-19)
- Fixed a genre-detection gap: `Modern Trap` now resolves to its own primary-genre key and retrieves compatible rap/trap language hints without allowing a secondary layer to replace the selected primary genre.
- Corrected the grief theme alias from the malformed `ac i` token to the normalized Turkish tag `aci`.
- Re-ran all 10 committed selector test cases through a direct runtime harness: 10/10 passed. The test source was executed with mocked Node test/assert modules; this is not a native `node --test` run.
- Genre coverage audit found no dedicated Turkish lexical records yet for Afro House or Turkish Art Music (0 results for each). This is a documented content gap, not a reason to relabel unrelated records. Modern Trap now returns 8 compatible hints in the smoke test.


## Research batch 10 validation (2026-12-19)
- Added 20 independently curated contemporary Turkish expressions and collocations. All 20 carry `editorially-curated-not-individually-attested` phrase evidence and `editorial-gloss` meaning evidence; the cited research supports the selection method and register framing, not individual phrase attestation.
- Turkish total: 275 records; 70 source-attested phrase forms and 205 editorially curated records. All meanings remain editorial glosses.
- Structural audit: 275 unique IDs, 275 unique normalized expressions, no undeclared theme tags, no broken source references and no missing required fields.
- Selector regression harness: 12/12 committed tests passed, including batch 10 Turkish Pop retrieval and evidence-tag integrity. Tests were executed with mocked Node test/assert modules; this is not a native `node --test` run.

- The two sources above were added to the Turkish research basis to guide a future, distinct Turkish Art Music/güfte subcollection. They do not attest any of the current batch 10 conversational expressions.


## Research batch 11 (2026-12-19)
- Added 30 independently curated Turkish records: 10 Afro House vocal-language patterns, 10 contemporary Turkish Pop expressions, and 10 Turkish Art Music/classical-poetic expressions.
- The Afro House set focuses on short, natural Turkish phrasing, movement, shared vocal response and rhythmic clarity; it avoids non-semantic filler. These are editorial vocal-language patterns, not claims that the expressions are established Afro House genre idioms.
- The Turkish Art Music set uses a clearly separated classical-poetic register. Words such as hicran, vuslat, yâd, nâz, sitem, felek and mahzun are not to leak into contemporary genres unless deliberately selected by the user.
- The Turkish Pop set adds contemporary interpersonal, emotional and decision-making patterns. No copyrighted lyrics are stored.
- Phrase evidence for all 30 new records is editorially-curated-not-individually-attested; meanings are editorial glosses. Sources support register and lyric–melody methodology, not individual phrase attestation.
- Turkish total: 325 records; 120 source-attested folk phrase forms and 205 independently curated records. All 350 meanings remain editorial glosses.
- Added references: Alkaç (2019) on poem/meaning in Turkish makam music, a Cambridge chapter on Turkish makam music, and a study distinguishing ayak/makam/scale terminology in Turkish folk music.


## Research batch 12 (2026-12-19)
- Added 25 phrase forms listed in Table 1 of Bülent Aras (2025), an academic study of idioms found in TRT folk-song repertoire but not listed in the TDK online idiom dictionary. The paper's corpus universe comprises 5,298 TRT anthology folk songs; its table lists the phrase forms and repertoire numbers. See the article's abstract/method and Table 1.
- New phrase forms include ağzına bakmak, başı dumanlı, can pazarı, candan sevmek, ciğer deşmek, demir yürekli, derde derman olmak and gönül yıkmak, among others.
- Phrase evidence is source-attested for the listed forms. Meanings, theme tags, register and usage guidance are editorial interpretations because the article does not define the listed idioms. No lyric lines are copied or stored.
- Turkish total: 300 records; 95 source-attested phrase forms and 205 independently curated records. All 300 meanings remain editorial glosses.


## Current validation after batch 12 (2026-12-19)
- Turkish library: 300 records; 300 unique IDs and 300 unique normalized expressions.
- Evidence split: 95 source-attested phrase forms and 205 independently curated records; all 300 meanings are editorial glosses.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 16/16 committed test cases passed in a direct runtime harness that executed the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.
- Genre coverage counts: Folk 149, Afro House 11, Turkish Pop 10, Turkish Art Music 10. Counts are overlapping genre tags, not disjoint partitions.


## Research batch 13 (2026-12-19)
- Added 25 additional phrase forms listed in Table 1 of Bülent Aras (2025), from the study of idioms in TRT folk-song repertoire. The table reports 368 idioms in total and includes repertory numbers; phrase forms in this batch are source-attested in the table.
- The batch broadens themes beyond romantic longing: gurbet, memory, hardship, social connection, mourning, contentment, and emotional withdrawal.
- Meanings, theme tags, register and usage guidance are editorial interpretations, not definitions supplied by the source. Highly figurative/archaic entries are tagged traditional-poetic and must not leak into modern genres by default. No song lyric lines are stored.
- Turkish total: 350 records; 145 source-attested phrase forms and 205 independently curated records. All 350 meanings remain editorial glosses.


## Current validation after batch 13 (2026-12-19)
- Turkish library: 325 records; 325 unique IDs and 325 unique normalized expressions.
- Evidence split: 120 source-attested phrase forms and 205 independently curated records; all 325 meanings are editorial glosses.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 17/17 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 14 (2026-12-19)
- Added 25 additional phrase forms listed in Table 1 of Bülent Aras (2025). The table identifies idiom forms found in the TRT folk-song repertoire and includes repertory numbers.
- The batch broadens coverage into responsibility, day-to-day resilience, mourning, social bonds, waiting, loyalty and resolve; it avoids adding near-duplicate heart/eye metaphors as a substitute for thematic breadth.
- Phrase forms are source-attested in the table; meanings, themes, register and usage guidance remain editorial interpretations. No lyric lines are copied or stored.
- Turkish total: 350 records; 145 source-attested phrase forms and 205 independently curated records. All 350 meanings remain editorial glosses.


## Current validation after batch 14 (2026-12-19)
- Turkish library: 350 records; 350 unique IDs and 350 unique normalized expressions.
- Evidence split: 145 source-attested phrase forms and 205 independently curated records; all 350 meanings are editorial glosses.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 18/18 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.
- Selector improvement: retrieval now reserves a result for each requested theme, preferring an exact theme tag before broader related aliases. This prevents broad related tags (such as “vefa”) from crowding out a direct “dostluk” match.


## Research batch 15 (2026-12-19)
- Added 25 source-attested dialect expressions from Seyfettin Özdemirel (2025), collected from local informants in Karabük/Merkez and Niğde/Dündarlı during 2020–2023. The paper provides the regional provenance and explicit definitions.
- Each record is tagged with its region; meanings are paraphrased from the article and marked source-defined-paraphrased. These forms are not standard Turkish and must not be mixed into default lyrics.
- Selector policy updated: region-specific entries are excluded when no region is selected; a matching region must be explicitly selected to retrieve them.
- Turkish total: 375 records; 170 source-attested phrase forms (145 folk-repertoire + 25 regional dialect) and 205 independently curated records. The 350 earlier records retain editorial-gloss meanings; 25 dialect meanings are source-defined paraphrases.


## Current validation after batch 15 (2026-12-19)
- Turkish library: 375 records; 375 unique IDs and 375 unique normalized expressions.
- Phrase evidence: 170 source-attested forms (145 from TRT folk-repertoire research and 25 from Karabük/Niğde dialect research) plus 205 independently curated records.
- Meaning evidence: 350 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Regional audit: 18 Niğde records and 7 Karabük records; both regions are excluded from default retrieval and require an explicit matching region selection.
- Selector regression: 19/19 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.
- Selector now preserves requested theme coverage, prioritizing exact theme tags over broader related tags.


## Research batch 16 (2026-12-19)
- Added 25 original contemporary Turkish phrase patterns: 10 tagged Modern Trap, 10 Boom Bap and 5 Turkish Pop.
- The batch targets direct speech, accountability, boundaries, social criticism, perspective-taking, communication gaps and emotionally mature relationships. The cited rap/pop studies and collocation work inform the themes and register design; they do not individually attest these exact phrases.
- All 25 records are editorially curated and have editorial meaning glosses. They are optional hints, not mandatory insertion tokens. No copyrighted lyric lines are stored.
- Turkish total: 400 records; 170 source-attested phrase forms and 230 independently curated records. Meaning evidence: 375 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 16 (2026-12-19)
- Turkish library: 400 records; 400 unique IDs and 400 unique normalized expressions.
- Phrase evidence: 170 source-attested forms and 230 independently curated records.
- Meaning evidence: 375 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Regional audit: 18 Niğde and 7 Karabük records; both regions remain excluded from default retrieval and require explicit region selection.
- Selector regression: 20/20 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.
- Genre retrieval smoke tests cover Afro House, Turkish Pop, Turkish Art Music, Modern Trap, Boom Bap, and Turkish Folk. The selector preserves the chosen primary genre and now protects both requested-theme coverage and region boundaries.


## Research batch 17 (2026-12-19)
- Added 25 further phrase forms listed in Table 1 of Bülent Aras (2025), from the TRT folk-song repertoire. These forms are source-attested in the table; all meanings, themes, register labels and usage notes are editorial interpretations.
- This batch broadens the folk vocabulary into responsibility, family disruption, social judgment, grief, exile, devotion and endurance while avoiding indiscriminate repetition of the same heart/tear imagery.
- Turkish total: 425 records; 195 source-attested phrase forms (170 TRT folk-repertoire forms plus 25 Karabük/Niğde dialect forms) and 230 independently curated records. Meaning evidence: 400 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 17 (2026-12-19)
- Turkish library: 425 records; 425 unique IDs and 425 unique normalized expressions.
- Phrase evidence: 195 source-attested forms (170 from TRT folk-repertoire research and 25 from Karabük/Niğde dialect research) plus 230 independently curated records.
- Meaning evidence: 400 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 21/21 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 18 (2026-12-19)
- Added 10 original Turkish Afro House vocal-phrase patterns focused on rhythmic movement, collective timing, call-and-response and natural short phrasing without meaningless filler.
- Added 15 classical-poetic lexemes for Turkish Art Music, including nigâh, canân, dilber, nâle, figan, seher, şeb, pervane, bülbül, gülzâr, mest, gamze, zülf, sühan and hicab.
- These are editorially curated language hints, not source-attested genre idioms. Art Music entries are explicitly tagged classical-poetic; Afro House entries are vocal-phrase patterns, not claims of a fixed Afro House dialect. No copyrighted lyrics are stored.
- Turkish total: 450 records; 195 source-attested phrase forms and 255 independently curated records. Meaning evidence: 425 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 18 (2026-12-19)
- Turkish library: 450 records; 450 unique IDs and 450 unique normalized expressions.
- Phrase evidence: 195 source-attested forms and 255 independently curated records.
- Meaning evidence: 425 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Regional audit: 18 Niğde and 7 Karabük records; both remain excluded from default retrieval unless the user selects a matching region.
- Genre coverage: Afro House 21, Turkish Art Music 25, Turkish Pop 15, Modern Trap 11 and Boom Bap 34 overlapping genre-profile counts.
- Selector regression: 22/22 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 19 (2026-12-19)
- Added 25 independently curated contemporary Turkish collocations and phrase patterns for communication, self-respect, accountability, mutual support, relationship distance and decision-making.
- The cited Turkish collocation, rap, pop and song-language research informs thematic/register coverage, not individual phrase attestation. These entries remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 475 records; 195 source-attested phrase forms and 280 independently curated records. Meaning evidence: 450 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 19 (2026-12-19)
- Turkish library: 475 records; 475 unique IDs and 475 unique normalized expressions.
- Phrase evidence: 195 source-attested forms and 280 independently curated records.
- Meaning evidence: 450 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 23/23 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 20 (2026-12-19)
- Added 25 independently curated contemporary Turkish collocations and phrase patterns for personal boundaries, responsibility, belonging, emotional openness, mutual support and resilience.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not individual phrase attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 500 records; 195 source-attested phrase forms and 305 independently curated records. Meaning evidence: 475 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 20 (2026-12-19)
- Turkish library: 500 records; 500 unique IDs and 500 unique normalized expressions.
- Phrase evidence: 195 source-attested forms and 305 independently curated records.
- Meaning evidence: 475 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Regional audit: 18 Niğde and 7 Karabük records; regional forms remain excluded from default retrieval without explicit matching region selection.
- Selector regression: 24/24 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 21 (2026-12-19)
- Added 25 independently curated Turkish collocations and phrase patterns for communication, shared responsibility, social justice, mutual trust, memory and support.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register selection, not individual phrase attestation. These entries remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 525 records; 195 source-attested phrase forms and 330 independently curated records. Meaning evidence: 500 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 21 (2026-12-19)
- Turkish library: 525 records; 525 unique IDs and 525 unique normalized expressions.
- Phrase evidence: 195 source-attested forms and 330 independently curated records.
- Meaning evidence: 500 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 25/25 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 22 (2026-12-19)
- Added 25 further phrase forms listed in Table 1 of Bülent Aras (2025), from the TRT folk-song repertoire. These forms are source-attested in the table; all meanings, themes, register labels and usage notes are editorial interpretations.
- The batch broadens idiom coverage into separation, shame, speech, social reputation, consequence, family disruption, and hardship.
- Turkish total: 550 records; 220 source-attested phrase forms (195 TRT folk-repertoire forms plus 25 Karabük/Niğde dialect forms) and 330 independently curated records. Meaning evidence: 525 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 22 (2026-12-19)
- Turkish library: 550 records; 550 unique IDs and 550 unique normalized expressions.
- Phrase evidence: 220 source-attested forms and 330 independently curated records.
- Meaning evidence: 525 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 26/26 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 23 (2026-12-19)
- Added 25 further phrase forms listed in Table 1 of Bülent Aras (2025), from the TRT folk-song repertoire. Phrase forms are source-attested in the table; meanings, themes, register labels and usage notes are editorial interpretations.
- The batch adds rural life, family, social responsibility, justice, memory, separation and hardship vocabulary.
- Turkish total: 575 records; 245 source-attested phrase forms (220 TRT folk-repertoire forms plus 25 Karabük/Niğde dialect forms) and 330 independently curated records. Meaning evidence: 550 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 23 (2026-12-19)
- Turkish library: 575 records; 575 unique IDs and 575 unique normalized expressions.
- Phrase evidence: 245 source-attested forms and 330 independently curated records.
- Meaning evidence: 550 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 27/27 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 24 (2026-12-19)
- Added 25 independently curated contemporary Turkish phrase patterns for self-questioning, perspective-taking, forgiveness, emotional distance, rebuilding and identity.
- The cited collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 600 records; 245 source-attested phrase forms and 355 independently curated records. Meaning evidence: 575 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 24 (2026-12-19)
- Turkish library: 600 records; 600 unique IDs and 600 unique normalized expressions.
- Phrase evidence: 245 source-attested forms and 355 independently curated records.
- Meaning evidence: 575 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 28/28 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 25 (2026-12-19)
- Added 10 original Afro House vocal-phrase patterns and 15 classical-poetic lexemes for Turkish Art Music, including yâr, mahbub, dilruba, firak, visal, hüsran, şevk, cemal, çeşm, leb, zâr, sükûn, nihan, cefa and vefa.
- These entries are editorially curated language hints, not source-attested genre idioms. Art Music lexemes remain tagged classical-poetic; Afro House entries are vocal phrasing patterns, not claims of a fixed genre dialect.
- Turkish total: 625 records; 245 source-attested phrase forms and 380 independently curated records. Meaning evidence: 600 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 25 (2026-12-19)
- Turkish library: 625 records; 625 unique IDs and 625 unique normalized expressions.
- Phrase evidence: 245 source-attested forms and 380 independently curated records.
- Meaning evidence: 600 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Genre coverage counts (overlapping): Afro House 31, Turkish Art Music 40, Turkish Pop 56, Modern Trap 24 and Boom Bap 72.
- Selector regression: 29/29 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 26 (2026-12-19)
- Added 25 further phrase forms listed in Table 1 of Bülent Aras (2025), from the TRT folk-song repertoire. Phrase forms are source-attested in the table; meanings, themes, register labels and usage notes are editorial interpretations.
- The batch adds family, social support, conflict, nature, separation and folk love-language expressions.
- Turkish total: 650 records; 270 source-attested phrase forms (245 TRT folk-repertoire forms plus 25 Karabük/Niğde dialect forms) and 380 independently curated records. Meaning evidence: 625 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 26 (2026-12-19)
- Turkish library: 650 records; 650 unique IDs and 650 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 380 independently curated records.
- Meaning evidence: 625 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Regional audit: 18 Niğde and 7 Karabük records; excluded from default retrieval unless a matching region is explicitly selected.
- Selector regression: 30/30 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 27 (2026-12-19)
- Added 25 independently curated contemporary Turkish expressions for self-worth, fairness, trust, mutual support, boundaries and agency.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 675 records; 270 source-attested phrase forms and 405 independently curated records. Meaning evidence: 650 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 27 (2026-12-19)
- Turkish library: 675 records; 675 unique IDs and 675 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 405 independently curated records.
- Meaning evidence: 650 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 31/31 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 28 (2026-12-19)
- Added 25 independently curated contemporary Turkish expressions for personal boundaries, hidden truths, self-disclosure, role changes, self-trust and agency.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 700 records; 270 source-attested phrase forms and 430 independently curated records. Meaning evidence: 675 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 28 (2026-12-19)
- Turkish library: 700 records; 700 unique IDs and 700 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 430 independently curated records.
- Meaning evidence: 675 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 32/32 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.
- One existing Turkish Pop retrieval test was corrected to use the exact stored phrase form, avoiding a misleading near-match query.


## Research batch 29 (2026-12-19)
- Added 15 classical-poetic lexemes for Turkish Art Music and 10 folk/family collocations.
- These are editorially curated language hints, not individually source-attested forms. Classical lexemes remain register-gated; household/family phrases are retrieved only when the selected theme and genre make them relevant. No copyrighted lyrics are stored.
- Turkish total: 725 records; 270 source-attested phrase forms and 455 independently curated records. Meaning evidence: 700 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 29 (2026-12-19)
- Turkish library: 725 records; 725 unique IDs and 725 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 455 independently curated records.
- Meaning evidence: 700 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Genre coverage (overlapping): Turkish Art Music 55 records; folk 382 records.
- Selector regression: 33/33 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 30 (2026-12-19)
- Added 25 independently curated Turkish expressions for resistance, accountability, exclusion, self-reliance, conflict and speaking up.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 750 records; 270 source-attested phrase forms and 480 independently curated records. Meaning evidence: 725 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 30 (2026-12-19)
- Turkish library: 750 records; 750 unique IDs and 750 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 480 independently curated records.
- Meaning evidence: 725 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 34/34 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 31 (2026-12-19)
- Added 25 independently curated Turkish expressions for rights, voice, accountability, empathy, inner conflict and communication.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 775 records; 270 source-attested phrase forms and 505 independently curated records. Meaning evidence: 750 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 31 (2026-12-19)
- Turkish library: 775 records; 775 unique IDs and 775 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 505 independently curated records.
- Meaning evidence: 750 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 35/35 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 32 (2026-12-19)
- Added 25 independently curated Turkish phrase patterns for absence, waiting, separation, self-reflection, emotional uncertainty, mutual support and reconciliation.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 800 records; 270 source-attested phrase forms and 530 independently curated records. Meaning evidence: 775 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 32 (2026-12-19)
- Turkish library: 800 records; 800 unique IDs and 800 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 530 independently curated records.
- Meaning evidence: 775 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 36/36 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 33 (2026-12-19)
- Added 25 independently curated Turkish expressions for trust, justice, mutual support, conflict, careful speech and social bonds.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 825 records; 270 source-attested phrase forms and 555 independently curated records. Meaning evidence: 800 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 33 (2026-12-19)
- Turkish library: 825 records; 825 unique IDs and 825 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 555 independently curated records.
- Meaning evidence: 800 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 37/37 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 34 (2026-12-19)
- Added 25 independently curated Turkish expressions for trust, dignity, uncertainty, self-restraint, support and letting go.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 850 records; 270 source-attested phrase forms and 580 independently curated records. Meaning evidence: 825 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 34 (2026-12-19)
- Turkish library: 850 records; 850 unique IDs and 850 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 580 independently curated records.
- Meaning evidence: 825 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 38/38 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 35 (2026-12-19)
- Added 25 independently curated Turkish expressions for concern, waiting, belonging, encouragement, emotional recovery and mutual support.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 875 records; 270 source-attested phrase forms and 605 independently curated records. Meaning evidence: 850 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 35 (2026-12-19)
- Turkish library: 875 records; 875 unique IDs and 875 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 605 independently curated records.
- Meaning evidence: 850 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 39/39 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 36 (2026-12-19)
- Added 25 independently curated Turkish expressions for trust, attraction, memory, emotional distance, reconciliation and support.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 900 records; 270 source-attested phrase forms and 630 independently curated records. Meaning evidence: 875 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 36 (2026-12-19)
- Turkish library: 900 records; 900 unique IDs and 900 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 630 independently curated records.
- Meaning evidence: 875 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 40/40 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 37 (2026-12-19)
- Added 25 independently curated Turkish expressions for guidance, care, trust, respect, resistance and relationship change.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 925 records; 270 source-attested phrase forms and 655 independently curated records. Meaning evidence: 900 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 37 (2026-12-19)
- Turkish library: 925 records; 925 unique IDs and 925 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 655 independently curated records.
- Meaning evidence: 900 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 41/41 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 38 (2026-12-19)
- Added 25 independently curated Turkish expressions for emotional adjustment, separation, second chances, self-change and consequences.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 950 records; 270 source-attested phrase forms and 680 independently curated records. Meaning evidence: 925 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 38 (2026-12-19)
- Turkish library: 950 records; 950 unique IDs and 950 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 680 independently curated records.
- Meaning evidence: 925 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 42/42 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 39 (2026-12-19)
- Added 25 independently curated Turkish expressions for trust, emotional boundaries, dreams, support and personal decisions.
- The cited Turkish collocation, rap, pop and song-language studies inform thematic/register coverage, not phrase-level attestation. These remain optional editorial hints; no copyrighted lyrics are stored.
- Turkish total: 975 records; 270 source-attested phrase forms and 705 independently curated records. Meaning evidence: 950 editorial glosses and 25 source-defined paraphrases.


## Current validation after batch 39 (2026-12-19)
- Turkish library: 975 records; 975 unique IDs and 975 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 705 independently curated records.
- Meaning evidence: 950 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Selector regression: 43/43 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.


## Research batch 40 — 1,000-record milestone (2026-12-19)
- Added 15 contemporary Turkish expressions for acceptance, boundaries and identity; 5 Afro House vocal-rhythm/call-response patterns; and 5 classical-poetic lexemes for Turkish Art Music.
- All 25 entries are editorially curated, not phrase-level source-attested. Genre/register gating remains essential; no copyrighted lyrics are stored.
- Turkish total: 1,000 records across 40 batches; 270 source-attested phrase forms and 730 independently curated records. Meaning evidence: 975 editorial glosses and 25 source-defined paraphrases.


## Final validation — 1,000-record Turkish milestone (2026-12-19)
- Turkish library: 1,000 records; 1,000 unique IDs and 1,000 unique normalized expressions.
- Phrase evidence: 270 source-attested forms and 730 independently curated records.
- Meaning evidence: 975 editorial glosses and 25 paraphrases of explicit source definitions.
- Structural audit: zero undeclared theme tags, zero broken source references and zero missing evidence labels.
- Genre coverage (overlapping): Afro House 36; Turkish Art Music 60; Turkish Pop 173; Modern Trap 64; Boom Bap 187; folk 494.
- Selector regression: 44/44 committed test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.
- English and Spanish remain at 19 seed records each; the agreed next phase begins English only after Turkish validation and integration planning.


## Additional research references added after the 1,000-record milestone
- **Musa Eroğlu folk-song idiom study (2026):** reports 340 idioms across 152 folk songs in 12 albums and preserves dialectal forms. Useful for future folk-language register audits; it does not attest the curated entries in this library. https://dergipark.org.tr/tr/pub/aeusbed/article/1924609
- **Barış Manço formulaic-language study (2025):** examines 88 songs and reports idioms, reduplications and proverbs as recurring formulaic units. Useful for popular-song language variety; not phrase-level attestation for our curated entries. https://turkishstudies.net/language?makale_id=88829&mod=makale_tr_ozet
- **An Idiom Benchmark for Turkish (2026):** introduces a Turkish idiom recognition/understanding benchmark with idiomatic, literal and contrastive examples. Useful for future contextual meaning and literal-vs-idiomatic validation. https://aclanthology.org/2026.mwe-1.12.pdf
- **Mental verbs in Gaziantep folk songs (2026):** examines mental verbs in regional folk-song language. Useful for future character voice and cognition/emotion verb coverage. https://dergipark.org.tr/en/pub/dtcfdergisi/article/1731185
- These references inform future research and evaluation. They do not change the 1,000-record total or upgrade editorially curated entries to phrase-level source-attested status.


## English library — research batch 01 (2026-12-19)
- Expanded English from 19 to 49 records with 30 independently curated native-English expressions and phrase patterns.
- Coverage includes emotional safety, relationship distance, betrayal, loneliness, reconciliation, family responsibility, friendship, resilience, justice, identity and forgiveness.
- Added corpus/register/narrative research references: 770-song English pop corpus, pop-lyrics register study, mental-verb corpus study, narrative-arc study of 12,280 lyrics and figurative-language analysis of English hits.
- The sources inform register and thematic coverage; the 30 new expressions are editorially curated, not individually source-attested. No copyrighted lyric lines are stored.


## English batch 01 validation and Spanish seed normalization (2026-12-19)
- English: 49 records, 49 unique IDs and expressions; all theme tags declared; all source references valid; all records have phrase/meaning evidence labels.
- Spanish seed: 19 records retained; theme inventory expanded to include all record-level tags and all records now carry explicit editorial phrase/meaning evidence labels. Spanish phrase entries remain editorial seed content, not individually source-attested.
- Combined selector suite: 46/46 test cases passed in the direct runtime harness; this is not a native `node --test` run.


## English research batch 02 (2026-12-19)
- Added 30 independently curated expressions, bringing English to 79 records across two batches.
- New coverage: emotional restraint, misunderstanding, grief and acceptance, accountability, trust, self-respect, ambition, financial pressure, family conflict and recovery.
- Phrase-level evidence remains editorially curated; sources inform register, collocation and narrative design, not individual phrase attestation. No copyrighted lyrics are stored.


## Current trilingual validation after English batch 02 (2026-12-19)
- Turkish: 1,000 records; 1,000 unique IDs/expressions; zero undeclared theme tags, broken source references or missing evidence labels.
- English: 79 records; 79 unique IDs/expressions; zero undeclared theme tags, broken source references or missing evidence labels.
- Spanish: 19 seed records; all IDs/expressions unique; zero undeclared theme tags, broken source references or missing evidence labels after taxonomy normalization.
- Selector regression: 47/47 test cases passed in a direct runtime harness executing the committed test source with mocked Node test/assert modules. This is not a native `node --test` run.
- Combined library total: 1,098 records. English expansion continues as the second language phase; Spanish remains at seed stage.
