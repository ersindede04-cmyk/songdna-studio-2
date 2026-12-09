# Stage251 — Yerelleştirme ve Kaynak Erişimi Denetimi

Tarih: 2026-12-09
Çalışma dalı: `stage251-localization-audit`

## Bu oturumda doğrulanan kaynak durumu

- GitHub dalının recursive tree görünümünde `app.js`, `interface-localization.js`, `adlib-catalog.js`, `production-technique-engine.js` ve 8.1.0 birleşik kaynak ZIP'i bulunmuyor.
- Dalda mevcut olan Stage251 scriptleri, testleri, manifest/dokümantasyon ve eski 8.0.9 / versionCode 95 build workflow'u okunabildi.
- Workflow, Stage249 ZIP + Stage250 overlay üzerinden 8.0.9 / versionCode 95 oluşturuyor. Bu hat 8.1.0 / versionCode 96 için kullanılabilir veya güncel kanıt kabul edilemez.
- Bu nedenle runtime yerelleştirme değişikliği veya 8.1.0 build workflow değişikliği bu oturumda yapılmadı. Kaynak kodu görülmeden tahmini çeviri veya build yamaları uygulanmadı.

## Doğrulanmış yerelleştirme envanteri

- Ana arayüz: 14 dil (Türkçe + 13 hedef dil).
- Ana sözlük: 411 ifade / hedef dil.
- Üretim teknikleri: toplam 70 modül, 31 üretim tekniği; önceki Stage250 raporunda 31 etiket × 13 dil çevirisi yapılmış olarak kayıtlı. 8.1.0 paketinde birebir runtime/ayna doğrulaması bu oturumda yapılamadı.
- Ad-lib katalog: 40 sahne, 222 kayıt.
- Benzersiz metadata: function 155, placement 147, caution 152.
- Önceki denetimde kaynak çeviri tablosunda tam eşleşme bulunanlar sırasıyla yalnızca 2/155, 2/147 ve 1/152 idi. Bu nedenle tam anlamsal yerelleştirme açık.
- Ad-lib işlev/yerleşim/uyarı alanlarının mevcut `interfaceText()` fonksiyonuna bağlandığı, dil değişiminde listelerin yeniden kurulduğu ve seçili kayıtların ID ile korunduğu daha önce raporlanmıştı. Bu, bütün metadata'nın çevrildiği anlamına gelmez.
- Kültürel kaynaklı vokal örnekleri, özel isimler, geleneksel terimler ve kaynak ifadeler çevrilerek bozulmamalı; uyarı metinleri kültürel ve icra bağlamını korumalı.

## Bu oturumda yapılanlar

- GitHub dalı ve son commit geçmişi kontrol edildi.
- Ana proje kaydı, ERSİN çalışma standardı, Stage251 UI şartnamesi, release verifier, Stage250 overlay scripti, Stage251 release scripti, build workflow'u ve mevcut tablet/şarkı fikri regresyon testleri incelendi.
- Önceki katalog denetimi, Ad-lib yerelleştirme bağlantısı raporu, 31 teknik etiketi raporu ve 14 dil/411 ifade baseline kayıtları Library aramasından yeniden doğrulandı.
- Runtime kaynak dosyaları bu GitHub dalında bulunmadığı için bu oturumda kaynak kodu veya test sonucu değiştirilmedi; bu kayıt bir kaynak erişim/denetim güncellemesidir, runtime tamamlanması değildir.

## Sonraki işlem sırası

1. 8.1.0 / versionCode 96 kaynak ağacını güvenilir biçimde çalışma alanına bağla; dosya hashleri ve Stage198 pinleriyle doğrula.
2. Ad-lib katalogdan 155/147/152 benzersiz metni bağlamına göre grupla; çeviri belleği oluştururken kaynak ifade, özel ad ve kültürel terimleri koru.
3. İlk dil diliminde tüm 13 hedef dilin function/placement/caution eşlemelerini ekle; eksik anahtar ve kaynak dile düşen değerleri yakalayan regresyon testi oluştur.
4. Dört aktif runtime kopyasını eşitle; 222 kayıt, 40 sahne ve 155/147/152 benzersiz değer envanterini değişmez olarak test et.
5. 31 teknik etiketin 13 dildeki karşılıklarını 8.1.0 kaynak ağacında birebir doğrula; eksik varsa düzelt.
6. 8.1.0 / versionCode 96 için ayrı CI ve debug APK hattı kur; 8.0.9 workflow'unu yeni sürüm kanıtı gibi kullanma.
7. Fiziksel tablet/WebView ve canlı servis kontrollerini ayrı kanıtlarla tamamla. Stage198 canlı dağıtımına açık kullanıcı kararı olmadan dokunma.

