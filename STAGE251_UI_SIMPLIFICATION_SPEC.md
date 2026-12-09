# MelodiDNA Stage251 — Arayüz Sadeleştirme ve Sekmeli Düzen Uygulama Standardı

**Durum:** İlk runtime sadeleştirme dilimleri uygulandı ve hedefli/browser viewport kontrolleri geçti; fiziksel tablet/WebView doğrulaması açık.
**Tarih:** 2026-12-09
**İlgili standart:** ERSIN_KALITE_VE_CALISMA_STANDARDI.md

## Amaç

Üretim ekranında gereksiz uzun dikey kaydırmayı azaltmak; aynı işleve hizmet eden alanları birleştirmek; uzun ayar kümelerini anlaşılır sekmelere bölmek; mobil, tablet ve masaüstünde seçili değerleri kaybetmeden hızlı kullanım sağlamak.

## Tasarım ilkeleri

1. **Önce sadeleştir, sonra sekmele:** Aynı soruyu veya aynı üretim parametresini isteyen yinelenen alanlar kaldırılmadan yalnızca farklı sekmelere taşınarak saklanamaz.
2. **Anlamlı gruplama:** Sekmeler görev/amaç temelli olmalı. Birbirinden bağımsız ana çalışma alanları üst düzey sekmelerde; aynı çalışma alanının alt ayarları alt sekmelerde veya gerektiğinde akordeonda gruplanmalı.
3. **Sekme sayısını sınırlı tut:** Bir seviyede mümkün olduğunca 3–5 anlaşılır sekme hedeflenmeli. Çok sayıda sekme gerekiyorsa konu grupları oluşturulmalı; iç içe sekme/akordeon yığını üretilmemeli.
4. **Gereksiz kaydırmayı azalt:** Uzun ve seyrek kullanılan ayrıntılar ayrı sekme/katlanabilir gelişmiş alanlara alınmalı. Sık kullanılan temel ayarlar ilk görünümde kalmalı.
5. **Değerleri koru:** Sekme değişimi input değerlerini, seçili seçenekleri, açık kullanıcı metinlerini, katalog seçimlerini veya üretim promptu bağlantılarını sıfırlamamalı.
6. **DOM ve durum güvenliği:** Sekme değişiminde içerik mümkünse DOM'dan silinip yeniden oluşturulmamalı. Gizleme yöntemi form durumunu korumalı; odak ve ekran okuyucu davranışı doğru olmalı.
7. **Üretim akışı görünür:** Ana üretim/oluşturma eylemi sekme değişimlerinde kaybolmamalı. Dar ekranda sabit alt eylem kullanılacaksa klavye, ekran alanı ve safe-area davranışı kontrol edilmeli.
8. **Hamburger menüsü yardımcı gezinme olmalı:** Ana menüde zaten bulunan özellikler hamburgerde tekrar edilmemeli. Ana çalışma alanlarının tek ve tutarlı erişim noktası olmalı.
9. **Akordeon ölçülü kullanılmalı:** Akordeon yalnızca aynı sekmedeki ikincil/seyrek ayarları gruplamak için kullanılmalı. Ana iş akışını iç içe açılır panellere bölmemeli.
10. **14 dil:** Sekme başlıkları, yardımcı metinler, erişilebilir adlar, durum metinleri ve mobil kısa etiketler 14 arayüz dilinde çevrilmeli. DNA, Music DNA, Vocal DNA, Intro DNA yazımları korunmalı.

## Mevcut Stage250 düzeniyle uyum

Stage250 manifestinde aşağıdaki çalışma alanı sekmeleri kayıtlıdır ve korunmalıdır:

- **Geleneksel Üretim:** Bölge & Gelenek / Enstrümanlar / Vokal & Yerel İfade
- **Vokal DNA:** Ana Vokal / Ad-lib Kataloğu / Kişisel İmza
- **Intro DNA:** Intro Kimliği / Bölge & Vokal / Süre & Koruma

