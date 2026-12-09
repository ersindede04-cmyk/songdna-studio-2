# Stage251 UI Simplification QA — 2026-12-09

## Scope
- Split the long Music Identity / Styles workspace into Basic Identity, Technique & Fusion, and Language, Tempo & Profile.
- Split Story / Creative Ideas into Theme & Topic, Mood & Narrative, and Additional Details.
- Reuse the Stage250 tab controller; move existing DOM nodes rather than cloning controls.
- Localize eight tab/accessibility labels across 13 non-Turkish interface locales.

## Source evidence
- Source archive: MELODYDNA_8_1_0_STAGE251_RUNTIME_LOCALIZATION_FIX_SOURCE_2.zip
- Size: 9,636,950 bytes
- SHA-256: 02875aeeb4234da8ad380b827f03b26cebedd76e72eee7e45e9518de4fadbfb0
- ZIP entries: 1,550; CRC: PASS
- Updated source archive: MELODYDNA_8_1_0_STAGE251_UI_SIMPLIFICATION_TABS_SOURCE.zip
- Updated archive size: 9,584,332 bytes
- Updated archive SHA-256: a1c94ebd0e201f87387add1a47083a45581e125297556a28c1bdb5a17b850a1b
- Updated ZIP entries: 1,552; CRC: PASS

## Tests actually run
- tests/test-stage251-ui-simplification-tabs.js: PASS
- tests/test-stage251-release-integrity.js: PASS
- tests/test-stage251-audit-recommendation-and-drawer.js: PASS
- tests/test-stage251-runtime-localization-regression.js: PASS
- tests/test-stage251-adlib-metadata-localization.js: PASS
- tests/test-stage251-adlib-ui-localization.js: PASS
- tests/test-stage251-adlib-function-native-localization.js: PASS
- tests/test-stage251-turkish-terminology.js: PASS
- tests/test-stage251-regional-locale-normalization.js: PASS
- tests/test-stage250-tabbed-workspaces.js: PASS
- tests/test-stage250-catalog-inventory.js: PASS
- tests/test-stage250-production-technique-localization.js: PASS
- tests/test-14-language-localization-infrastructure.js: PASS
- tests/test-full-localization-dictionary.js: PASS
- tests/test-english-fallback-localization.js: PASS
- tests/test-localization-runtime.js: PASS
- tests/test-stage239-interface-localization.js: PASS
- node --check app.js: PASS
- node --check interface-localization.js: PASS
- npm --prefix backend run check: PASS
- scripts/verify-stage251-release.py: PASS

## Preserved
- Android applicationId com.songdna.studio, versionName 8.1.0, versionCode 96.
- Existing production engines, catalogue IDs, form control IDs/values, Styles/Lyrics contract.
- Five active app.js copies and four active localization copies synchronized.
- Stage198 Render archive, backend/server.js, backend/package.json, render.yaml hashes and single GEMINI_API_KEY verified unchanged.

## Not tested
- Android APK build.
- Physical Android phone/tablet or real WebView rendering.
- Screen-reader behavior on a physical device.
- Live Render/Gemini request.

## Remaining
- Merge the approved single song-idea field while preserving command interpretation and story prompt semantics.
- Continue the screen/component-level 14-locale semantic audit.
- Complete the remaining 434 Ad-lib placement/delivery/caution metadata expressions.
- Continue native-language review of the 31 production-technique labels.
- Verify the historical Turkish equivalent for Extended African Dance before adding any translation.
