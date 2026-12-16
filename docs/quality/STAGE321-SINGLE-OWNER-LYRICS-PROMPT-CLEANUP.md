# Stage321 — Single-owner Lyrics prompt cleanup

## Root-cause findings

The Stage320 client prompt and the Stage253 backend Lyrics system instruction both carried overlapping writing rules. The repeated topics included native-language naturalness, story continuity, genre fit, rhyme, hook, singability and editorial review. Stage253's Lyrics instruction was a 19-item checklist (about 5,800 source characters) layered on top of the client-composed Stage288 brief.

The client also combined two separate story-memory guidance paragraphs. Both contained instructions to avoid repeated story structures, while the prompt itself already owned that rule. The selected Stage315 story premise was prepared by the app but was not inserted into the active Stage288 prompt; the prompt referred to a premise "supplied below" without actually supplying it.

## Stage321 client changes

- Stage288 remains the single owner of universal songwriting craft: natural language, story logic, genre recipe, form/hook, meaningful detail and final editorial pass.
- Stage319 guidance now contains only language-specific prosody. Genre-specific phrasing remains in one verified Stage285 recipe (or one Stage292 fallback).
- Stage308 adds only a unique verse/refrain delivery contrast, and is omitted when a verified Stage285 recipe already contains it.
- The selected Stage315 story premise is now passed once as compact creative data. A user-provided story suppresses the automatic seed and remains authoritative.
- Original Story Memory and Editorial Story Memory remain separate data sources, but the Lyrics request receives one compact data-only summary rather than two overlapping instruction blocks.
- Lyrics receives the selected Music DNA, vocal roles, vocal delivery and ad-lib placement. Production-only instruments, technique, arrangement and production profile prose stay in Styles.

## Prompt-size check

On the same synthetic Melodic Trap/Turkish context with profile data:
- Stage320 client Lyrics prompt: 8,916 characters.
- Stage321 client Lyrics prompt: 5,894 characters.
- Reduction: about 34% in client prompt characters.
- The automatic story premise is now present exactly once; production-only profile text is absent.

These are character counts for a controlled fixture, not Gemini token measurements or proof of improved lyric quality.

## Separate backend change

PR #58 (Stage254) reduces the Stage253 backend Lyrics system instruction from the detailed writing checklist to a compact task/response contract. That PR is separate from this client build and is not deployed.

## Verification and limits

Stage321 tests cover story-seed delivery, manual story override, production-vs-lyrics ownership, language/genre separation, conditional chorus guidance, data-only story memory and five runtime mirrors. CI must build the Android APK before this stage is considered package-ready.

No Render deployment, PR merge, physical-device installation or live Gemini lyric-quality test is included. The next acceptance test is a controlled multi-genre generation comparison using the same briefs and independent editorial scoring.
