# Stage252 Faz 1 — QA Raporu

Tarih: 2026-12-09
Kapsam: Ad-lib placement/delivery/caution metadata yerelleştirmesi.

| Kontrol | Sonuç |
|---|---|
| Katalog envanteri | PASS: 147 placement, 171 delivery, 152 caution; 470 benzersiz ifade |
| Yeni çeviri dilimi | PASS: 3 ifade/alan × 13 locale; toplam seçilmiş kapsam 60/470 (%12,8) |
| Önceki Faz 1–6 çevirileri | PASS: korundu, tekrarlanmadı |
| Bilinmeyen/kültürel ifadeler | PASS: canonical kaynak fallback'i korundu |
| Aktif localization runtime kopyaları | PASS: 4/4 byte-identical |
| İşlevsel regresyon dosyaları | PASS: 15/15 |
| Node.js verifier alt testleri | PASS: 2/2 |
| JavaScript syntax | PASS: 5/5 |
| Node.js release/source integrity verifier | PASS |
| Stage198 Render hashleri ve ZIP CRC | PASS |
| Tek GEMINI_API_KEY kontrolü | PASS |
| APK derlemesi | NOT TESTED |
| Fiziksel Android/WebView/tablet | NOT TESTED |
| Canlı Render/Gemini uçtan uca | NOT TESTED |

Kaynak paketi: `MELODYDNA_8_1_0_STAGE252_PHASE1_SOURCE.zip`
Boyut: 10,365,724 bayt; ZIP girdisi: 1,567; CRC: PASS.
SHA-256: `3f4243d1cd6e19e7691d9c75c413138a2042544f476aa19b2b25ae176e28d546`.

Çeviriler teknik bağlam gözetilerek hazırlanmıştır; 13 hedef dil için yerel müzik uzmanı onayı iddia edilmez. 410 benzersiz metadata ifadesi hâlâ açık.


## Faz 2 ek doğrulaması

| Kontrol | Sonuç |
|---|---|
| Faz 2 yeni çeviri | PASS: 9 yeni ifade × 13 locale |
| Toplam seçilmiş metadata kapsamı | PASS: 69/470 (%14,7); 401 açık |
| 15 işlevsel regresyon dosyası | PASS |
| Node.js verifier alt testleri | PASS: 2/2 |
| Beş JavaScript syntax kontrolü | PASS |
| Node.js release/source integrity verifier | PASS |
| Stage198 Render hashleri/ZIP CRC ve tek Gemini anahtarı | PASS |
| APK, cihaz/WebView ve canlı servis | NOT TESTED |

Faz 2 runtime SHA-256: `795b600b74e402caa2d42369fdd4895f568da937d55c2789588cb23fa4489fc1`.

Kaynak paketi SHA-256: `589f608fa8149a0f1de7c3ddb05fa00505999f96a804cb2f74e4652f07f2ecf7`.


## Kullanıcı testi paketi — 2026-12-09

- Çeviri çalışması: Faz 2 sonrasında geçici durduruldu; 69/470 seçilmiş ifade, 401 açık.
- 15 senaryolu kullanıcı test kılavuzu: CREATED.
- Gerçek kullanıcı sonuçları: PENDING.
- APK/cihaz/WebView/tablet/canlı servis: NOT TESTED.
