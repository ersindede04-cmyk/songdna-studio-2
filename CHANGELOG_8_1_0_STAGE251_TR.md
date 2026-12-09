# MelodiDNA 8.1.0 — Stage251 UI Simplification Update

## Added
- Task-focused tabs for the long Music Identity / Styles workspace.
- Task-focused tabs for Story / Creative Ideas.
- Eight tab/accessibility labels localized across 13 non-Turkish interface locales.
- Regression coverage for tab grouping, original controls, localization, keyboard and ARIA contracts.

## Preserved
- Existing form controls, IDs, values and event listeners.
- Stage250 Traditional Production, Vocal DNA and Intro DNA tab workspaces.
- Existing production engines, catalogue identities and Styles/Lyrics contract.
- Stage198 Render backend, API/authentication contract and single GEMINI_API_KEY.

## Validation
- 17 targeted Stage251/Stage250/localization JavaScript tests: PASS.
- Backend package syntax check: PASS.
- Stage251 release verifier: PASS.
- APK, physical device/WebView and live Render/Gemini tests were not run.


## Tek Şarkı fikri alanı ve tablet düzeni

- Doğal komut ve kullanıcı hikâye brief'i tek **Şarkı fikrini anlat** alanında birleştirildi.
- Alan boşsa otomatik hikâye üretimi, doluysa kullanıcı brief'inin anlatı önceliği korunur.
- Hazır komut şablonları ve isteği müzik seçimlerine uygulama düğmesi korundu.
- Yeni metinler 13 hedef arayüz diline eklendi.
- 760–1179 px tablet aralığı tek aktif içerik alanı ve sol gezinme rayı ile normalize edildi; yatay 10–11 inç aralığında iki sütunlu üretim düzeni kullanılır.
- Headless Chromium viewport kontrolleri 800×1100, 900×1200, 1024×1366 ve 1024×768 boyutlarında yatay taşma olmadığını doğruladı.
- Fiziksel tablet/Android WebView, APK ve canlı Render/Gemini testi yapılmadı.

## Node.js doğrulama hattı
- Stage251 release verifier, gerçek 8.1.0/96 kaynak ağacında bağımlılıksız Node.js'e taşındı.
- Stage251 Android CI akışından Python kurulumu ve Python verifier çağrısı kaldırıldı.
- Yeni Node verifier testi 2/2 PASS; Stage198 Render hash/CRC kontrolleri korundu.