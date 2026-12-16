# MelodiDNA Stage330 — Line-by-line editorial review and score calibration

Base: verified Stage329 artifact / 8.5.72 / versionCode 172  
Target: 8.5.73 / versionCode 173

## Source audit findings

- LYRICMIND reviewed the complete lyric in one Gemini request, but its response contract did not require an assessment record for every physical lyric line. The parser verified reported quotations, not the completeness of the scan. A short list of obvious findings could therefore look like a complete review.
- The independent Gemini review reused the same core audit contract. It was a separate request with no previous findings in its input, but the application could not prove that every line had been inspected.
- Music Fit and Cultural DNA Fit returned specialist findings and scores without a per-line coverage ledger.
- Score calibration accepted partial dimension coverage (four of six editorial dimensions) and applied small fixed penalties. A missing core dimension or a cluster of serious verified line defects could therefore be hidden by stronger unrelated dimensions.
- The source already contains separate specialist scoring and a combined informational overview. Stage330 preserves the specialist score ownership and existing overview; it does not use one domain's score to alter another domain's score.

## Stage330 changes

- Existing LYRICMIND, Gemini Independent Review, Music Fit and selected Cultural DNA Fit now request a compact line-review ledger in the same existing Gemini call. No extra Gemini call or endpoint is added.
- Each nonblank physical source line must appear exactly once with its physical line number and exact source text. Section tags are marked structural. Lyric lines receive a domain-specific status: clean/issue/uncertain, compatible/mismatch/uncertain, or relevant/neutral/uncertain.
- The parser validates exact line text, duplicate/missing line numbers and consistency between line statuses and verified issue quotations. A partial, uncertain or contradictory ledger is shown as incomplete and cannot receive a numeric overall score.
- LYRICMIND's prompt explicitly checks every line and its words/collocations in whole-song context, while retaining native-language grammar, idiom, meaning, story, genre/register, rhyme and singability checks.
- Genre guidance remains adaptive: the primary Music DNA controls register and phrasing; secondary fusion does not replace it. Poetry and traditional diction are not flattened into everyday speech.
- Music Fit and Cultural DNA Fit keep their own scopes and line-level assessments. Cultural Fit remains unscored without a selected, source-documented tradition and evidence.
- Overall scores now require all required specialist dimensions and complete line coverage. Verified issue penalties are confidence-weighted; serious language/story weakness and multiple high-severity lines impose transparent score ceilings. Low-confidence observations do not lower the score.
- Suggestions remain user-controlled. No automatic lyric replacement, full-song rewrite, generation gate, backend change or Render deployment is introduced.
- Existing runtime copies are synchronized; Stage329 Organic Rap routing and Stage328 story/natural-language work are preserved.

## Validation

- Focused regression coverage includes complete and incomplete line ledgers, wrong source quotations, duplicate/missing lines, issue/status contradictions, missing score dimensions, confidence-weighted penalties, severity ceilings, independent Music Fit/Cultural Fit ledgers, and runtime mirror integrity.
- The Stage320–Stage329 regression suite and Stage330-specific suite are run in CI.
- Passing automated tests verify contracts and integration, not live Gemini editorial quality. Matched live generations across Organic Afro House, Melodic Trap, Modern Trap/Drill, Emotional Trap, Melodic Rap, Boom Bap and Turkish Pop are still required before claiming a real-world quality increase.
- No physical-device installation or live Gemini benchmark is claimed by this source change.