## Koruma koşulları

Stage198 Render backend/API/render.yaml, tek `GEMINI_API_KEY` sözleşmesi, üretim motorları, katalog ID'leri, 28 şarkı dili profili, Styles/Lyrics sözleşmesi, Android applicationId ve mevcut form kontrol kimlikleri korunacak.


## 2026-12-09 — Dört kanallı denetim güncellemesi

- GitHub HEAD `d67433bef578c64a1480062f67223813f570ac82` doğrulandı.
- Library listesinde Faz 4/5/6 Ad-lib kaynakları ve 8.1.0 UI paketleri bulundu; arşivler bu oturumda açılmadı.
- Mevcut Stage251 workflow 8.0.9 / versionCode 95 içindir; 8.1.0 / versionCode 96 build kanıtı değildir.
- Sekiz workflow/doküman statik kontrolü PASS. Runtime JS syntax/regresyon testi çalıştırılmadı; runtime dosyaları GitHub dalında yok.
- ZIP bütünlük doğrulaması, APK, fiziksel cihaz/WebView ve canlı Render testi yapılmadı.
- Ayrıntılı rapor: `STAGE251_FOUR_CHANNEL_AUDIT_2026-12-09.md`.


## 2026-12-09 — Terminal doğrulayıcı ve Actions kanıtı

- Yeni salt-okunur arşiv doğrulayıcı: `scripts/verify-stage251-source-archive.py`; sentetik testler 6/6 PASS ve py_compile PASS.
- GitHub Actions run #11 başarıyla 8.0.9 / versionCode 95 APK üretti; artifact `MELODYDNA-8.0.9-STAGE251-ANDROID-DEBUG` (4,695,110 bayt). 8.1.0 / 96 için kanıt değildir.
- Faz 6 ZIP'i Library'de 10,141,767 bayt olarak listeleniyor; ayrı SHA sidecar yok. Bu oturumda arşiv açılmadı veya hash hesaplanmadı.

- Arşiv doğrulayıcı için bağımsız Python 3.11 CI workflow'u eklendi; Android build'den ayrıdır.


## Bağımsız arşiv doğrulayıcı CI

- GitHub Actions run `48373239918`: PASS — Python 3.11 compile + 6 sentetik ZIP testi.
- Run `48373305541` son kontrolde devam ediyordu.
- Gerçek Stage251 ZIP bütünlük kontrolü henüz yapılmadı.


## 2026-12-09 — CI son durum düzeltmesi

- En son commit'e ait doğrulayıcı workflow run `48373305541` tamamlandı: SUCCESS. Python 3.11 compile ve 6 sentetik ZIP güvenlik testi PASS.
- Önceki run `48373239918` de SUCCESS. Her iki çalışma da gerçek Library ZIP'lerine dokunmadı.
- Doğrulanmış dal başı (bu kayıt öncesi): `c55bab2a21fad3026368d6167db872ab766bdf55`.


## 2026-12-09 — Ad-lib metadata kapsam sayısı tutarsızlığı

- Ana kayıt ve eski açık iş maddelerinde kalan metadata kapsamı yer yer **434** benzersiz ifade olarak yazılmış.
- Aynı kayıtların envanterinde ise placement **147**, delivery **171**, caution **152** olarak veriliyor; bu üç grubun aritmetik toplamı **470**.
- Ayrı bir envanterde function **155**, placement **147**, caution **152** sayıları yer alıyor. Bu iki gösterim aynı alan gruplarını tanımlamıyor ve 434 sayısını tek başına doğrulamıyor.
- Bu nedenle 434 sayısı geçici/şüpheli kabul edilecek; gerçek katalogdan benzersiz metin ID'leri ve alan türleri çıkarılıp tekrar sayılmadan kapsam kapatılmayacak. Function etiketlerinin tamamlanmış olduğu da kaynak paketindeki gerçek eşlemeler görülmeden kesinleştirilmeyecek.
- Kabul ölçütü: function, placement/delivery ve caution ayrı ayrı benzersiz ID + kaynak metin bazında sayılacak; alanlar arası aynı metin tekrarları ayrıca raporlanacak. Toplam benzersiz ifade ve çevrilmemiş ifade sayısı bu sayımdan türetilecek.
- Bu kayıt yalnızca QA kapsamındaki sayım tutarsızlığını görünür kılar. Library ZIP'i açılamadığı için kaynak katalog yeniden sayılmadı; runtime kodu/testi değiştirilmedi.


## 2026-12-09 — Ad-lib sayım şemasının kaynak testle netleştirilmesi

