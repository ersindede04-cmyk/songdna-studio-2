# Stage352 — Arabesk Rap generation preflight repair

## Finding

Stage351's active Lyrics path reaches Stage287.makeLyricsPrompt() and then the Stage288 ordered prompt composer before /api/lyrics is called. The Stage288 conditional chorus layer searched for the obsolete heading "8. FINAL LINE-BY-LINE EDITORIAL PASS:", while the current Stage321-owned editorial prompt ends with "8. FINAL CHECK:". For primary identities without a Stage285 recipe but recognized by the Stage308 melodic-delivery classifier, this mismatch threw an exception during prompt preparation. The request therefore never reached Gemini and no request-time input-token usage could be recorded.

Turkish Arabesk Rap had no dedicated Stage285 recipe, so it fell into this failing conditional path. A profile-catalog scan found the same stale-anchor failure on 14 of 79 current Music DNA profiles: Dark Rap, Turkish Emotional Pop, Turkish Arabesk Rap, Turkish Rap, Modern Arabesk, Turkish Dance Pop, Contemporary Pop, Global Pop, US Pop, UK Pop, K-Pop, J-Pop, Traditional Turkish Arabesk and Traditional Turkish Fantazi Music.

## Change

- Add a dedicated Turkish Arabesk Rap writing lens to the existing Stage288 prompt owner. It preserves contemporary conversational rap verses and expressive melodic Arabesk refrains without forced rhyme, generic bravado, stock pain language or archaic diction.
- Make the existing optional chorus-guidance insertion recognize the current Stage321 heading and older heading; if neither exists, append the optional guidance rather than abort generation.
- Route Arabesk Rap before generic Rap in the existing Stage293 lexical selector and combine the already-curated Arabesk and modern Rap libraries.
- Rebuild and synchronize the five web/Android runtime copies.
- Advance Android identity to 8.5.91 / versionCode 191.

## Preserved

No new engine, additional Gemini request, new endpoint, backend/API change, API-key input change, score gate, automatic rewrite, or production deployment. The existing Stage287 single Lyrics request and Stage351 workflow remain the owner of generation.

## Verification

- Stage352 focused tests: 5/5 pass.
- Stage351 traditional-form regression: 8/8 pass.
- Stage335–351 current CI regression selection plus Stage352: 88 pass, 1 expected skip, 0 fail.
- All 79 catalog Music DNA profiles complete Stage288 prompt preflight without an anchor exception.
- All five runtime copies of Stage288 and Stage293 are byte-identical.
- node --check passes for app.js, Stage288 and Stage293.
- Live Gemini request, request-time token measurement and physical Android-device acceptance have not been performed; those require a built APK and connected test environment.
