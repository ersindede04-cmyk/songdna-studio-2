# MelodiDNA Stage271 — Language and Hook Precision

Date: 2026-12-12  
Target: Android 8.5.15 / versionCode 115  
Base: Stage269 A + Stage270 Natural Songwriting Craft

## Why this revision exists

The six-song editorial test set averaged 7.25/10. The weakest observed dimension was natural Turkish (approximately 6.42/10, retroactively estimated from the six overall judgments and therefore not a separately recorded metric). The recurring defects included malformed or unnatural expressions, rhyme-driven word choices, repeated Verse 2 information, generic chorus slogans and weakly motivated details.

## Stage271 additions

1. Native-use test: idiomatic language, natural register, no invented forms or rhyme-only obscure synonyms.
2. Plain-paraphrase test: the line must preserve the intended meaning when restated as ordinary speech.
3. Decorative-filler control: images must reveal a human feeling, choice, relationship, memory or consequence.
4. Detail authenticity: motivated details without occupation caricatures, tool lists or invented technical trivia.
5. Verse progression: narrative Verse 2 adds a new fact, action, consequence, memory or changed understanding; cyclical forms remain cyclical.
6. Hook distinctiveness: one natural, memorable, song-specific chorus anchor; avoid generic slogans and interchangeable titles.
7. One selective micro-edit only.

## Guardrails

- Existing /api/lyrics endpoint and validation/retry/audit flow remain unchanged.
- No additional planner/API request, score gate, automatic full-song rewrite or third output.
- User brief, selected language, narrator, story facts, primary Music DNA, BPM, groove and vocal roles remain authoritative.
- Android applicationId remains com.songdna.studio.
- No Render deployment and no merge to the default branch.

## Evaluation protocol

After the debug APK is available, test six new, distinct briefs across different Music DNA profiles using the same six criteria as the prior scorecard: story/coherence, natural language, character/lived-in detail, emotional effect, chorus/originality and singability/music fit. Do not count a repeated lyric with a changed Styles prompt as a new independent song. Record audio/listener assessment separately from lyric-only editorial scores.

## Important limitation

Prompt-level regression tests verify that the new writing constraints are present and routed through both generation modes. They cannot prove that the model obeys them or that the resulting songs score higher. Only the matched user test set can establish that.
