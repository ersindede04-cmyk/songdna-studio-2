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
