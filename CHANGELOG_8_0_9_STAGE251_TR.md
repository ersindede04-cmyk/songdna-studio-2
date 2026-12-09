# MelodiDNA 8.0.9 — Stage251

## Kaynak ve kapsam
- Temel kaynak: doğrulanmış Stage249 arşivi.
- Stage250'de tamamlanan kaynak değişiklikleri, Stage250 arşivinden 49 eklenmiş/değişmiş dosya olarak Stage249 tabanına bayt düzeyinde taşındı. Stage249'dan dosya silinmedi.
- Stage250'nin sekmeli çalışma alanı, 14 dil çevirileri, üretim tekniği yerelleştirmesi, Ad-lib fallback bağlantısı ve mevcut uygulama özellikleri korundu.
- Stage250 testleri yeniden çalıştırılmadı; Stage250 CI kanıtları tarihsel olarak korunuyor.

## Stage251 düzeltmesi
- Hakkında alanındaki eski 8.0.2 · Aşama 243 metni kaldırıldı.
- Türkçe arayüz: 8.0.9 · Aşama 251. İngilizce arayüz: 8.0.9 · Stage 251.
- Belge başlığı, footer ve Hakkında sürüm satırı aynı kimliği kullanır; sürüm etiketleri genel çeviri gözlemcisinden hariç tutulur.
- Android kimliği: com.songdna.studio / versionCode 95 / versionName 8.0.9.
- Dört aktif HTML ve dört localization runtime kopyası eşitlendi.
- Stage198 Render arşivi, backend, render.yaml, API/auth sözleşmesi, ortam değişkenleri ve tek GEMINI_API_KEY değiştirilmedi.

## Stage251 doğrulama
- Stage250 delta overlay: 49 dosya Stage249 tabanına taşındı; silinen dosya yok.
- Stage251 About kimlik regresyonu ve release verifier: PASS.
- app.js ve interface-localization.js sözdizimi: PASS.
- Stage198 Render SHA-256 pinleri ve ZIP CRC: PASS.
- Android Debug APK: GitHub Actions run 48233709944 SUCCESS.
- APK kimliği: com.songdna.studio / versionCode 95 / versionName 8.0.9.
- APK SHA-256: 5b44436067f60c36d5a64e4440e2c1838614531b430bb7f0bc6bd77e3f382a3b.
- Fiziksel cihaz ve canlı Render testi yapılmadı.