Bu mevcut sekmelerin üzerine aynı içerikleri tekrar eden yeni sekmeler eklenmemeli. Sadeleştirme, bu çalışma alanlarının dışındaki uzun üretim formu ve gereksiz yinelenen alanların gerçek DOM/JS bağlantıları incelendikten sonra yapılmalı.

## Aday ana bilgi mimarisi

Gerçek kaynak DOM'u incelendikten sonra mevcut kontrolleri kaybetmeden aşağıdaki görev odaklı gruplama değerlendirilecek:

1. **Şarkı Fikri:** Tek kanonik fikir/hikâye metin alanı. Etiket: Şarkı fikrini anlat. Yardımcı metin ve örnek yer tutucu ana proje kaydındaki onaylı metinleri ve 14 dil karşılıklarını kullanmalı.
2. **Müzik Kimliği:** Tür/alt tür, ritim, tempo, duygu, atmosfer ve müzikal karakter gibi temel seçimler; yalnızca mevcut kaynakta aynı görev grubunda bulunan kontroller.
3. **Düzenleme ve Vokal:** Düzenleme, vokal, enstrüman ve performans tercihleri; zaten Geleneksel Üretim/Vokal DNA/Intro DNA çalışma alanlarında bulunan kontroller tekrar edilmemeli.
4. **Gelişmiş Ayarlar:** Seyrek kullanılan, uzmanlık gerektiren ve ana akışta sürekli görünmesi gerekmeyen kontroller. Mevcut üretim davranışı ve prompt parametreleri korunmalı.

Bu başlıklar kaynak denetiminde mevcut kontrollerin gerçek işlevleriyle eşleştirilecek; kaynakta bulunmayan yeni ayar veya davranış uydurulmayacak. Gerekirse sekme adları daha kısa ve doğal hale getirilecek.

## Teknik kabul kriterleri

- Her kontrolün mevcut ID'si, name, değeri, event listener'ı ve üretim parametresi envanterlenmeden DOM taşınması yapılmamalı.
- Sekmeler role=tablist, role=tab, role=tabpanel, aria-selected, aria-controls, tabindex ilişkilerini doğru uygulamalı.
- Klavye gezinmesi ArrowLeft/ArrowRight, Home/End ile çalışmalı; odak ve seçili sekme tutarlı olmalı.
- Mobilde sekme şeridi taşmamalı; gerekirse yatay kaydırma, görünür odak ve dokunma hedefi kullanılmalı. Dikey sayfa kaydırmasıyla çakışmamalı.
- Sekme değiştirip geri dönme testinde metin, select, checkbox, slider ve katalog seçimleri aynı kalmalı.
- Üretim isteği/Styles/Lyrics çıktı sözleşmesi aynı kalmalı; aynı fikir iki ayrı parametre olarak prompt'a gönderilmemeli.
- Ana menü/hamburger bağlantıları tekilleştirilmeli; Geleneksel Üretim ana erişimi korunmalı.
- Root, www, Android assets root ve Android assets/www kaynak aynaları eşit olmalı.
- 14 dil için sekme etiketleri, aria-label/title ve yardımcı metinlerde eksik anahtar/fallback sızıntısı test edilmeli.
- Stage198 Render backend, API/auth sözleşmesi, Render yapılandırması ve tek GEMINI_API_KEY düzeni değişmemeli.

## Zorunlu test senaryoları

1. Her sekmede doğru panel görünür, diğer paneller erişilebilirlik ağacında uygun şekilde gizlidir.
2. Sekme değişiminde tüm form değerleri ve seçili katalog öğeleri korunur.
3. Şarkı fikri yalnızca tek kanonik alandan prompt'a aktarılır.
4. Ana menüdeki ekran bağlantıları hamburgerde yinelenmez.
5. Mobil dar ekran, tablet portre/yatay ve masaüstü taşma/odak kontrolleri.
6. 14 dilde sekme başlığı, erişilebilir etiket ve açıklama kontrolleri.
7. Mevcut Stage250 tab, üretim, katalog ve Styles/Lyrics regresyonları.
8. Dört kaynak aynası ve Stage198 Render pin doğrulaması.