- Library'deki test-stage250-catalog-inventory.js dosyası yeniden incelendi. Test, 40 sahne ve 222 kayıt üzerinde yalnızca function, placement, caution alanlarını sayıyor; beklenen benzersiz metin sayıları sırasıyla 155, 147 ve 152.
- Bu testte delivery alanı bulunmuyor. Dolayısıyla eski kayıtlardaki placement 147 + delivery 171 + caution 152 = 470 hesabı, bu testin doğruladığı şemayla aynı şey değil ve Stage251 hedef kapsamı olarak kullanılamaz.
- 434 sayısı da bu testten türetilemiyor. Alanlar arası aynı metinlerin tekilleştirilmiş toplamı ancak gerçek katalog kaynak dosyası üzerinden hesaplanabilir.
- Mevcut sağlam referans: 40 sahne / 222 kayıt / function 155 / placement 147 / caution 152. Önceki çeviri kaynağı eşleşme denetimi: 2 / 155, 2 / 147, 1 / 152. Bunlar çeviri tamlığına ilişkin eski kaynak denetimi sonuçlarıdır; ZIP Phase6 içeriği henüz yeniden açılıp doğrulanmadı.
- Bu bulgu dokümantasyon/şema netleştirmesidir; runtime kaynak değişikliği veya yeni test çalıştırması değildir.


## 2026-12-09 — Node.js ZIP güvenlik denetimi

- Yeni doğrulayıcı: `scripts/verify-stage251-source-archive.js`.
- Yeni test: `tests/test-stage251-source-archive-verifier.test.js`.
- GitHub Actions run: `48384183110` — SUCCESS.
- Sonuç: 6/6 Node.js test PASS. Testler geçerli ZIP/SHA, SHA uyuşmazlığı, üst dizin geçişi, mutlak yol, yinelenen üye ve sembolik bağlantı senaryolarını kapsar.
- Denetleyici arşivi çıkarmadan SHA-256, ZIP üye güvenliği ve `unzip -t` ile CRC kontrolü yapar.
- Workflow Python yerine Node.js 22 kullanır; bu denetim hattı için Python kotası gerekmez.
- Kapsam sınırı: Sentetik test arşivleri doğrulandı. Library'deki gerçek Stage251 8.1.0/Phase6 ZIP'i bu run'da incelenmedi. Runtime kaynak testi, APK veya cihaz testi sonucu değildir.


## 2026-12-09 — Node.js Stage250 overlay yardımcı testi

- `scripts/apply-stage250-delta.js` Node.js overlay helper eklendi.
- `tests/test-stage250-delta-overlay.test.js`: 4/4 PASS.
- GitHub Actions run `48385156883`: SUCCESS; commit `c8edf8d516b6842db9de7fb7d4da324857883f4e`.
- Testler geçici sentetik klasörlerde çalıştı. Gerçek Stage249/Stage250 ZIP'i, Stage251 8.1.0 kaynak ZIP'i, APK veya Render backend'i kullanılmadı.
- Helper eski build workflow'una henüz bağlanmadı; Python tabanlı release patch/verifier adımları taşınmayı bekliyor. Bu sonuç yalnızca overlay yardımcı kodunun sentetik testidir.

## 2026-12-09 — Gerçek kaynak arşivi ve Node.js release verifier

- Üç Library arşivi Node.js ile SHA-256, ZIP merkezi dizin güvenliği, güvenli yol ve CRC kontrolünden geçirildi: PASS.
- Faz 6 gerçek kaynak paketi: 1,513 kayıt; SHA-256 83d3e7b2606aaadfb7f955919b574638e691a162a2b587def2e14bb2de055975.
- Gerçek Stage251 kaynak üzerinde Node.js release verifier: PASS; 5 build manifesti, 5 package manifesti, Android 8.1.0/96 kimliği, runtime kopyaları ve Stage198 Render pinleri doğrulandı.
- Yeni Node verifier testi: 2/2 PASS. Ayrı hedefli regresyonlar: 13/13 PASS. Runtime JS syntax: 11/11 PASS.
- Kaynak paketinde Android build workflow Python kurulumunu ve Python release verifier çağrısını kaldırdı.
- Bu kayıt runtime uygulama kodunun değiştiğini veya APK üretildiğini iddia etmez. APK, cihaz/WebView ve canlı Render/Gemini testleri yapılmadı.
- Son güncellenmiş kaynak paketi: 10.404.935 bayt; SHA-256 b3c7976530171289ebbf87cb114b2483c02af27939255e3df18183d8597379e8; ZIP CRC PASS. Test envanteri 182; hedefli testler 15/15 PASS.
