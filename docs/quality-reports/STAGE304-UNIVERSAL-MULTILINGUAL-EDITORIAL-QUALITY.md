# MelodiDNA Stage304 — Universal multilingual editorial quality

## Objective
Apply the repository-wide natural-language and songwriting quality standard across all 28 supported content languages, while evaluating each language by its own grammar, idiom, register, script, stress/prosody and songwriting conventions.

## Implementation
- LYRICMIND now includes the selected language profile's script, prosodic alignment unit and language-specific guidance in its audit prompt.
- The Turkish-only collocation/suffix/word-order special case is removed. Every selected language is evaluated using its own morphology, agreement, word order, idiom, collocations, register, spelling and prosody.
- Canonical language IDs are preferred over localized labels. Common localized labels are supported as aliases.
- The same language-aware guard is included in user-selected phrase correction and selected-range rewrite prompts.
- Unknown language labels fail safely: confidence is zero and language-specific corrections must not be invented.
- Automated profile guidance is not represented as proof of native-speaker fluency. Human native-speaker review remains necessary for claims of idiomatic naturalness, dialect authenticity and final singability.

## Preserved behavior
- Stage303 story and semantic diversity remain unchanged.
- Independent editorial dimensions and Music Fit calibration remain unchanged.
- Scores remain advisory; low scores do not block generation or delivery.
- No automatic full-song rewrite or motif-triggered retry.
- User-selected correction remains user-controlled.
- No new Gemini/API request or output field.
- Android application ID remains com.songdna.studio.
- Render Stage252, backend, API contract, secrets, environment and deployment remain untouched.

## Validation boundary
Automated tests verify profile routing, prompt composition, safe fallback, runtime mirrors and story-engine preservation. They cannot establish idiomatic native-speaker quality across all 28 languages. Matched samples and qualified native-speaker reviews remain required before language-specific quality claims.
