# Stage254 — Kaynak ZIP ve Runtime Teknik Denetimi

Tarih: 2026-12-10
Dal: `stage254-development`
Durum: P0 kaynak erişimi ve ilk runtime incelemesi tamamlandı; Stage254 runtime değişikliği henüz yapılmadı.

## 1. Arşiv bütünlüğü

Kullanıcının yüklediği gerçek SOURCE_ONLY ZIP, çalışma alanında doğrudan açıldı.

| Kontrol | Sonuç |
|---|---|
| Dosya | `MELODYDNA_8_1_1_STAGE252_STORY_FIDELITY_PHASE3_SOURCE.zip` |
| Boyut | 10.454.487 bayt |
| SHA-256 | `58b637f606e7638bfa9e1efce8a04aeb5260f261abce0c550b237e1e469439d9` |
| Beklenen SHA-256 ile eşleşme | PASS |
| ZIP girdisi | 1.571 |
| Dosya / klasör | 1.526 / 45 |
| Açılmış toplam dosya boyutu | 26.523.586 bayt |
| CRC bütünlük testi | PASS |
| Güvenli yol denetimi | PASS; mutlak yol, `..` geçişi veya symlink bulunmadı |

Arşiv `/mnt/data/stage252_phase3_source` konumuna güvenli şekilde açıldı. Manifestin `changed_files` listesindeki 17 dosyanın tamamı SHA-256 ile eşleşti (17/17 PASS). Manifestte `protected_unchanged` olarak listelenen dört kritik dosya da beklenen hash değerleriyle eşleşti (4/4 PASS).

## 2. Runtime aynaları ve yükleme sırası

- `app.js`: root, `www`, Android `assets`, Android `assets/www` ve `assets-runtime/www` olmak üzere 5 kopya birebir aynı.
- `lyrics-coherence-engine.js`: root, `www`, Android `assets` ve Android `assets/www` olmak üzere 4 kopya birebir aynı.
- `story-dna-engine.js`, `story-diversity-engine.js` ve `original-story-memory-engine.js`: her biri mevcut beş kopyasında birebir aynı.
- Dört ana HTML kopyasının script sırası eşleşiyor. `lyrics-coherence-engine.js`, Story DNA/bellek modüllerinden ve `app.js` dosyasından önce yükleniyor.
- Android `MainActivity.kt`, WebView'i `file:///android_asset/www/index.html` adresinden başlatıyor. Bu nedenle etkin Android WebView kaynağı `android-wrapper/app/src/main/assets/www` dizinidir.
- `assets-runtime/www` ayrı bir staging aynasıdır. Bu dizindeki HTML yaklaşık 40 script dosyasına referans verdiği halde dizinde yalnızca 6 dosya bulunuyor. Mevcut MainActivity bu dizini yüklemiyor. Stage254 yeni modülünün etkin Android varlıklarına eklenmesi zorunlu; staging aynasının paketleme rolü ayrıca doğrulanmalı.

## 3. Mevcut hikâye üretim mimarisi

### Story Plan / seed

Otomatik üretimde `story-diversity-engine.js` 32-slot kategori/aşk döngüsünü koruyarak 96 aday kombinasyon içinden seed seçiyor. `scoreCoherence()` rol-mekân, rol-olay, mekân-olay, olay-çatışma, çatışma-dönüm noktası ve dönüm noktası-final ilişkilerine deterministik etiket örtüşme puanı veriyor.

`app.js` içindeki `planFromSeed()`, seed'i `approvedStoryPlan` alanına dönüştürüyor: tema, konu, mekân, atmosfer, karakter/roller, ana olay, çatışma, duygu yayı, anlatı biçimi, dönüm noktası, final ve özet. Bu nesne ayrıntılı düzyazı hikâyesi değil, yapılandırılmış hikâye taslağıdır. Stage254 Story Plan denetimi bunu tam metin öykü gibi değerlendirmemeli; mevcut olmayan sahne/diyalog ayrıntılarını varsaymamalıdır.

Kullanıcının kendi hikâye isteği otomatik seed ile ezilmiyor. Kullanıcı yalnızca kısa bir brief verdiyse sistem, eksik plan ayrıntılarını kendisi uydurup kaynak hikâye puanı üretmemeli; kaynak yeterliliği ayrı belirtilmeli.

### Lyrics ve sadakat

