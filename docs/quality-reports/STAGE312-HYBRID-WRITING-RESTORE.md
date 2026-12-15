# MelodiDNA Stage312 — Stage285 Natural Writing + Stage307/308 Craft

## Investigation basis

- Stage285 reference source: verified GitHub Actions run **49041236749**, version 8.5.29 / versionCode 129.
- Stage311 working baseline: verified GitHub Actions run **49616779127**, version 8.5.54 / versionCode 154.
- The Stage285 source was compared directly with the Stage311 source archive, not inferred from release notes alone.

## Findings

1. Stage285's seven historically tested primary-genre recipes existed in its source, but the Stage311 active prompt path no longer called that Stage285 helper. Stage287 used its own shorter genre lenses instead.
2. The ordered Stage307 composer and conditional Stage308 melodic-chorus editorial existed in the loaded Stage288 module, but Stage287's active prompt did not call that composer. The richer ordered craft layer was therefore present but inactive.
3. Stage311's automatic story concept was passed as a full story brief and repeated again inside writerDirective. The directive was also capped at 1,500 characters, so the repeated block consumed prompt space and could be truncated.
4. Stage311 had 16 event families with two coherent conflict/choice/outcome bundles each: **32 narrative arc variants**. Its 48 scene actions and 90 optional detail ideas increased scene and detail variety, but did not increase the underlying arc combinations.
5. The Stage311 direction to use simple everyday language needed an explicit counterweight: Stage285 stated that natural language must not become simplistic, childish, flat or monotonous. The new direction restores that balance without inviting ornamental writing.

## Preserve unchanged

- Stage285's natural, idiomatic, meaning-first writing and its seven historically evaluated genre recipes.
- Stage307's ordered creative brief and Stage308's conditional melodic-chorus craft.
- Stage297's tradition-specific Turkish melodic grammar and Stage293's selected-language lexical support.
- Stage310's coherent human event/relationship/conflict/choice/consequence architecture.
- Stage311's 48 scene-action cues, 90 optional detail ideas, successful-song memory, inflected-detail recognition and 16-song soft cooldown.
- The 16 non-love + 16 paired-love rotation, manual story priority, primary Music DNA, user-selected section editing, advisory scoring and Styles + Lyrics output contract.

## Stage312 changes

- Connect the active Stage287 lyrics prompt to the loaded Stage307/308 ordered composer.
- Restore the Stage285 historical recipe for Organic Afro House, Turkish Pop, Emotional Trap/Cloud Rap, Modern Trap/Drill, Boom Bap/Soul Hip-Hop, Melodic Rap/Hip-Hop/R&B and Melodic Trap. Other genres continue to use the broader Stage292 lens; Stage297 remains available for traditional profiles.
- Order the creative priorities as user brief, natural language/meaning, songwriting/flow, primary Music DNA, human originality/story, detail restraint, prosody and restrained final edit.
- Explicitly preserve artistic nuance: natural language is not required to be plain, childish, flat or literal.
- Convert the automatic story brief into compact prose and keep the writer directive separate. The story brief is sent once, not repeated inside the directive.
- Expand the coherent arc inventory from 32 to **64 variants** (four per event family), while retaining the same 16 event families and all existing memory/cooldown behavior.
- Keep the 48 scene actions and 90 optional detail suggestions. Zero or one optional detail may be used; no prop quota or object ban is introduced.

## Prompt and API behavior

- The existing /api/lyrics request remains the only normal lyric-generation request.
- No new planner, backend endpoint, score gate, automatic full-song rewrite or extra Gemini request is added.
- The story brief remains a creative spine, not a field-by-field lyric checklist. Gemini may invent scenes, dialogue, motives, pacing and emotional turns; a suggested outcome is not mandatory.
- Groove-led songs may remain compact and motif-led. Narrative forms may progress through action and consequence.

## Validation

- 25 focused Stage312 + inherited Stage310/311 tests pass.
- The three source-packaging tests pass.
- Tests cover all seven Stage285 recipes, Stage308 conditional chorus, Stage297 traditional grammar, 64-variant story architecture, 500 coherent concept samples, detail-memory cooldown, single-request integration, release identity and runtime mirrors.
- CI will build and verify Android **8.5.55 / versionCode 155 / com.songdna.studio**.
- These checks validate implementation and prompt delivery, not guaranteed artistic improvement. Actual lyric quality still requires matched generations across genres and objective editorial review.

No backend, Render service, production environment or deployment configuration is changed. This PR remains separate from the main branch and is not merged or deployed.
