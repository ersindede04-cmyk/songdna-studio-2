# MelodiDNA Stage307 — Ordered genre-aware Gemini songwriting presets

**Base:** Stage306 / 8.5.49 / versionCode 149  
**Target:** Stage307 / 8.5.50 / versionCode 150  
**Purpose:** Correct the actual order of the prompt sent to Gemini and consolidate overlapping instructions without changing the generation route.

## Why Stage307 follows Stage306

Stage306 introduced a human-first and balanced motif policy, but its prompt composer still assembled the older compact core and primary-DNA lens before appending the longer evidence-led guidance. The documented priority order and the actual assembled prompt therefore were not fully aligned. Stage307 makes the runtime output itself follow one explicit sequence.

## Actual Gemini prompt order

1. User brief, facts, requested language, form and exclusions.
2. Primary Music DNA writing identity and its specific writing preset.
3. Language-specific naturalness, meaning and semantic clarity.
4. Distinctive human idea and point of view.
5. Optional concrete details and semantic motif soft cooldown.
6. Genre-appropriate song form, chorus/hook and repetition.
7. Prosody, syllable density, stress, breath, cadence and vocal delivery.
8. Restrained editorial craft and preservation of strong lines.

## Preset principles retained

- Organic Afro House: short breathable groove-led phrases, compact motif, meaningful repetition and optional call-and-response.
- Modern Trap / Drill: direct contemporary conversational phrasing, rhythmic emphasis and credible voice; no forced bravado or ornate metaphor.
- Emotional Trap / Cloud Rap: selective melodic imagery, emotionally resonant but natural refrain, grounded human conflict.
- Melodic Rap / Hip-Hop / R&B: conversational verse, melodic chorus contrast, natural syllable placement and inner rhythm.
- Boom Bap / Soul Hip-Hop: grounded observations, lived detail, reflective voice and natural rap cadence.
- Turkish Pop: contemporary idiomatic Turkish, accessible melodic chorus, section contrast and coherent emotional progression.
- Melodic Trap: conversational melodic verse, character-revealing detail and clear melodic refrain.

These are transferable craft behaviours from separate historical editorial samples, not controlled A/B proof. Stage291's 8.1 and 7.8 examples remain human-detail references; their exact prompt command order is not verified.

## Motif policy

Objects and settings remain allowed but never required. There is no object quota, prop ban or forced sensory detail. The system avoids repeated underlying scenes and semantic motif families, not merely repeated nouns. Details remain when they carry character, causality, relationship or necessary emotion.

## Safety and product boundaries

No additional Gemini/API calls, no new planner or generation route, no low-score generation gate, no automatic full-song rewrite, no change to the primary Music DNA, no change to 28 content languages, no change to Stage302/303 memory, and no Render/backend/deployment change. Android application ID remains com.songdna.studio.

## Validation boundary

Tests verify the prompt actually emitted by the composer, genre preset retention, language branching, story-mode branching, inherited Stage305/306 contracts, manifest identity, runtime mirror identity and package metadata. CI/build success does not prove lyric quality. Final quality acceptance still requires matched same-brief Stage306/307 generations and separate editorial scoring; text-only review cannot validate Suno audio performance.
