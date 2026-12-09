# MelodiDNA Stage251 — QA Raporu

Tarih: 2026-12-09
Kaynak zinciri: Stage249 + doğrulanmış Stage250 delta + Stage251 kimlik düzeltmesi
Sürüm: 8.0.9 / Android versionCode 95 / com.songdna.studio

## Kaynak zinciri
- Stage249 kaynak arşivi SHA-256: c9d50097a5ec480e5dbb9c880a53a424bae456ba39c13a3314c931e9b7784680.
- Stage250 referans arşivi SHA-256: 34436649ac38118281b13d0139b22db62fde8c576e47be205896a7838120a4f1.
- Stage250 arşivinden Stage249 üzerine 49 eklenmiş/değişmiş dosya birebir taşındı; Stage249 dosyası silinmedi.
- Stage250 testleri yeniden çalıştırılmadı; tarihsel Stage250 CI kanıtları korunuyor.

## Stage251 değişikliği
Hakkında panelindeki eski 8.0.2 · Aşama 243 sabit metni kaldırıldı. Türkçe arayüzde 8.0.9 · Aşama 251, İngilizce arayüzde 8.0.9 · Stage 251 gösterilir. Sürüm etiketleri genel metin çevirisinden ve MutationObserver yeniden yazımından hariç tutulur. Stage250'nin 155 Ad-lib function English fallback envanteri korunmuştur.

## Test sonuçları
| Kontrol | Sonuç |
|---|---|
| Stage250 delta overlay | PASS, 49 dosya; silinen dosya yok |
| Stage251 About sürüm/aşama regresyonu | PASS |
| Dört HTML runtime kopyası | PASS, byte-identical |
| Dört localization runtime kopyası | PASS, byte-identical |
| Eski Aşama 243 / 8.0.2 metninin kaldırılması | PASS |
| Stage250 Ad-lib English fallback envanteri | PASS, 155 |
| Android kimliği | PASS, com.songdna.studio / 95 / 8.0.9 |
| app.js ve interface-localization.js sözdizimi | PASS |
| Stage198 Render arşivi/backend/package/render.yaml SHA-256 | PASS |
| Stage198 ZIP CRC ve tek Gemini anahtarı | PASS |
| Android Debug APK | Güncel Stage251 CI bekleniyor |
| Fiziksel cihaz | Test edilmedi |
| Canlı Render/Gemini E2E | Test edilmedi; dağıtım yapılmadı |
