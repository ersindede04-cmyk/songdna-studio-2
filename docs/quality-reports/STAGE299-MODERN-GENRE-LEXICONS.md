# Stage299 — Modern Music Genre Lexicons

## Scope
Created nine separate starter lexicons: Turkish Pop, Hip-hop/Rap, Modern Trap, Emotional Trap/Melodic Rap, Modern Rock, Dance Pop, House/Deep House, Afro House, and Modern Electronic Music.

Each record includes an expression, meaning, emotion tags, register, language, musical/communicative function, provenance, confidence, and usage guidance. English/code-switch items are explicitly tagged and are not mandatory.

## Research basis
- Turkish pop song corpus and lexical categories (1994–2020): https://smartofjournal.com/index.jsp?makale_id=66706&mod=makale_tr_ozet
- Content analysis of 50 popular Turkish songs on Spotify (2022), published 2024: https://dergipark.org.tr/tr/pub/ijsi/article/1344585
- Turkish rap discourse change 1990–2025, 80-song thematic analysis: https://dergipark.org.tr/tr/pub/ejmd/article/1660396
- Turkish rap idiom use and intertextuality: https://dergipark.org.tr/en/pub/mahder/article/562657
- Turkish rap linguistic analysis, 2024 thesis: https://gcris.pau.edu.tr/server/api/core/bitstreams/5ef04f8a-16ae-4f2e-8d41-af84e15e07bb/content
- Turkish rock socio-political lyric analysis: 67 acts, 426 releases, 3,452 songs (1963–2019): https://www.tandfonline.com/doi/full/10.1080/01436597.2021.1994385
- Turkish lyric mood detection using word vectors and a large Turkish text corpus: https://dergipark.org.tr/en/pub/konjes/article/788046
- Code-switching in hip-hop corpus research: https://www.kci.go.kr/kciportal/landing/article.kci?arti_id=ART003182583
- Afro House genre features and vocal approaches (genre overview): https://www.zipdj.com/blog/afro-house

## Method and limits
These are curated editorial starter lexicons, not a statistically ranked frequency dictionary. Research studies support genre-level distinctions, themes, lexical categories, idioms, discourse shifts, and code-switching; they do not establish that every individual entry is frequent in every subgenre. Entries are therefore tagged as contextual candidates. A frequency-ranked production dictionary would require a legally usable, representative lyric corpus, token normalization, slang/variant handling, temporal segmentation, and human review.

Afro House entries avoid invented African-language phrases or generic imitation of cultural/ritual vocabularies. Non-lexical vocal syllables and call-and-response are categorized as performance devices, not dictionary words.

## Runtime status
Files are data-only. No generation loader, Gemini prompt, scoring system, Render service, Android package identity, or production route was modified. Runtime integration must be a separate tested stage. Render Stage252 remains the sole approved backend reference.

## Next step
Build a retrieval adapter that selects a small set of entries by primary Music DNA, theme, emotion, narrator, language, and vocal phrasing; test against genre contamination, forced English, repetitive hooks, unnatural Turkish, and regressions in the existing generation flow.
