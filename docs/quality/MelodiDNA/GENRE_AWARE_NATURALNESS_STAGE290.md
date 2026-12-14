> **Historical record:** This Stage290 design note is retained for traceability. Its stacked Stage278–290 prompt composition is superseded in the Stage292 candidate by the compact shared core plus one primary-Music-DNA lens documented in COMPACT_GENRE_AWARE_QUALITY_STANDARD_STAGE292.md. The older builders remain in source for historical tests but are no longer called by the active prompt composer. No UI translation or localization work is part of Stage292.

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

The genre-aware instruction is now integrated into `stage288-complete-prompt-synthesis.js`, the existing combined lyric-prompt builder:

- Stage288's historical prompt sections are still composed in the same order and are not rewritten.
- Stage290 appends one short register instruction only when the selected primary Music DNA maps unambiguously to a supported profile family.
- The primary Music DNA is authoritative. An unknown primary profile never inherits a register from a recognized secondary style.
- Named fusions, conflicting known profile signals and unknown profiles receive no additional instruction.
- Supported mappings: Organic Afro House; Modern Trap / Drill; Melodic Trap / Melodic Rap / Emotional Trap / Cloud Rap; Boom Bap / Soul Hip-Hop; expressive melodic profiles including Turkish Pop, Arabesk, Fantezi and Turkish Classical Art Music.
- No additional Gemini call, API route, Styles prompt, output field or request contract was added.
- The former backend-only helper was removed; the instruction now sits in the prompt-composition layer that the app's existing lyrics flow calls.

Focused Node tests now cover profile mapping, primary-DNA priority, fusion/conflict fallback, unknown/traditional fallback and prompt-section order. These tests validate deterministic prompt composition only; they do not establish improved song quality.

### Read-only Render verification

The user approved a read-only inspection of the Render workspace. The `songdna-ai-api` service was confirmed active and not suspended. Its deployed commit is `9f40ff0710168b244a81a42126c377e95da633a3`; automatic deployment is disabled. At that historical inspection, its build/start commands extracted and ran a legacy source archive rather than the root `backend/server.js` tracked in the development branch. That archive is no longer an approved backend target; Stage252 is the sole current Render reference.

The legacy archive's backend server file was extracted and confirmed complete (41,000 uncompressed bytes, including the Gemini request handler and server listener). Therefore the truncated root `backend/server.js` was a repository/source-consistency problem, not evidence that the live Render service was running that truncated file. No Render setting, environment variable, deployment, restart or production resource was changed.

**Backend governance update (2026-12-14):** The preceding paragraphs are a historical record of the read-only inspection at that time, not a current deployment instruction or compatibility target. The previously deployed backend generation is superseded and cancelled. Stage252 is now the sole approved Render backend reference; future backend work and verification must use Stage252. This historical report does not authorize any live Render change.

Render application logs dated 10 December show Gemini `gemini-3.1-flash-lite` temporary high-demand responses and Free Tier input-token-per-minute quota errors (reported limit 250,000). This is a provider quota/rate-limit issue, not a Stage290 code failure. No new generation request was sent during this inspection.

### Current acceptance status

- Prompt-layer integration: implemented on the Stage290 branch.
- Focused tests: 12/12 passed locally with Node's built-in test runner after the prompt-layer integration change.
- Full source-package / Android asset mirror integration: not verified; the complete Stage252 source ZIP is not present in the accessible branch tree.
- Matched A/B lyric generation and user quality review: not yet performed.
- Production Render: untouched; no deployment.
- PR #29: remains draft and unmerged.

Do not claim a lyric-quality improvement until paired A/B song generations are reviewed. Do not merge or deploy without the user's explicit approval.
