# Stage336 — Independent Editorial Scoring and Evidence-Based Conflict Review

## Objective

Improve lyric-editorial reliability without redesigning the existing compact interface or changing the API/Render deployment. Preserve the Stage335 sequential audit and complete line-review ledger.

## Four independent specialists

1. **LYRICMIND — language and lyric craft.** Evaluates native-language naturalness, collocations, grammar, meaning, line-level expression, rhyme/flow and the P1/P2 songwriting checks.
2. **Gemini Independent Story Editor — narrative causality.** Uses a separate seven-dimension rubric: `causal_coherence`, `event_progression`, `conflict_development`, `character_motivation`, `emotional_arc`, `resolution_strength`, `originality_cliche_resistance`. It does not reuse LYRICMIND's language rubric or score.
3. **Cultural DNA Fit — cultural fit.** Scores only a selected, source-supported tradition. It returns insufficient reference rather than inventing cultural authority.
4. **Music Fit — musical usability.** Evaluates the selected Music DNA, tempo/phrase flow, vocal delivery, section/hook structure, transitions and arrangement fit. Long-line density, breath/stress, ad-libs and melodic emphasis are explicit checks.

Each specialist sees the complete source lyrics and context, performs its own line review and keeps its own score. The score calibration engine applies domain-specific evidence requirements and ceilings; one domain's strong result cannot compensate for another domain's weak result.

## Final Gemini role

Final Gemini is an evidence adjudicator, not a fifth scoring engine. It receives the full lyrics, all four specialist reports, and their line-level review ledgers. It must:

- compare opposing findings criterion by criterion;
- record each specialist's position as supports, criticizes or not_assessed;
- distinguish true contradiction, different domain scope, missing evidence and unresolved disagreement;
- explain which rationale is better supported, or leave the issue unresolved;
- preserve minority findings and never use majority vote;
- treat silence or missing line evidence as not_assessed, never as approval;
- verify the full line ledger and issue anchors;
- never create, change, average, normalize or raise any specialist score.

A missing or incomplete conflict ledger leaves the final audit incomplete.

## Post-edit behavior

When the user accepts a phrase replacement or enters a custom replacement, the four specialist engines and Final Gemini automatically re-run against the updated complete lyrics. A changed word is not treated as a quality improvement by itself. The new independent evidence determines whether a score changes. Original lyrics remain unchanged until the user accepts a replacement.

## P1 and P2 checks

**P1**
- Later sections add a new event, consequence, discovery or motivated decision; no paraphrase-only Verse 2.
- Chorus carries the central conflict or emotional truth.
- Reduce ready-made poetic clichés and interchangeable metaphors.
- Check long lines for syllable density, stress, breath and vocal flow at the selected BPM.

**P2**
- Title, chorus and ending reinforce one central theme while the ending adds meaning.
- Ad-libs, response vocals and melodic emphasis are purposeful, section-aware and appropriate to the selected Music DNA; silence remains valid.

## Section-label ledger correction

The complete line-review ledger recognizes both bracketed and parenthesized Suno section labels (for example `[Verse 1]` and `(Verse 1)`) as structural lines. This prevents otherwise valid songs from being marked incomplete solely because they use parenthesized section labels.

## Regression coverage

- The six problematic `BAŞKA ŞEHİR` expressions are preserved as a prompt regression fixture.
- Tests cover independent story calibration, no composite score, conflict reconciliation, Final Gemini's no-score role, automatic post-edit re-review, P1/P2 prompt ownership and bracketed/parenthesized section tags.
- The full Stage320–Stage336 regression suite passed locally: 112 tests, 0 failures.

## Release scope

- Android package: `com.songdna.studio`
- Version: `8.5.77`
- Version code: `177`
- Build: Android Debug APK, Gradle 8.9, SDK 35
- Backend/API and Render deployment: unchanged
