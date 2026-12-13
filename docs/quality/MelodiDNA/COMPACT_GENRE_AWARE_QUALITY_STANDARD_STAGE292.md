# MelodiDNA Stage292 — Minimal Genre-Aware Lyric Quality Standard

## Status and scope

This is the active lyric-writing standard for the Stage292 candidate. It replaces the stacked Stage270–290 prompt composition with one short shared core and, when the primary Music DNA is recognized, exactly one matching genre lens.

This is a lyric-quality change only. UI layout, Turkish interface wording, the 14 UI-language translations, content-language selectors and localization are explicitly out of scope and remain unchanged for Phase 2.

## The shared core

Every lyric follows the user's brief, selected language, facts, point of view, exclusions and requested form. Language must be idiomatic and believable, with clear meaning and coherent people, actions, references and story logic. Meaning and natural speech come before rhyme. The selected primary Music DNA determines poetic intensity, word choice, phrase density, stress, repetition and section delivery. The hook should be specific and memorable; phrasing should be singable in the selected groove. Avoid default plot templates and stock imagery. Preserve strong lines and change only what genuinely needs fixing.

## One genre lens, never a stack

The primary Music DNA is authoritative. Secondary tags do not replace it. The active prompt selects no more than one concise writing lens:

- **Organic Afro House:** short, breathable, groove-led phrases; a small motif; repetition develops meaning or energy; call-and-response only when the vocal roles support it.
- **Amapiano:** relaxed cyclical phrasing and compact motifs that leave space for the log-drum groove.
- **Modern Trap / Drill:** contemporary, direct, conversational language; sharp rhythmic emphasis; no forced ornament, bravado or punchlines.
- **Melodic Trap / Emotional Trap / Cloud Rap:** conversational, rhythmically shaped verses with selective melodic imagery and song-specific emotion.
- **Melodic Rap / Hip-Hop / R&B:** individual conversational voice, varied cadence and purposeful internal rhythm.
- **Boom Bap / Soul Hip-Hop:** grounded observations, lived detail and conversational rap cadence; wordplay serves meaning.
- **Turkish Arabesk Rap:** emotionally direct melodic expression with contemporary rhythmic verses.
- **Melodic Pop / Turkish Pop / Turkish Slow / Global Pop:** accessible melodic phrasing, natural expressive language and a memorable singable refrain.
- **Arabesk / Fantezi:** emotionally direct, expressive melodic language grounded in a specific human conflict, not cliché accumulation.
- **Turkish Classical / Makam / TSM:** respect only the specified makam, usûl, repertoire language and vocal form; never invent archaic diction or musical forms.
- **Turkish Folk / THM / Zeybek / regional folk:** natural oral phrasing and the selected regional identity; dialect only when requested and accurate.
- **Other traditional forms:** respect the selected tradition's documented language, vocal practice and form; do not invent dialect, ritual words or cultural claims.
- **Electronic dance:** concise vocal motifs shaped by groove and meaningful repetition; a full narrative is optional.
- **Rock / Alternative:** distinctive direct voice and a refrain whose force is earned by the song's central tension.
- **Dancehall / Reggae:** relaxed syncopated conversational phrasing without caricatured patois or imported slang.
- **Indian popular / film music:** selected Indian popular idiom and vocal phrasing, expressed naturally in the chosen language.
- **Regional popular dance styles:** local groove and natural vocal phrasing, without invented language or generalized cultural stereotypes.
- **Latin styles:** natural phrasing in the selected language and respect for the documented rhythmic/vocal character.

Unknown or ambiguous primary profiles receive the shared core only. The system must not guess a genre register from secondary tags.

## Retained principles from earlier stages

The following earlier requirements remain because they protect real quality:
- preserve the user's brief, story facts, narrator and point of view;
- idiomatic native-language phrasing and clear meaning;
- rhyme never distorts meaning, grammar or natural stress;
- coherent character, event and reference continuity;
- original, motivated details rather than random props or stock scenes;
- a song-specific, memorable hook;
- genre-appropriate phrase density, stress, repetition and section shape;
- singability and respect for documented cultural / traditional forms;
- preserve strong lines and make only the smallest necessary repair.

These are consolidated into the shared core and one relevant genre lens. They are not separate repeated prompt stages.

## Removed from the active prompt path

The active composer no longer concatenates the old Stage278, Stage279, Stage281/282, Stage283, Stage285 and Stage290 instructions. Their useful principles are retained above; duplicate meaning checks, repeated hook tests, repeated editorial passes, repeated priority ladders and repeated product/API guardrails are not sent to Gemini again.

The historical builders remain in the inherited source for traceability and legacy regression tests, but the active buildStage285BestGenreGuidance hook is replaced by the compact Stage292 composer. Only one shared core and at most one primary-DNA lens reach the lyric prompt.

No universal poetic register is imposed. Naturalness is universal; artistic intensity and delivery belong to the selected Music DNA.

## Protected behavior

- Existing single lyrics request and /api/lyrics flow.
- Existing Styles + Lyrics output contract.
- Selected language, primary Music DNA, BPM, groove, production, arrangement, energy, vocal roles and user choices.
- No new planner, Gemini request, extra generation pass, score gate, blocked generation, automatic full-song rewrite or third output.
- Stage252 Render production and all Render settings remain untouched.
- No merge or deployment is performed by this change.

## Validation and evidence

Focused tests verify deterministic profile routing, the single-core/single-lens prompt shape, primary-DNA precedence, unknown-profile fallback, runtime mirrors and unchanged API hook. These tests prove prompt composition and technical integrity only.

The current cross-genre Turkish sample set (six songs, mean 7.25/10, minimum 6.9) and seven-language pilot (mean 7.19/10) remain descriptive reference data, not controlled A/B evidence. Real matched generations across different Music DNA profiles are still required before claiming that Stage292 improves lyric quality. Reject the change if one genre improves while another regresses.

## Phase separation

Phase 1 is lyric and Music DNA quality only. Phase 2 will address Turkish UI wording and the remaining UI-language translations after the quality work is reviewed and accepted. No interface translation work is included here.
