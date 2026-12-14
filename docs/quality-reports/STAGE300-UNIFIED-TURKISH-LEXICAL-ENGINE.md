# Stage300 — Unified Turkish Genre Lexical Engine

## Implementation
The existing Stage288 prompt builder already calls the Stage293 global selector through the stable API `retrieveLexicalPacket({ musicDNA, requestText, region, tradition, limit })`. Stage300 preserves that API and replaces the data-only Stage293 browser bundle with a unified retrieval runtime. No second Gemini request is added.

## Collections
The selector now loads 16 source collections:
- 3 original Stage293 traditional collections
- 4 Stage298 Turkish language silos
- 9 Stage299 modern genre lexicons

Total: 279 records (56 + 115 + 108).

## Routing
Primary Music DNA routes to Pop, Hip-hop/Rap, Modern Trap/Drill, Emotional Trap/Melodic Rap, Rock, Dance Pop, House, Afro House, Electronic, Folk, TSM, Arabesk or Fantezi. A common living-Turkish-language collection is available across genre families. Traditional/ritual terms are filtered from modern packets.

## Selection safeguards
- Deterministic theme/emotion-aware retrieval; theme detection now reads labels from all 16 collections, not just the initial fixed emotion list. Stage288 requests at most five records.
- Expressions are optional candidates, not mandatory tokens.
- Natural Turkish and meaning take priority over rhyme.
- English/hybrid expressions are capped at one candidate per packet and remain optional.
- No fabricated slang, invented dialect, ritual imitation, copied lyrics or living-artist imitation.
- Primary Music DNA controls routing; secondary style tags do not redirect the vocabulary family.

## Build
`scripts/build-stage293-lexical-runtime.py` regenerates the existing `stage293-lyric-language-libraries.js` browser bundle from all 16 JSON collections and the selector source. The existing Stage288 integration point and script path remain unchanged.

## Validation status
Regression tests have been added for collection integrity, primary-DNA routing, cross-genre contamination, English cap, browser runtime compatibility and Stage288 API compatibility. They are authored but not yet executed in the project Node/Android build environment. No claim is made yet about real Gemini lyric quality or an 8+ rating.

## Protected scope
No Render backend change, Android applicationId change (`com.songdna.studio`), UI change, scoring change, story-engine change or APK build is included. Render Stage252 remains the sole approved backend reference.
