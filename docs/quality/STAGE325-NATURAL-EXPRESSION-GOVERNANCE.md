# Stage325 — Strict Natural Expression Governance

## Objective
Strengthen natural-language quality after recent lyric tests showed that story variety improved, while artificial collocations, strained metaphors and rhyme-led sentences continued to lower naturalness.

## Runtime change
- One concise, mandatory phrase-level naturalness rule is added to the existing Stage288 `3. LANGUAGE` instruction.
- Gemini must judge complete phrases and sentences, not isolated words; when a native speaker would not naturally say or sing the line in context, rebuild the whole phrase/sentence rather than patching one word.
- Poetic imagery remains allowed when its meaning is clear and earned.
- Primary Music DNA, selected language, story architecture, section functions and genre-specific recipes remain intact.

## Explicit non-goals
- No additional Gemini call.
- No repeated second natural-language audit in another prompt section.
- No low-score delivery gate, retry loop or automatic full-song rewrite.
- No blanket ban on metaphors, unusual imagery, inversion or poetic language.
- No backend, API contract, Render or deployment change.

## Validation
- Stage320–324 prompt/audit regression tests plus Stage325 natural-expression tests.
- Verify prompt contains one language owner and retains story seed, language and primary Music DNA.
- Verify runtime mirrors, manifests, Android identity and debug APK packaging.
- Real lyric-quality improvement must be measured with matched live Gemini generations across genres; static tests alone do not prove better lyrics.
