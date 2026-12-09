# MelodiDNA Stage251 — QA Raporu

Tarih: 2026-12-09
Kaynak: Stage249 / MELODYDNA_8_0_8_STAGE249_FINAL_SOURCE.zip
Sürüm: 8.0.9 / Android versionCode 95 / com.songdna.studio

## Doğrulanan değişiklik
Hakkında panelindeki eski 8.0.2 · Aşama 243 sabit metni kaldırıldı. Sürüm satırı, belge başlığı ve alt bilgi arayüz diline göre güncelleniyor:
- Türkçe: 8.0.9 · Aşama 251
- İngilizce: 8.0.9 · Stage 251

Mevcut interface-localization.js akışı kullanıldı; paralel çeviri sistemi kurulmadı.

## Test sonuçları
| Kontrol | Sonuç |
|---|---|
| Stage251 About sürüm/aşama regresyonu | PASS |
| Dört HTML runtime kopyası | PASS, byte-identical |
| Dört localization runtime kopyası | PASS, byte-identical |
| Eski Aşama 243 / 8.0.2 metninin kaldırılması | PASS |
| Android applicationId / versionCode / versionName | PASS, com.songdna.studio / 95 / 8.0.9 |
| app.js ve interface-localization.js sözdizimi | PASS |
| Stage198 Render arşivi ve backend/package/render.yaml SHA-256 | PASS |
| Stage198 ZIP CRC | PASS |
| İkinci Gemini anahtarı | Yok, PASS |
| Android Debug APK | GitHub Actions bekleniyor |
| Fiziksel cihaz | Test edilmedi |
| Canlı Render/Gemini E2E | Test edilmedi; dağıtım yapılmadı |

Stage250 testleri bu Stage251 değişikliği için tekrar çalıştırılmadı.
