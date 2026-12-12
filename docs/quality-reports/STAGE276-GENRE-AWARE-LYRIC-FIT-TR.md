# MelodiDNA 8.5.20 — Stage276 Genre-aware Lyric Fit

## Purpose
Stage276 adapts lyrics to the already selected Music DNA. It does not redesign production, instruments, BPM, groove, arrangement, Styles, vocal roles or user choices.

## Targeted lyric improvements
- Turkish naturalness and prosody: syntax, idiom, suffixes, stress, phrase boundaries, breath and singable pronunciation.
- Organic Afro House: meaningful concise vocal ideas, intentional repetition, optional semantic call-and-response, no fabricated cultural language.
- Melodic Rap / Melodic Trap: natural rap-speaking verses, more melodic and spacious hook, varied flow density, rhyme subordinate to meaning.
- Modern Trap / Drill: distinct narrator, rhythmic contrast and flow variation, no default stereotype or generic threat/slogan vocabulary.
- Common layer: plain meaning, section function, song-specific hook, selective minimal repair.

## Scope and guardrails
- Existing Music DNA and production prompt are preserved.
- Existing Styles + Lyrics output contract is preserved.
- Existing single /api/lyrics request is preserved.
- No extra planner/API request, score gate, generation blocking, full-song auto rewrite or third output.
- Android application ID remains com.songdna.studio; version 8.5.20, versionCode 120.

## Validation
Focused Stage276 tests verify protocol presence on automatic and user-brief routes, five runtime mirrors, Turkish and selected-language rules, genre-specific lyric profiles, production-preservation guardrails and Android identity. These tests validate code wiring, not actual lyric quality.

## Next validation
Generate matched same-brief examples for Melodic Rap, Organic Afro House and Modern Trap/Drill, compare against Stage275, and score language, story, hook and text-predicted flow independently. Actual vocal delivery requires audio listening.
