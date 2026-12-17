# Stage345 — Contextual Turkish inflection repair

## Base and scope
- Reference release: MelodiDNA 8.5.84 / Stage343 / Android versionCode 184.
- Development branch starts from the Stage342 release-identity baseline, which already contains the Stage343 402-record lexical collections and Stage344 contextual false-positive guard.
- Release target after integration: 8.5.85 / Stage345 / versionCode 185.
- Existing Stage288 lexical selector contract, five-record prompt packet, primary Music DNA routing, audit-engine ownership/order and Gemini call count remain unchanged.

## Confirmed regression
Stage344 correctly removed incidental single-token overlap, but also removed the earlier controlled Turkish inflection match. This could prevent a curated expression such as hicran from being retrieved when the brief uses hicranı.

## Repair
- Restore only exact lexical-expression matching with a bounded list of common Turkish suffixes.
- Restrict suffix matching to meaningful roots of at least five characters.
- Exclude generic roots such as kendi, gece, yol and söz.
- Keep the already-required genre routing and topic/theme matching; do not add a generic similarity score.
- Preserve optional usage guidance: lexical candidates never become mandatory lyric tokens.

## Regression coverage
- hicranı retrieves the curated hicran candidate in Turkish Classical Art Music.
- vuslatı retrieves the curated vuslat candidate.
- Generic word overlap does not create suggestions.
- Unrelated inflected subjects such as neutron-star physics return no lexical candidates.
- Existing 402-record, genre-routing, modern-vs-classical separation and runtime mirror tests remain in force.

## Explicitly unchanged
No new audit engine, extra Gemini call, backend/Render change, scoring layer, automatic full-song rewrite or UI redesign. This is a narrow selector-quality repair, not evidence by itself of higher live Gemini lyric quality. Live matched song tests and Android installation remain separate release checks.