- `lyrics-coherence-engine.js` 1.8-stage252-story-fidelity sürümünde.
- Stage252 sadakat denetimi ana olay, karakter/roller, çatışma, dönüm noktası, final ve kronolojiyi altı ayrı başlıkta kontrol ediyor.
- Onaylı plan veya kullanıcı brief'i yetkili kaynak olarak seçiliyor. Kanıt alıntıları gerçek Lyrics satırında doğrulanıyor; anlamsal eşdeğerliğe izin veriliyor.
- 85/100 altı puan veya doğrulanmış orta/yüksek güvenli eksik/çelişki tek sınırlı onarım ve tekrar denetimi tetikliyor. Başarısız ikinci denetimde üretim teslim edilmiyor.
- LYRICMIND editoryal denetimi ayrı çalışıyor. Parser doğrulanamayan alıntıları eliyor ve altı Lyrics puanı döndürüyor: language_naturalness, meaning_story, rhyme_flow, singability, genre_fit, language_identity.
- LYRICMIND'in 9.0 kalite hedefi mevcut kodda tavsiye niteliğinde; şarkı teslimini veya 32-slot döngüsünü engellemiyor. Kısa ifade düzeltmeleri en fazla üç doğrulanmış öğeyle sınırlı.

### Story DNA ve özgünlük belleği

- `story-dna-engine.js`: geleneksel/modern dallara ayrılmış, dal başına en fazla 40 plan kaydı tutan mevcut plan hafızası.
- `story-diversity-engine.js`: 32-slot döngü, 8 başarılı üretim cooldown'u, seed coherence ve motif/kalıp filtreleri.
- `original-story-memory-engine.js`: çapraz modda en fazla 120 başarılı kayıt, motif çıkarımı ve anlamsal benzerlik karşılaştırması.
- Bunlar Stage254'ün hedeflediği zengin Story DNA metadata arşivi veya Story Fusion Engine değildir. Fusion motoru mevcut kaynakta bulunmuyor.

## 4. Çağrı zinciri ve güvenli entegrasyon noktası

1. Otomatik modda seed ve `approvedStoryPlan` hazırlanıyor; kullanıcı hikâyesi modunda kullanıcının brief'i yetkili kaynak kalıyor.
2. Gemini Lyrics üretimi ve mevcut çıktı doğrulaması yapılıyor.
3. Yetkili hikâye kaynağı varsa Stage252 sadakat denetimi çalışıyor; gerekirse tek onarım ve yeniden denetim uygulanıyor.
4. Sonuç oluşturulup LYRICMIND editoryal denetimi çalıştırılıyor.
5. Ardından başarılı üretim döngüsü ve mevcut hikâye bellekleri ilerletiliyor.

Stage254 kalite puanları mevcut Stage252 sadakat kapısının yerine geçmemeli. İlk entegrasyon, Story Plan kalite denetimini ve mevcut LYRICMIND Lyrics puanlarını ayrı bir rapor sözleşmesinde birleştiren, tavsiye niteliğinde ve geri alınabilir bir katman olmalı. Kullanıcı brief'i için yeterli kaynak yoksa Story Plan puanı uydurulmamalı. Mevcut teslimat, bellek yazımı ve döngü davranışı ilk aşamada değiştirilmemeli.

## 5. Test sonuçları

### Yeniden çalıştırılan regresyonlar

| Test | Sonuç |
|---|---|
| Stage252 story coherence | PASS |
| Stage252 story fidelity | PASS |
| Stage179 story/Lyrics alignment | PASS |
| Stage234 Original Story Memory | PASS |
| Stage237 story architecture | PASS |
| Stage765 Story DNA | PASS |
| Stage768 adaptive story diversity | PASS |
| Stage223 automatic lyric repair | PASS |
| Stage233 story request/output contract | PASS |
| Stage157 user creative input fidelity | PASS |
| Stage198 story planner contract | PASS |
| Stage223 production prompt compiler | PASS |
| Stage210 LYRICMIND editorial | FAIL in isolated test harness |

12/13 ayrı hedefli test PASS. Stage210 testi, kalibrasyon motorunu yüklemeden `lyrics-coherence-engine.js` dosyasını tek başına require ediyor; bu durumda parser kalibrasyon yerine boyutların basit ortalamasını kullanarak 8.25 döndürüyor, test 7.2 bekliyor. Aynı örnek `score-calibration-engine.js` önceden yüklendiğinde 7.2 döndürüyor ve test beklentisi sağlanıyor. Bu, runtime kodu için doğrulanmış bir üretim hatası değil; test harness'in bağımlılık yükleme eksikliğidir. Stage254 testlerinde bağımlılık açıkça yüklenecek.

### JavaScript syntax

