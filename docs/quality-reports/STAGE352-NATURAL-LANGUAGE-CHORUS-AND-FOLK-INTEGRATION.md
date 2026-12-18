# Stage352 — Natural Language, LYRICMIND Chorus Consistency and Turkish Folk Integration

## Baseline and preservation
- Base: Stage351 branch head `798b9090d388fbf551789f288c5aa248d7b89595`.
- Preserve Stage348–351 behavior and the existing Stage288/Stage293 lexical retrieval API.
- Preserve Stage298's 115 curated Turkish records and Stage300's single-packet retrieval architecture.
- No new audit engine, no extra Gemini request, no backend/API change, no API-key change, no replacement of existing quality engines.
- Keep primary Music DNA authoritative; never allow a selected folk profile or secondary style tag to redirect modern primary genres.

## Approved prior decisions carried forward
### Turkish language and folk libraries
Stage298 added:
- `turk-yasayan-gunluk-dil.json` (30 records)
- `turk-halk-muzigi-soz-varligi.json` (40 records)
- `turk-arabesk-duygu-ek-kutuphanesi.json` (25 records)
- `turk-sanat-muzigi-gufte-ek-kutuphanesi.json` (20 records)

Each record must retain meaning, emotion/theme, genre/tradition, register, natural context, misuse warning/usage guidance, source/provenance and verification status where available. Do not flatten regional, ritual or tradition-specific language into universal Turkish.

Stage300 established the existing retrieval contract:
`retrieveLexicalPacket({ musicDNA, requestText, region, tradition, limit })`
Gemini receives only a small context-selected packet, not entire libraries. Expressions are optional suggestions; natural language, meaning and story coherence outrank rhyme. Keep this one existing prompt integration; do not add another Gemini call.

### Turkish Folk Music hierarchy and tradition boundaries
Keep **Türk Halk Müziği** as the primary genre and expose selectable subprofiles beneath it, with localized display labels and unchanged internal IDs. Existing profile libraries include:
- Karacaoğlan / Türkmen-Yörük
- Şah Hatâyî
- Alevi-Bektaşi deyiş / nefes
- Pir Sultan Abdal
- Kul Himmet
- Âşık Veysel
- Erzurumlu Emrah
- Dadaloğlu
- Dertli
- Âşık Mahzuni Şerif
- Abdullah Papur
- Ozan Arif
- Modern Türkü
- Anadolu yöreleri / ağızları

Keep cultural profile, regional character and musical folk form as separate dimensions. Preserve form guidance for Türkü, Bozlak, Zeybek, Horon, Atma türkü, Maya, Hoyrat, Barak, Halay and Karşılama/Roman. Karadeniz regional varieties (Trabzon, Rize, Giresun, Ordu, Artvin, Hemşin) must not be collapsed into a generic accent; Laz language must not be conflated with Turkish dialect. Değişen yöre veya gelenek belirtilmeden ağız/ritüel kelimesi uydurulmaz. Never copy an ozan's lyrics or imitate a named artist.

## Stage352 implementation scope

### 1. Natural-language and meaning-aware correction
Improve the existing LYRICMIND / current correction engines in place. Every suggested replacement must be checked against:
- the complete song meaning and story progression;
- narrator, character motivation, point of view and emotional arc;
- the local line and surrounding stanza;
- the section's musical function (especially hook/chorus);
- primary Music DNA, selected folk form, cultural profile and region;
- ordinary Turkish grammar, idiom, register and singability.

A replacement is not acceptable merely because it sounds poetic, rhymes or avoids a repeated word. Prefer a natural, semantically accurate line that preserves the writer's intent. Do not invent a new plot fact or change who did what. If context is insufficient, report uncertainty rather than proposing a confident rewrite.

### 2. Chorus identity: one canonical correction mirrored across every repeated chorus
**Core rule: the chorus is the song's identity. Repeated choruses are intended to remain the same, not to be independently rewritten.**

When an issue is found in a NAKARAT / CHORUS:
- identify the canonical chorus text and all its repeated occurrences using section boundaries and lyric structure;
- suggest one correction for the faulty word/phrase in the canonical chorus;
- locate the exact corresponding word/phrase in every repeated chorus (e.g. second/final chorus);
- show the same replacement in the corresponding position in every repetition, using colored character/text highlighting so the user can immediately see that the second chorus must receive the identical change;
- preserve the rest of each chorus exactly; do not create separate stylistic variants or independently paraphrase the repetitions;
- display the original -> proposed replacement once as the canonical edit and visibly mark every linked occurrence as the same synchronized edit;
- if repetition differs only by punctuation/capitalization or harmless formatting, still link it; if the corresponding text genuinely differs or cannot be aligned with confidence, flag it for review instead of guessing;
- do not propagate the change into verses, pre-choruses, bridges or unrelated repeated phrases;
- distinguish proposed edits from accepted/applied edits and require the user's explicit approval before changing the lyric.