## Uygulama sırası

1. Güncel 8.1.0 / versionCode 96 kaynak paketinin tam ve doğru kaynağını doğrula; checksum/CRC ve kaynak manifestini kontrol et.
2. Gerçek uzun ekranı ve kontrol/parametre eşleşmelerini kaynak üzerinden haritala.
3. Yinelenen Şarkı fikri kontrollerini tek kanonik alana birleştir.
4. En uzun dikey form alanlarını görev gruplarına ayır; mevcut Stage250 çalışma alanı sekmelerini koru.
5. Hamburger tekrarlarını ve gereksiz iç içe akordeonları düzelt.
6. 14 dil çevirilerini ve erişilebilirlik davranışlarını tamamla.
7. Hedefli testleri çalıştır; sonra kaynak aynaları, manifest, QA, changelog, release verifier ve CI doğrulamasını güncelle.

## Kaynak erişimi / dürüstlük notu

2026-12-09 denetiminde stage251-localization-audit ve stage250-yaml-manifest GitHub ağaçlarında runtime kaynakları ayrı dosyalar olarak bulunmadı. GitHub main dalında erişilebilir en yeni kaynak arşivi 8.0.9 / Stage250 ZIP'i; kullanıcıyla daha önce ilişkilendirilen 8.1.0 / versionCode 96 Phase 3 ZIP'i GitHub dalında bulunmuyor. Bu nedenle güncel 8.1.0 kaynak DOM'u görülmeden UI runtime yaması uygulanması güvenli değil.

Bu belge bir uygulama veya test sonucu değildir. Kaynak kodu değişikliği, test, APK derlemesi ya da UI davranışının doğrulandığı iddiası içermez.

## 2026-12-09 implementation update — first UI simplification slice

**Status:** Implemented in the current 8.1.0 source archive and verified with targeted tests.

- The long Music Identity / Styles area now uses three task-focused tabs: Basic Identity, Technique & Fusion, and Language, Tempo & Profile.
- The Story / Creative Ideas area now uses three tabs: Theme & Topic, Mood & Narrative, and Additional Details.
- Existing DOM controls are moved, not cloned or recreated. Existing IDs, names, values, and event handlers remain attached to the same elements.
- The Stage250 accessible tab controller is reused, preserving tablist/tab/tabpanel semantics, selected state, and ArrowLeft/ArrowRight/Home/End keyboard navigation.
- Eight visible/accessibility labels are localized in all 13 non-Turkish interface locales; Turkish source labels remain canonical.
- Regression: tests/test-stage251-ui-simplification-tabs.js PASS. Seventeen targeted Stage251/Stage250/localization JS tests PASS; backend package check PASS; Stage251 release verifier PASS.
- The updated source archive is stored in Library as MELODYDNA_8_1_0_STAGE251_UI_SIMPLIFICATION_TABS_SOURCE.zip (9,584,332 bytes; SHA-256 a1c94ebd0e201f87387add1a47083a45581e125297556a28c1bdb5a17b850a1b; 1,552 ZIP entries; CRC PASS).
- No APK, physical device/WebView, or live Render/Gemini test was performed.

Remaining: unify the approved single song-idea field without changing prompt semantics; continue the 14-locale screen-level audit; complete Ad-lib metadata and production-technique localization; verify the hamburger/accordion behavior in the current source; prepare a correct 8.1.0 CI path once the source archive is available in GitHub.


## 2026-12-09 — Tablet arayüzü için zorunlu çalışma kapsamı

Tablet desteği mobil görünümün büyütülmüş hali olarak kabul edilmeyecek; ayrı bir yerleşim hedefi ve QA kapısı olarak ele alınacaktır. Runtime kaynakları üzerinde uygulama yapılırken aşağıdaki kontroller zorunludur:

### Tablet test matrisi

