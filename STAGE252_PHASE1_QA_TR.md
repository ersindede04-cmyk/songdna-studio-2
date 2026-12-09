# Stage252 / 8.1.1 — Hikâye-Üretim Faz 1 QA

Tarih: 2026-12-09
Kaynak tabanı: Stage251 / 8.1.0 Ad-lib Faz 6 arşivi

## Değişiklik kapsamı

- Stage159/160 temelli kalıcı şarkı sözü doğallığı ve profesyonel kalite standardı gerçek Lyrics üretim prompt'una eklendi.
- Varsayılan üretimde çocuk şarkısı, tekerleme, reklam jingle'ı, slogan, mekanik tekrar, yapay basitleştirme ve zoraki kafiye etkisi açıkça engellendi.
- Nüanslı ve konuya özgü kelime seçimi, seçilen dilde doğal yazım, söylenebilirlik, anlatı ilerlemesi, özgün hook ve Music DNA sadakati korundu.
- Stage233 eski testi, tek kanonik naturalCommand alanı ve güncel otomatik hikâye teslim akışıyla uyumlu hâle getirildi.
- Aktif root/www/Android assets/Android assets-runtime HTML ve JS aynaları eşitlendi. Tarihsel checkpoint dosyaları değiştirilmedi.

## Test sonuçları

| Kontrol | Sonuç |
|---|---|
| Story/production/UI hedefli regresyonlar | PASS 15/15 |
| Runtime JavaScript syntax | PASS 8/8 |
| Aktif HTML/JS mirror integrity | PASS 8/8 |
| Stage233 canonical brief ve prompt standardı | PASS |
| 32-slot cycle / 8-success cooldown regresyonları | PASS |
| Stage198 Render backend | Değiştirilmedi |
| APK / Android versionCode | NOT TESTED / BLOCKED |
| Fiziksel cihaz ve WebView | NOT TESTED |
| Canlı Render/Gemini | NOT TESTED |

## Sürüm ve derleme sınırı

Hedef kaynak sürümü Stage252 / 8.1.1'dir. Mevcut Gradle yapılandırması hâlâ versionName 8.1.0 ve versionCode 96 göstermektedir. Yeni Android versionCode doğrulanmadan tahmin edilmedi; bu nedenle APK/kurulabilir release üretilmedi. applicationId değişmedi.

## Kaynak tabanı ve paket

- Girdi arşivi: MELODYDNA_8_1_0_STAGE251_ADLIB_METADATA_PHASE6_SOURCE.zip
- Girdi SHA-256: 83d3e7b2606aaadfb7f955919b574638e691a162a2b587def2e14bb2de055975
- Çıktı: MELODYDNA_8_1_1_STAGE252_STORY_QUALITY_PHASE1_SOURCE.zip
- Çıktı boyutu: 10,415,127 bayt
- Çıktı SHA-256: a25a631f6bf0e03daf5e71845afac47ea969ea07588035a3fb94ca3e5718e202
- ZIP CRC: PASS
- Paket durumu: SOURCE_ONLY

## Koruma doğrulaması

Bu faz yalnızca client-side Lyrics prompt, active HTML/JS mirrors, regression test ve build metadata kayıtlarını kapsar. Stage198 Render backend, API/auth, Render configuration, APP_ACCESS_TOKEN ve tek GEMINI_API_KEY üzerinde değişiklik yapılmadı. Canlı dağıtım yapılmadı.