Example behavior:
Original chorus 1: "Yolum sana çıkar, kalbim seni anar"
Original chorus 2: "Yolum sana çıkar, kalbim seni anar"
Proposed correction: "anar" -> "çağırır"
Preview must show "çağırır" highlighted in BOTH chorus 1 and chorus 2 at the corresponding location. The user should not have to manually repeat the same edit.

When the user accepts the linked chorus correction, apply the identical lexical replacement to all linked chorus instances against the exact reviewed source snapshot. If any chorus text changed since review or an anchor is ambiguous, reject the stale/unsafe operation and ask for a fresh review. Preserve all non-target text. No silent bulk replacement.

### 3. Folk profile visibility and actual library integration
Stage351 moves the profile selector into the main generator, but the selector must present the approved folk subprofiles as discoverable items under Türk Halk Müziği, not hide them in an unrelated panel. Keep the main genre selected independently from the subprofile.

Wire all existing relevant folk collections through the existing selector and prompt path. Retrieval should use profile + region + form + story/theme/emotion; return only a small relevant subset with meaning and usage guidance. Generic THM must not inject Alevi-Bektaşi ritual vocabulary or a named ozan profile unless selected or explicitly requested. The profile must not turn into artist-style imitation.

### 4. Existing engines only
Distribute these checks across the existing natural-language, story, cultural-fit and LYRICMIND correction paths. Do not add a fifth/sixth/seventh audit engine or a new Gemini round. Reuse existing audit context and results wherever possible.

## Required regression tests
1. Meaning fidelity: correction preserves narrator, event, motivation, chronology and emotional arc.
2. Natural Turkish: no forced rhyme, unnatural inversion, technical wording in folk lyrics, or decorative old/ritual words.
3. Context fit: a replacement is rejected when it conflicts with the surrounding stanza or song story.
4. Genre fit: modern primary genres never receive folk-only diction; traditional profiles never leak into unselected genres.
5. Folk profile routing: test every profile library and verify only relevant records reach Gemini.
6. Generic THM isolation: no automatic ritual or named-ozan terms.
7. Region/form separation: Zeybek does not imply a dialect; Bozlak does not imply an unselected named ozan; regional dialects remain geographically bounded.
8. Chorus canonical propagation: a correction proposed in chorus 1 appears as the identical replacement at the corresponding position in chorus 2 and every other exact repetition.
9. Chorus identity preservation: no independent paraphrases, alternate synonyms or stylistic variations are generated for repeated chorus instances.
10. Chorus alignment safety: genuinely different/ambiguous repetitions are flagged for human review; no guessed propagation.
11. Color/diff behavior: the canonical correction and every linked chorus occurrence are highlighted consistently; original, proposed, accepted and rejected states remain visually distinguishable.
12. Snapshot safety: stale text, duplicate ambiguous anchors and partially matched choruses cannot trigger bulk edits.
13. Regression: preserve Stage348–351 tests, existing score calibration, Stage339 two-step edit approval, Stage341 story/hook flow and Stage350 editorial-only behavior.

## Acceptance gates
- Automated tests and reproducible source/build validation pass.
- Inspect generated Gemini prompts to prove the correct compact lexical packet and complete story/section context are sent through the existing call path.
- Run matched real-generation tests across at least: generic THM, Şah Hatâyî/Alevi-Bektaşi, Karacaoğlan, Mahzuni, Veysel, Zeybek, Bozlak, modern trap and pop.
- Compare original versus corrected lyrics for meaning, naturalness, story continuity and musical fit. No claim of live Gemini quality or physical-device acceptance from unit tests alone.
- Do not merge or deploy without explicit approval.

## Known implementation gap to close
The Stage351 source already loads the profile JSON collections in `tools/lyric-language-libraries/selector.js`, and Stage288 already passes the selected profile into lexical retrieval. Stage298's shared language silos and Stage300's common retrieval architecture exist. Stage352 must verify complete runtime packaging and correct profile-to-library routing rather than creating duplicate libraries or another prompt engine.
