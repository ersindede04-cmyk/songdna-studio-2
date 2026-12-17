# Stage343 — Research-guided Turkish lexical expansion

- Release: **8.5.84 / Stage343 / Android versionCode 184**.
- Base: checksum-verified Stage341 / 8.5.82 source package, with Stage342 release identity applied before Stage343.
- Existing 16 Turkish lexical collections expand from 279 to **402 curated records (+123)**.
- The existing selector API, Stage288 prompt synthesis, five-record packet limit, current specialist/audit engines and Gemini call order remain unchanged.
- English and hybrid expressions are excluded from Turkish packets unless the user explicitly requests English, code-switching or bilingual wording; then no more than one candidate is allowed.
- No new audit engine, Gemini request, API endpoint, backend deployment, story engine, score calibration, UI redesign or Android package identity change is introduced beyond the release version increment.
- Research sources and limitations are documented in `tools/lyric-language-libraries/modern-genre-research-index.json`. Entries are contextual editorial candidates, not statistically frequency-ranked claims or copied song lyrics.
- Validation covers all 16 source collections, 13 representative genre-routing cases, traditional-register separation, explicit-only code-switching, browser runtime parity and Stage288 contract preservation.
- Live Gemini generations and physical-device installation remain separate validation steps; no claim is made that this CI run alone measures lyric quality improvement.
