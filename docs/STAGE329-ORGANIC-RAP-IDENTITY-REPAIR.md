# MelodiDNA Stage329 — Organic Rap Identity Repair

Base: verified Stage328 artifact / 8.5.71 / versionCode 171
Target: 8.5.72 / versionCode 172

## Finding
The active primary-genre recipe selector checks broad Boom Bap / Soul Hip-Hop tags before distinguishing Organic Rap. The Organic Rap profile contains Boom Bap, Soul Hip-Hop and Melodic Rap descriptors, so it inherits the Boom Bap recipe. The compact classifier also lacks an Organic Rap identity.

## Change
- Add an explicit Organic Rap branch before broad Boom Bap matching.
- Give Organic Rap a warm, organic, rap-led conversational cadence and purposeful internal rhythm.
- Prevent automatic drift into Drill aggression, trap bravado, cloud-rap abstraction or highly sung melodic-trap delivery unless selected by the user.
- Add organicRap classification before broad Boom Bap and rap matches.
- Preserve Boom Bap, Melodic Trap, Emotional Trap / Cloud Rap, Modern Trap / Drill, Organic Afro House, Melodic Rap / Hip-Hop / R&B and Turkish Pop recipes.

## Boundaries
No new prompt layer, Gemini call, validator, filter, score gate or automatic rewrite. No Music DNA audio parameter, BPM, instrument, groove, vocal-role, backend or Render change. Stage328 semantic memory and natural-language/story guidance remain intact.

## Validation
Focused tests check Organic Rap routing, neighbouring genre presets, writing-only scope, runtime mirror equality and release identity. A successful build proves technical integrity, not lyric quality. Live matched Gemini generations for Organic Rap and Boom Bap are still required.


## Regression note
The inherited Stage320–328 release-identity assertions pin the base package to Stage328 / 8.5.71 / 171. Stage329 keeps their behavioural coverage but excludes those historical version-only assertions from the new run; Stage329 has its own explicit five-mirror and 8.5.72 / 172 identity test. Organic Rap routing tests include the exact descriptor string used by the Organic Rap Music DNA profile, even when the words Organic Rap are not present in the descriptor itself.
