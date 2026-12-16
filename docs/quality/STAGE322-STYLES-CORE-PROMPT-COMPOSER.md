# Stage322 — Styles prompt ownership

## Finding

The active Styles composer was built as a chain of 21 wrappers around `buildGeminiStylePrompt`. The deterministic `baseStyle` already contains the selected primary profile, production traits, technique, fusion label, BPM, language, vocal roles, vocal profile, energy, ad-libs and effects. The wrapped Gemini prompt then repeated many of those profiles and appended more overlapping policies.

A further issue was task-boundary leakage: the SmartProductionCoordinator prompt text included story, lyric language, rhyme and hook guidance, but that text was also appended to the Styles request. The integrated production prose, compatibility reports and manual audit reports added more context that did not belong in the final sound-design request.

## Stage322 design

A new `stage322-style-prompt-composer.js` loads after the legacy app script and becomes the single active Styles prompt owner.

It sends:
- the deterministic resolved Styles draft once;
- one compact primary Music DNA and hard-selection snapshot;
- only complementary information not already present in the draft (regional instrument/arrangement guidance, selected fusion details, section plan, vocal identity, selected production layers/elements, production balance and explicit exclusions).

It does not send:
- SmartProductionCoordinator's aggregate prose containing Lyrics/story rules;
- duplicate integrated-production prose;
- compatibility/audit reports or repeated manual validation instructions;
- unselected production layers.

The existing backend Style task contract still owns the output format and 1000-character limit. The existing `/api/style` request remains the only Styles generation call.

## Verification

The Stage322 test covers primary identity and hard selections, exclusion of lyric/story instructions and audit reports, selected-layer filtering, preservation of complementary production detail, Stage287 Lyrics-envelope ownership, script order and all five runtime copies.

The tests and Android Debug build must pass before this package is considered ready. Real Styles quality still requires live controlled generation tests across the supported genre profiles. No Render deployment is included.