- 5 `app.js` aynası: PASS
- 4 `lyrics-coherence-engine.js` aynası: PASS
- Root Story DNA, Story Diversity ve Original Story Memory motorları: PASS
- Toplam hedefli syntax kontrolü: 12/12 PASS

### Canlı / cihaz kontrolleri

Gerçek Gemini/Render çağrısı, APK derlemesi, fiziksel Android cihaz, WebView çalışma testi ve canlı dağıtım yapılmadı. Bunlar NOT TESTED olarak kalır.

## 6. Korunan kritik dosyalar

Manifestteki beklenen hash ile birebir eşleşen dosyalar:
- `server.js`
- `render.yaml`
- `android-wrapper/app/build.gradle.kts`
- `android-wrapper/app/src/main/AndroidManifest.xml`

Stage198 Render/backend, API/auth, `APP_ACCESS_TOKEN`, tek `GEMINI_API_KEY` ve `com.songdna.studio` applicationId üzerinde değişiklik yapılmadı.

## 7. Sonraki uygulama adımı

1. Stage254 Story Quality Engine için parser/şema testlerini önce yaz.
2. Story Plan puanını yalnızca `approvedStoryPlan` gibi yapılandırılmış kaynak varsa üret; kısa kullanıcı brief'lerinde `insufficient_source` durumunu kullan.
3. Lyrics kalite puanını LYRICMIND raporundan ayrı bir Stage254 alanında sun; Story-Lyrics Fidelity puanını Stage252 raporundan ayrı tut.
4. Doğal Türkçe/anlam, motivasyon/nedensellik, mekân-zaman sürekliliği, klişe/slogan ve bölüm işlevi kusurlarını kanıt alıntılarıyla raporla.
5. İlk fazda otomatik onarım ve teslimat davranışını değiştirme. Root/www/Android etkin varlık aynalarını testlerle eşitle.
6. Story DNA metadata ve Story Fusion Engine'i kalite motoru doğrulandıktan sonra ayrı alt fazlarda geliştir.


## 8. 2026-12-10 — Stage254 Story Quality sözleşmesi ve test-first başlangıç

- Önce tests/test-stage254-story-quality-contract.js eklendi ve eksik motor nedeniyle beklenen RED sonucu alındı.
- Ardından stage254-story-quality-engine.js oluşturuldu. Modül şimdilik bağımsız sözleşme/parser katmanıdır; uygulama üretim çağrı zincirine henüz bağlanmadı.
- Parser üç alanı ayrı döndürür: storyPlan, lyrics, fidelity. Puanları tek ortalamaya indirmez; advisoryOnly: true olarak işaretler.
- Yapılandırılmış Story Plan yoksa Story Plan puanı üretmez; insufficient_source döndürür.
- Puan ve boyut değerleri 0–10 aralığına sınırlandırılır. Boş/null değerler puan gibi yorumlanmaz.
- Her bulgunun kaynak alanında birebir kanıt alıntısı bulunması zorunludur; doğrulanamayan alıntılar atılır. Severity, confidence, finding ve issue code normalize edilir.
- Prompt; doğal Türkçe/anlam, zorlanmış kafiye, karakter motivasyonu, nedensellik, mekân/zaman, klişe/slogan, bölüm işlevi ve tür uyumunu kapsar. Mecaz ve bilinçli belirsizlik otomatik hata sayılmaz.
- Yeni sözleşme testi: PASS. Test önce eksik modülle RED verdi; motor eklendikten sonra PASS oldu.
- İlgili Stage252/Stage179/Stage234/Stage237/Stage765/Stage768/Stage223/Stage233/Stage157/Stage198 regresyonlarından 13/13 PASS; Stage254 sözleşme testiyle toplam 14/14 PASS.
- JavaScript syntax: yeni motor ve yeni test PASS.
- Önceki Stage210 LYRICMIND testi ayrıca tekrarlandı ve hâlâ FAIL: kalibrasyon modülü önceden yüklenmediğinde 8.25/7.2 uyuşmazlığı; önceden yüklendiğinde bu ilk uyuşmazlık geçiyor fakat sonraki tek-boyutlu sıfır skor beklentisi null !== 0 nedeniyle FAIL oluyor. Bu legacy test/kalibrasyon sözleşmesi ayrı incelenecek; Stage254 motoru bu davranışı değiştirmedi.
- Root/www/Android runtime aynalarına henüz kopyalama yapılmadı; uygulama çağrı zinciri entegrasyonu da yapılmadı. Bu adım, sözleşme doğrulamasından sonraki ayrı iş paketidir.
