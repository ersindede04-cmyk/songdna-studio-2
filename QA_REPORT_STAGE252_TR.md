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


## Faz 3 — Hikâye sadakati ve Android APK doğrulaması

| Kontrol | Sonuç |
|---|---|
| Story fidelity hedefli regresyon | PASS: 8/8 |
| JavaScript syntax | PASS: 9/9 |
| Aktif runtime mirror | PASS: 9/9 |
| Kaynak ZIP SHA-256 | PASS: run logundaki 58b637f... değeri Phase3 manifestiyle eşleşti |
| Kaynak ZIP CRC | PASS |
| Android Debug APK | PASS: Actions run 48479219561 |
| Gradle / Java | PASS: Gradle 8.9 / Java 17 |
| APK kimliği | PASS: com.songdna.studio / 8.1.1 / versionCode 97 |
| APK SHA-256 | PASS: f074ed638d691b41e1a848cf7392ef814904272a548ff3a0d5df654381a920e7 |
| APK içi Phase3 motor işareti | PASS: 1.8-stage252-story-fidelity |
| APK içi root/www runtime aynaları | PASS: app.js ve lyrics-coherence-engine.js byte-identical |
| Artifact ZIP bütünlüğü | PASS: unzip -t |
| Fiziksel Android / WebView / tablet | NOT TESTED |
| Gerçek Gemini/Render uçtan uca | NOT TESTED |

GitHub Actions run: `48479219561`; artifact ID: `16369506979`; artifact ZIP SHA-256: `1930b78bc2e11792c0c3268355b160d5055deb0ec8f451288c8e8987df5d4fb7`.

APK: 4,906,654 bayt. APK SHA-256, artifact içindeki SHA256SUMS.txt ile ve indirilen dosyanın yerel hash'iyle eşleşti.

**Sınırlama:** Build workflow kaynak ZIP SHA-256 değerini logladı ancak beklenen hash ile karşılaştırmadı; bu nedenle QA'daki kaynak hash PASS, manifest/log eşitliği kontrolüdür, workflow içi zorunlu pin doğrulaması değildir. Stage252 dalındaki ayrı APK workflow'u hâlâ Phase2 kaynağını kullanıyor ve düzeltilmelidir.