- **Dikey tablet:** 7–8 inç ve 10–11 inç sınıflarında dar/orta genişlik; tek sütun ve iki sütun geçişlerinin kontrolü.
- **Yatay tablet:** 8–11 inç sınıfında geniş görünüm; ana form, yan paneller ve sekme şeritlerinin dengeli kullanımı.
- **Ara genişlikler:** Telefon ile tablet ve tablet ile masaüstü arasındaki breakpoint geçişlerinde ani sıçrama, sıkışma veya gereksiz boşluk olmaması.
- **Ekran yoğunluğu:** Uzun etiketler, Almanca gibi genişleyen çeviriler, butonlar, select alanları ve sekme başlıklarında kırpılma/üst üste binme olmaması.
- **Dokunma ve odak:** Sekmeler ve akordeon başlıkları rahat dokunulabilir; klavye/fiziksel klavye odağı görünür; yatay sekme kaydırması dikey sayfa kaydırmasını kilitlemez.
- **Form sürekliliği:** Dikey-yatay döndürme, breakpoint değişimi ve sekmeler arası geçişte textarea, select, checkbox, slider, katalog seçimleri ve açık panellerin durumu korunur.
- **Üretim eylemi:** Oluşturma/üretim eylemi tablet görünümünde erişilebilir kalır; sabit alt eylem kullanılıyorsa safe-area, klavye açılması ve içerik örtüşmesi test edilir.
- **Yoğunluk dengesi:** Geniş ekranda her kontrol gereksiz yere tam genişliğe yayılmaz; anlamlı gruplar yan yana yerleşebilir. Dar tablet genişliğinde okunabilirlik uğruna tek sütuna düşebilir.
- **Erişilebilirlik:** Tablist/tab/tabpanel ilişkileri, aria-label metinleri, görünür odak ve ekran okuyucu sırası hem portre hem yatay düzende doğrulanır.

### Tablet kabul ölçütleri

1. 7–8 inç dikey, 10–11 inç dikey ve 10–11 inç yatay görünümlerde yatay sayfa taşması bulunmamalı.
2. Kritik alanlar (şarkı fikri, temel müzik kimliği, üretim düğmesi ve seçili çalışma alanı) ilk bakışta anlaşılır olmalı.
3. Sekmelerin tamamı görünür veya açıkça kaydırılabilir olmalı; son sekmeye erişim gizli/tesadüfi olmamalı.
4. İki sütunlu yerleşimde etiket ve kontrol eşleşmeleri görsel olarak karışmamalı; dar genişlikte güvenli tek sütuna dönülmeli.
5. Portre/yatay dönüşte kullanıcı girdileri ve üretim ayarları kaybolmamalı.
6. 14 dilde uzun metinler için taşma ve kesilme kontrolü yapılmalı.
7. Gerçek tablet/WebView testi yapılmadıysa bu kapsam PASS olarak raporlanmamalı; emülatör/screenshot ve fiziksel cihaz kanıtları ayrı belirtilmeli.

Bu bölüm test kapsamını tanımlar; runtime kodunun tablet için düzeltildiği veya fiziksel cihazda doğrulandığı anlamına gelmez.


## 2026-12-09 — Runtime update: unified song idea and tablet layout

- The visible `naturalCommand` and `userStoryRequest` entry points are now one **Şarkı fikrini anlat** field. The redundant `songCreationMode` selector and second textarea are removed.
- Empty brief preserves automatic story generation; a filled brief remains the authoritative story direction. The internal `c.userStoryRequest` prompt contract remains intact.
- Prepared command templates and the command interpretation action use the same field.
- New visible copy is translated for all 13 non-Turkish interface locales.
- Tablet CSS is normalized for 760–1179 px: one navigation rail and one active content workspace; single-column portrait/narrow-tablet layout; two-column 980–1179 px landscape production layout. The primary song-idea section spans both landscape columns.
- Headless Chromium viewport checks passed at 800×1100, 900×1200, 1024×1366 and 1024×768 with no horizontal document overflow.
- Physical tablet/Android WebView, touchscreen rotation, screen reader, APK and live Render/Gemini checks remain open.
