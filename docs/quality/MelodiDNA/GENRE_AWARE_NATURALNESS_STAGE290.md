# MelodiDNA Stage290 — Genre-Aware Naturalness

## Purpose

Improve the human-written feel of lyrics without making every genre use the same poetic register. One universal natural-language standard applies to every genre; the amount and form of poetic/artistic expression are selected by the active Music DNA.

## Frozen decisions

1. Natural, idiomatic language and clear meaning are mandatory in every genre.
2. There is no universal requirement to sound poetic.
3. Poetic imagery and metaphor remain available where they serve the selected genre, emotion, narrator and song.
4. Modern Trap / Drill may prefer direct, contemporary, concise and grounded language; do not force literary ornament.
5. Melodic Pop, Emotional Pop, Arabesk/Fantezi and other expressive melodic profiles may use stronger imagery and poetic phrasing when it sounds natural.
6. Organic Afro House favors rhythmic, flowing, breathable phrases and meaningful repetition; poetic language is optional, never forced.
7. Melodic Rap / Emotional Trap balances conversational phrasing with selective melodic imagery.
8. Rhyme never overrides meaning, idiom, grammar, narrator identity or singability.
9. Preserve successful profile-specific prompt material verbatim unless a matched test proves a change is better.
10. Never rewrite good lines merely to demonstrate editing. Make the smallest necessary correction.

## Implementation strategy

This stage begins with a narrow, evidence-led change. Do not add a new planner, generation request, scoring gate, automatic full-song rewrite, or extra editorial pass. Do not increase the number of prompt layers by repeating existing requirements.

Before touching the production lyric prompt, map the selected Music DNA/profile values to a small set of writing-register behaviors. The mapping must be explicit, deterministic, conservative, and subordinate to the user's selected genre/fusion and language. Unknown or mixed profiles must fall back to the existing prompt unchanged.

The first candidate change should be a short, genre-aware register instruction only. It must not alter Styles generation, BPM, groove, instruments, arrangement, energy, vocal roles, ad-libs, user selections, or the /api/lyrics request contract.

## Controlled evaluation

Use the five-song Benchmark v1 as the initial reference, while clearly distinguishing exact recorded song scores from reconstructed subdimension estimates.

Run paired A/B generations with identical briefs, language, Music DNA, BPM, vocal roles, and other settings:

- A: current Stage288 production prompt unchanged.
- B: Stage288 prompt plus the smallest genre-aware naturalness instruction.

Evaluate independently:
- idiomatic naturalness and word collocations;
- semantic clarity and story continuity;
- genre-appropriate poetic register;
- forced rhyme / awkward syntax;
- singability and vocal flow;
- chorus identity and memorability;
- Music DNA fit.

A code test or successful APK build is not evidence of lyric-quality improvement. Do not claim an 8+ result without real generated-song evaluation. Reject B if it improves one dimension by damaging another or if it causes any profile regression. Do not add a further layer (C) unless A/B results identify a specific remaining failure that justifies it.

## Protected production boundaries

- Stage252 Render backend, service configuration, secrets, environment variables, deployment state and production behavior are out of scope and must remain untouched.
- No Render deployment, service edit, default-branch merge, or PR merge.
- Preserve the existing /api/lyrics single-request flow and Styles + Lyrics outputs.
- Preserve Android application ID com.songdna.studio, Gradle 8.9 and SDK 35.
- Keep Stage270 as the music-style scoring reference and Stage288 as the current prompt-synthesis code baseline.
- Keep existing profile-specific prompt strengths, especially Organic Afro House and the evaluated Trap/Drill, Melodic Trap, Melodic Rap/R&B, Turkish Pop and Boom Bap/Soul Hip-Hop guidance.

## Completion criteria

The implementation is eligible for acceptance only when:
1. Focused tests prove the genre/register mapping is deterministic and leaves unknown profiles unchanged.
2. Existing profile prompt snapshots and runtime mirrors remain intact except for the explicitly approved minimal instruction.
3. Existing API contract and production configuration are unchanged.
4. Matched A/B lyric outputs show a measurable improvement in naturalness without lowering story, memorability, singability or Music DNA fit.
5. The user reviews the generated songs before any merge or deployment.

## Stage290 implementation progress

The first isolated implementation has been added:
- `backend/genre-aware-naturalness.js`: deterministic, conservative profile classifier and short writing-register guidance.
- `backend/tests/genre-aware-naturalness.test.js`: focused tests for the supported profiles, unknown-profile fallback, fusion fallback and conflicting profile signals.
- Local execution of the ten focused assertions completed successfully (10/10).

Important integration status: the helper is not yet connected to the live `callGemini` lyric system prompt. This is deliberate until the complete source can be safely inspected and the smallest insertion point confirmed. Therefore this commit does not yet change generated lyrics. Do not treat helper tests as proof of lyric-quality improvement.
