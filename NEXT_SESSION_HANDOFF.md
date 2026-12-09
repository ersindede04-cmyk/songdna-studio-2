# NEXT_SESSION_HANDOFF — MelodiDNA Stage252

Güncelleme: 2026-12-09
Depo: `ersindede04-cmyk/songdna-studio-2`
Aktif geliştirme dalı: `stage252-development`

> Bu dosyanın devamındaki Stage251 oturum notları tarihsel kayıt olarak korunmuştur. Yeni geliştirme ve oturum devirleri Stage252 altında yürütülür.

## Son doğrulanmış GitHub noktası
- Son doğrulanan dal başı (bu kayıt öncesi): `ec99b9a3bfb7250b42daeda128c4e3c29db42b2b`
- Bu devir kaydı, ana ilerleme dosyasıyla aynı atomik Git commit'inde kaydedilir. Yeni dal başı bu commit'in SHA'sıdır; oturum açılışında GitHub dalından yeniden okunmalıdır.
- Sonraki oturumda ilk iş dal başını, bu dosyayı ve `STAGE251_MASTER_PROGRESS.md` dosyasını birlikte doğrulamaktır.

## Son kaynak / faz noktası
- Library'de listelenen en yeni Ad-lib metadata kaynak arşivi: `MELODYDNA_8_1_0_STAGE251_ADLIB_METADATA_PHASE6_SOURCE.zip`
- Boyut: 10,141,767 bayt.
- Önceki oturum notuna göre bu arşiv Faz 6 çalışma noktasıdır; Faz 6'ya ait ana kayıt/QA/manifest içeriği kaynak ZIP'ten açılarak yeniden doğrulanmalıdır.
- Faz 7 ve Faz 8 adlarıyla daha yeni kaynak arşivleri güncel Library liste görünümünde bulunamadı. Faz 8 tamamlandı varsayılmamalıdır.
- GitHub dal ağacında 8.1.0 runtime kaynak ZIP'i bulunmuyor. Dalda yer alan mevcut Stage251 Android workflow'u 8.0.9 / versionCode 95 içindir; 8.1.0 / versionCode 96 için build kanıtı değildir.

## Şimdi yapılacak ilk iş
1. Veri analizi erişimi yeniden kullanılabilir olduğunda Faz 6 ZIP'ini aç; ZIP CRC, SHA-256, güvenli yol denetimi ve manifest kimliğini doğrula.
2. Arşiv içindeki `STAGE251_MASTER_PROGRESS.md`, QA raporu, manifest ve changelog'u oku. Bu GitHub handoff kaydıyla karşılaştır.
3. Son tamamlanan fazı ve sıradaki açık fazı kanıta göre belirle. Faz 1–6 işlerini tekrar etme.
4. Sıradaki Ad-lib metadata diliminde kaynak metin, kültürel bağlam ve özel adları koruyarak ilerle. Envanter: 155 function, 147 placement, 152 caution; katalog: 40 sahne, 222 kayıt.
5. Her değişiklikten sonra hedefli testleri çalıştır; 14 dil runtime, aktif kopya eşitliği, tablet düzeni ve Stage198 Render pinlerini koru.
6. Faz tamamlanınca kaynak paketi + master progress + QA + manifest + changelog + bu handoff dosyasını tek faz commit'iyle GitHub'a kaydet ve yeni dal başını yeniden doğrula.

## Tekrar yapılmaması gerekenler
- Faz 6'da tamamlanmış çevirileri tekrar üretme.
- Eski 8.0.9 / versionCode 95 workflow'unu 8.1.0 build kanıtı sayma.
- Kaynak kodu görülmeden runtime'a tahmini yama uygulama.
- Çalıştırılmamış APK, fiziksel cihaz, WebView veya canlı Render testini PASS olarak raporlama.

## Korunacaklar
- Stage198 Render backend, API/auth sözleşmesi, yapılandırma ve tek `GEMINI_API_KEY` düzeni.
- Android `applicationId: com.songdna.studio`.
- Üretim motorları, katalog kimlikleri, 28 şarkı dili profili, Styles/Lyrics sözleşmesi ve mevcut form kontrol ID/değerleri.
- 14 arayüz dili, mevcut sekmeli çalışma alanları ve telefon/tablet düzeni.
- ERSİN kalite ve çalışma standardı; küçük teknik kararlarda gereksiz onay istememe, ciddi mimari/güvenlik/veri değişikliklerinde onay alma.

## Kesinti sonrası kayıt kuralı
Her faz ayrı commit; her oturum sonunda bu dosya güncel. Commit SHA ve dal başı doğrulanmadan faz tamamlanmış sayılmaz.


## Arayüz için sıradaki işler
- Öncelik kuyruğu: `STAGE251_UI_NEXT_WORK_QUEUE.md`.
- Önce UI kaynak ZIP bütünlüğü ve iç master/QA/manifest/changelog doğrulanacak; ardından kaynak kopyaları ve mevcut UI regresyonları kontrol edilecek.
- Daha önce raporlanmış sekme sadeleştirmesi, tek Şarkı fikri alanı ve tablet CSS değişiklikleri yeniden uygulanmayacak.
- Sonraki işler sırasıyla tablet/WebView, erişilebilirlik/form sürekliliği, 14 dil ekran seviyesi denetimi, uzun form bilgi mimarisi ve görsel regresyondur.
- Fiziksel tablet/WebView ve ekran okuyucu testleri yapılmadan PASS denmeyecek.
- Bu oturumda yalnızca iş kuyruğu ve kayıtlar hazırlandı; runtime kodu değiştirilmedi ve yeni UI testi çalıştırılmadı.


## 2026-12-09 — Arayüz devam oturumu doğrulaması

- Dal başı, çalışma öncesinde GitHub üzerinden yeniden doğrulandı: `ec99b9a3bfb7250b42daeda128c4e3c29db42b2b`.
- Güncel birleşik fikir/tablet kaynak paketi Library'de mevcut: `MELODYDNA_8_1_0_STAGE251_UNIFIED_IDEA_TABLET_SOURCE.zip`, 10,104,080 bayt.
- Sidecar ve önceki SHA-256 doğrulama kaydı: `bd470958a6e1d74a52ad3b6e47e464c5e4118a425023a3b6915f1c2918eb85a9`; önceki oturumda ZIP CRC PASS olarak kaydedilmiş. Bu oturumda arşiv yeniden açılmadı ve iç kaynaklar incelenemedi.
- GitHub dal ağacında 8.1.0 runtime dosyaları (`app.js`, `interface-localization.js` vb.) bulunmuyor. Dolayısıyla bu oturumda gerçek UI koduna güvenli bir yama uygulanamadı; test/cihaz sonucu veya runtime commit'i üretilmedi.
- Kritik build bulgusu: `.github/workflows/build-stage251.yml` başlığında Stage251 yazsa da Stage249 ZIP + Stage250 overlay kullanıyor; APK kimliğini 8.0.9 / versionCode 95 olarak doğruluyor. Bu workflow 8.1.0 / versionCode 96 kaynağını derlemez ve 8.1.0 kanıtı olarak kullanılamaz.
- UI-01 kaynak tabanı doğrulaması tamamlanmadan UI-02..UI-06 runtime düzeltmelerine geçilmemeli. Önce 8.1.0 arşivi açılmalı, iç master/QA/manifest/changelog ve dört aktif kaynak kopyası doğrulanmalı.
- Daha önce doğrulanmış tek fikir alanı, sekmeler ve tablet CSS değişiklikleri tekrar uygulanmayacak. Sonraki UI adımları: tablet/WebView davranışı, sekme erişilebilirliği/form sürekliliği, 14 dil ekran seviyesi, uzun form bilgi mimarisi ve görsel regresyon.


## 2026-12-09 — Dört kanallı devam oturumu

- Son doğrulanmış başlangıç HEAD: `d67433bef578c64a1480062f67223813f570ac82`.
- Library'de Faz 4, Faz 5 ve Faz 6 Ad-lib kaynak arşivleri mevcut; en güncel Faz 6 ZIP 10,141,767 bayt. UI 8.1.0 kaynak paketleri de Library'de listeleniyor.
- 8.1.0 runtime kaynakları GitHub dalında bulunmuyor. Eski workflow 8.0.9 / versionCode 95 üretir; 8.1.0 / 96 hattı değildir.
- Sekiz doküman/workflow statik kontrolü PASS; runtime JS testi, ZIP açma, hash/CRC, APK ve fiziksel cihaz testi yapılmadı.
- Veri analizi sınırı dolanılmadı; terminal üzerinden ZIP çıkarımı yapılmadı.
- Stage198 Render ve tek Gemini anahtarı düzenine müdahale edilmedi.
- Ayrıntı: `STAGE251_FOUR_CHANNEL_AUDIT_2026-12-09.md`.
- Sonraki ilk görev: Faz 6 arşivini izin verilen veri analizi erişimiyle doğrula, iç QA/master/handoff kaydına göre Faz 7 kapsamını belirle.


## 2026-12-09 — Devam oturumu: terminal aracı ve CI doğrulaması

- Dal başlangıcı: `40c9942379cacf73c73904c0c97d6535f3b2717b`.
- Terminal: Node 22.16.0, Python 3.13.5, Git 2.47.3, unzip 6.00.
- Arşiv açmadan kullanılacak salt-okunur doğrulayıcı eklendi: `scripts/verify-stage251-source-archive.py`; sentetik test: `tests/test_stage251_source_archive_verifier.py`.
- Sentetik ZIP testleri 6/6 PASS; py_compile PASS. Gerçek proje ZIP'i test edilmedi/açılmadı.
- GitHub Actions run #11 başarılı; yalnızca 8.0.9 / versionCode 95 APK. Artifact `MELODYDNA-8.0.9-STAGE251-ANDROID-DEBUG` (4,695,110 bayt).
- Library'de Faz 4/5/6 ve Audit Menu Fix / Runtime Localization Fix kaynak adayları var. Faz 6 ZIP'i 10,141,767 bayt; sidecar SHA dosyası listede yok.
- Sonraki ilk iş: erişim yeniden kullanılabilir olduğunda Faz 6 ZIP'i doğrulayıcıyla salt-okunur kontrol et, sonra iç manifest/QA/master kayıtlarını incele. Önceki fazları yeniden yapma.

- Bağımsız doğrulayıcı CI: `.github/workflows/stage251-source-audit.yml`; sentetik arşiv testlerini Python 3.11 ile çalıştırır, Android APK iş akışından ayrıdır.


## 2026-12-09 — Son oturum devir notu

- Son doğrulanmış başlangıç HEAD: `04cecb13a2e1616d36c50d3dfdb5053e59041c2f`; bu devir kaydı ayrı commit ile güncellenecek.
- Arşiv doğrulayıcı ve sentetik testler GitHub Actions run `48373239918` ile PASS. Python 3.11 compile ve 6 test başarılı. En son commit'e ait run `48373305541` son kontrolde sürüyordu.
- Bu CI gerçek Library ZIP'lerini kullanmıyor. Faz 6 ZIP'i açılmadı, SHA/CRC hesaplanmadı. İlk sonraki iş, veri analizi erişimi yeniden kullanılabilir olduğunda Faz 6'yı salt-okunur doğrulayıcıyla denetlemek.
- 8.0.9 / versionCode 95 APK run #11 başarılı; 8.1.0 / 96 build kanıtı değildir.
- Stage198 Render, API/auth, tek GEMINI_API_KEY, Android applicationId ve üretim motorları değiştirilmedi.


## 2026-12-09 — Oturum kapanış doğrulaması

- En son commit'e ait doğrulayıcı workflow run `48373305541` tamamlandı: SUCCESS. Python 3.11 compile ve 6 sentetik ZIP güvenlik testi PASS.
- Önceki run `48373239918` de SUCCESS. Her iki çalışma da gerçek Library ZIP'lerine dokunmadı.
- Doğrulanmış dal başı (bu kayıt öncesi): `c55bab2a21fad3026368d6167db872ab766bdf55`.


## 2026-12-09 — Stage252 geliştirme hattına geçiş ve kaynak tabanı

- Kullanıcı kararı: Bu tarihten sonraki tüm geliştirmeler Stage252 olarak yürütülecek.
- Aktif GitHub dalı: `stage252-development`.
- Stage252 ana kayıt dosyası: `STAGE252_MASTER_PROGRESS.md`.
- Stage252 başlangıç dalı, Stage251'in doğrulanmış kaynak/ilerleme tabanından ayrılmıştır. Stage251 kayıtları geçmiş olarak korunur; Stage251'de tamamlanmış işler yeniden yapılmış gibi gösterilmez.
- Kullanıcının APK oluşturmak için kullanacağı güncel kaynak paketi: `MELODYDNA_8_1_0_STAGE251_NODE_VERIFIER_UPDATE_SOURCE.zip`.
- Bu kaynak paketinin SHA-256 değeri: `b3c7976530171289ebbf87cb114b2483c02af27939255e3df18183d8597379e8`; boyutu 10,404,935 bayt; ZIP girdisi 1,561; ZIP CRC doğrulaması PASS.
- Paket Stage251/8.1.0 kaynak tabanıdır. Stage252 geliştirmesinin başlangıç kaynağı olarak kullanılabilir; ilk Stage252 kaynak değişikliğinde paket kopyası/manifesti Stage252 kimliğiyle ayrıca oluşturulmalıdır. Orijinal Stage251 ZIP değiştirilmemelidir.
- Node.js kaynak doğrulayıcısı ve ilgili testler kaynak paketine eklenmiştir. Son kayıtlı doğrulama: 15/15 hedefli test PASS, 11 runtime JS dosyasında `node --check` PASS, Stage198 Render dosya hashleri/ZIP CRC PASS.
- Bu doğrulamalar APK derlemesi, fiziksel cihaz, Android WebView veya canlı Render/Gemini uçtan uca testi değildir. APK oluşturulmuş veya cihazda çalıştırılmış gibi raporlanmayacak.
- Korunacaklar: Stage198 Render backend ve API/auth sözleşmesi, tek `GEMINI_API_KEY`, `APP_ACCESS_TOKEN` kontrolü, Android `applicationId: com.songdna.studio`, üretim motorları/katalog kimlikleri, Styles/Lyrics sözleşmesi, 14 arayüz dili, mevcut telefon/tablet davranışı ve çalışan özellikler.
- Python kotası ancak gerçekten zorunluysa kullanılacak. Öncelik Node.js, JDK/Gradle, GitHub Actions ve diğer mevcut doğrulama yollarında olacak.
- Her Stage252 fazı ayrı commit ve test kaydıyla ilerleyecek. Her oturum sonunda bu devir dosyası ve `STAGE252_MASTER_PROGRESS.md` güncellenecek; son commit SHA yeniden doğrulanacak.

### Stage252 sonraki ilk işler
1. Stage252 dalındaki mevcut master kaydı ile güncel kaynak ZIP'indeki master/manifest/QA kayıtlarını karşılaştır; Stage251 tamamlanmış işleri tekrar etme.
2. Ad-lib metadata Faz 7 kapsamını güncel katalogdan yeniden say; Faz 6'da tamamlanan ifadeleri dışarıda tut.
3. 14 dil ekran seviyesi denetimi ve 31 üretim tekniği kalite kontrolünü açık görevler olarak sürdür.
4. Android Gradle/CI hattını güncel 8.1.0 kaynak paketinden gerçekten derlenecek şekilde doğrula; Stage252 sürüm adı ve versionCode'u kaynak/build kimliği doğrulanmadan varsayma.
5. Önce otomatik UI ve build kontrolleri; ardından APK ve gerçek cihaz/WebView/tablet testleri. Her test için PASS/FAIL/BLOCKED/NOT TESTED durumunu ayrı yaz.


## 2026-12-09 — Stage252 Faz 1 oturum devri

- Son tamamlanan faz: Ad-lib metadata Faz 1.
- 9 ifade × 13 locale eklendi; seçilmiş kapsam 60/470 (%12,8), kalan 410.
- Runtime SHA-256: `d24a95cab8363fcf7be140e1b9131ec0f3780168d19456eb18e0bd7cab9882e1`.
- 15 işlevsel regresyon dosyası PASS; Node.js verifier alt testleri 2/2 PASS; beş syntax kontrolü PASS; release verifier PASS.
- Kaynak paketi: `MELODYDNA_8_1_0_STAGE252_PHASE1_SOURCE.zip`; SHA-256 `3f4243d1cd6e19e7691d9c75c413138a2042544f476aa19b2b25ae176e28d546`; CRC PASS.
- APK/cihaz/WebView/canlı Render-Gemini testleri yapılmadı.
- Sonraki ilk görev: kalan metadata ifadelerini katalog frekansına göre sırala; Faz 1–6 seçilmiş çevirilerini hariç tut; kültürel/yerel terimlerde tahminî çeviri yapma.


## 2026-12-09 — Stage252 Faz 2 oturum devri

- Son tamamlanan fazlar: Ad-lib metadata Faz 1 ve Faz 2.
- 470 benzersiz metadata ifadesinin 69'u 13 hedef locale için çevrildi; 401 ifade açık.
- Faz 2 runtime SHA-256: `795b600b74e402caa2d42369fdd4895f568da937d55c2789588cb23fa4489fc1`.
- 15 işlevsel regresyon dosyası PASS; Node.js verifier alt testleri 2/2 PASS; beş syntax kontrolü PASS; release verifier PASS.
- Kaynak paketi: `MELODYDNA_8_1_0_STAGE252_PHASE2_SOURCE.zip`; SHA-256 `589f608fa8149a0f1de7c3ddb05fa00505999f96a804cb2f74e4652f07f2ecf7`; ZIP CRC PASS.
- APK/cihaz/WebView/canlı Render-Gemini testleri yapılmadı.
- Sonraki ilk görev: kalan 401 metadata ifadesini frekans ve kültürel risk sırasıyla sırala; 69 tamamlanmış ifadeyi dışarıda tut.


---

## 2026-12-09 güncel devir notu — kullanıcı testi önceliği

- Stage252 Ad-lib metadata Faz 1 ve Faz 2 tamamlandı.
- Çeviri çalışması kullanıcı testleri için şimdilik durduruldu. 470 benzersiz ifadenin 69'u 13 hedef locale için çevrildi; 401 ifade açık.
- Yeni metadata çevirisi ekleme. Önce kullanıcı test bulgularını al; açılış, arayüz, Ad-lib seçiminin üretim akışına aktarılması, dil değişimi ve telefon/tablet yerleşimini kontrol et.
- Test senaryoları `STAGE252_USER_TEST_GUIDE_TR.md` dosyasında.
- Kaynak seviyesi regresyon/bütünlük kontrolleri PASS; APK kurulumu, fiziksel cihaz/WebView ve canlı Render/Gemini testleri NOT TESTED.
- Kullanıcı testleri sonrasında kritik arayüz/işlev sorunlarını düzelt. Çeviriye daha sonra 69/470 noktasından devam et; tamamlananları tekrarlama.

## Kullanıcı test paketi

- `MELODYDNA_8_1_0_STAGE252_USER_TEST_SOURCE.zip`
- 15 senaryolu kılavuz: `STAGE252_USER_TEST_GUIDE_TR.md`
- Test sonuçları henüz alınmadı; kullanıcı testi yapılmadan işlevsel PASS iddiası oluşturma.


## 2026-12-09 — Güncel devir: hikâye sistemi öncelikli

- Kullanıcı kararı: önce uygulamanın çalışan iskeleti ve hikâye/üretim akışı tam anlamıyla kullanılabilir hale getirilecek. Dil güncellemeleri bu aşamadan sonra yapılacak.
- Stage252 sürüm kimliği: **8.1.1**. Stage251: 8.1.0. Android versionCode, gerçek Gradle kaynağı incelenmeden varsayılmayacak.
- Ad-lib metadata çevirisi 69/470'te duruyor; 401 açık. Yeni çeviri veya yerelleştirme işi başlatma.
- Öncelikli inceleme: kullanıcı hikâyesi -> Story DNA -> Story Diversity -> Original Story Memory -> Gemini prompt assembly -> Styles/Lyrics çıktısı. Olay örgüsü, karakter devamlılığı, özgünlük/tekrar ve sözlere aktarım testleri oluştur.
- Stage198 Render, API/auth, tek GEMINI_API_KEY, mevcut çalışan üretim özellikleri, Music DNA katalogları ve Styles/Lyrics sözleşmesi korunacak. Canlı dağıtım yok.
- stage252-development dal HEAD'i dokümantasyon güncellemesinden önce 28ec00faf20b11d8fc5150e6e2f0c9f3e68562ef idi; ana kayıt dosyası yeni bir dokümantasyon commit'iyle güncellendi.
- Dal ağacında runtime app.js, index.html ve hikâye motorları bulunmuyor. Bu nedenle henüz runtime kodu değiştirilmedi. Sonraki ilk görev, Library'deki gerçek Stage251 birleşik kaynak ZIP'ini bulup Node.js ile doğrulamak ve hikâye/üretim veri akışını kaynak üzerinden çıkarmaktır.
- Bu oturumda runtime test, APK, cihaz testi veya Render/Gemini çağrısı yapılmadı. Dokümantasyon güncellemesi ürün kodu değişikliği olarak raporlanmamalı.


## 2026-12-09 — Hikâye kaynak tabanı ve test başlangıç noktası

- QA kaydı: STAGE252_STORY_SYSTEM_BASELINE_QA_TR.md.
- Birleşik fikir/tablet arşivi SHA-256 bd470958a6e1d74a52ad3b6e47e464c5e4118a425023a3b6915f1c2918eb85a9; 10,104,080 bayt; 1.513 ZIP girdisi; CRC PASS.
- Ad-lib Faz 6 arşivi SHA-256 83d3e7b2606aaadfb7f955919b574638e691a162a2b587def2e14bb2de055975; 10,141,767 bayt; 1.513 ZIP girdisi; CRC PASS. İki arşivde temel story/runtime dosyaları byte-identical; Faz 6 çalışma tabanı olarak seçildi.
- Hikâye ve üretim testleri: 15/15 PASS; app.js ve üç story engine syntax: 4/4 PASS. Toplam 19/19 PASS. Eski Stage233 testinin kontrol/versiyon beklentileri güncel değildi; yalnızca izole çalışma kopyasında yeni tek naturalCommand alanı ve mevcut hikâye akışına göre düzeltildi. Bu test düzeltmesi henüz Stage252 kaynak paketine alınmadı.
- Mevcut otomatik seed motoru karakter, mekân, olay, çatışma, dönüm noktası ve finali bağımsız havuzlardan seçiyor. Bir sonraki runtime işi, 32-slot döngüyü ve 8 başarılı üretimlik cooldown'u bozmadan bu bileşenlerin nedensel/anlamsal uyumunu artırmak.
- Gemini Lyrics çıktısının onaylı hikâye planına bağlılığı ayrıca doğrulanmalı. Kullanıcı hikâyesi en yüksek öncelik olarak kalmalı.
- Stage198 /api/story-plan backend talimatında eski beşli döngü içeriyor; Stage198 değiştirilmeyecek ve 32-slot frontend döngüsüne bağlanmayacak.
- Sonraki ilk görev: test düzeltmesini kaynak paketine al; sonra story-diversity-engine.js için küçük coherence seçiciyi geliştir, mevcut ve yeni testleri çalıştır. Stage198 Render, API/auth, tek GEMINI_API_KEY, çalışan üretim özellikleri ve Styles/Lyrics sözleşmesini koru.
- Dil/yerelleştirme işleri beklemede: 69/470 metadata ifadesi tamam, 401 açık. Şimdilik çeviri başlatma.


## 2026-12-09 — Hikâye sistemi kuralları ve sonraki görev

- Bağlayıcı kurallar: `STAGE252_STORY_SYSTEM_RULES_TR.md` dosyasını oturum başında oku.
- Öncelik kullanıcı hikâyesindedir; otomatik 32-slot plan yalnızca kullanıcı hikâyesi alanı boşsa devreye girer.
- 32-slot kategori/aşk döngüsü ve 8 başarılı üretimlik cooldown korunur. Başarısız/iptal/teslim edilemeyen üretim sayaçları veya Original Story Memory'yi ilerletmez.
- Otomatik plan karakter, mekân, başlatıcı olay, çatışma, dönüm noktası ve final arasında nedensel tutarlılık kurmalıdır.
- Lyrics, onaylı planın ana olaylarına ve sonucuna sadık olmalı; üretim sonrası sadakat kontrolü ve sınırlı onarım test edilmelidir.
- Stage198 backend ve /api/story-plan eski beşli döngü çelişkisi çözülmeden değiştirilmez/istemciye bağlanmaz.
- Sonraki teknik iş: kaynak paketindeki story-diversity-engine.js ve prompt/lyrics üretim çağrı zincirini incele; test sözleşmesini güncel naturalCommand alanına uyarla; coherence seçiciyi küçük ve geri alınabilir değişiklikle uygula; ardından ilgili testleri çalıştır.
- Bu kuralların tüm kabul testleri geçilmiş değildir; her biri PASS/FAIL/NOT TESTED/BLOCKED olarak kanıtlanmalıdır.


## Şarkı sözü doğallık standardı: ek zorunlu okuma

- `STAGE252_STORY_SYSTEM_RULES_TR.md` bölüm 9, Stage251 `backend/server.js` içindeki Stage159/160 kalite standardını korur.
- Sözler basit/çocuksu dil, reklam jingle'ı, slogan, tekerleme, mekanik tekrar veya jenerik AI klişesi gibi duyulmamalı. Anlaşılır ama nüanslı, konuya özgü, doğal söylenebilir ve seçilen Music DNA ile uyumlu olmalı.
- Nakarat akılda kalıcı olmalı ancak reklam sloganına dönüşmemeli. Kafiye anlamı, doğal dilbilgisini veya vurguyu bozmamalı.
- Bunlar şu an bağlayıcı kalite kurallarıdır; runtime prompt'a aktarım ve otomatik kalite testleri sonraki geliştirme görevleridir. Uygulanmış/kanıtlanmış gibi raporlama.

## Kalıcı standart — Stage252 ve sonrası (kullanıcı kararı)

- `STAGE252_STORY_SYSTEM_RULES_TR.md` bölüm 10 artık Stage252 ve sonraki tüm sürümler için değişmez kalite standardıdır; her oturumda ve her yeni Stage'de okunmalıdır.
- Stage159/160 doğallık standardı korunacak: basit/çocuksu dil değil nüanslı ve doğal dil; reklam jingle'ı/slogan/tekerleme/çocuk şarkısı etkisinden kaçınma; konuya özgü hook; klişesiz anlatım; doğal kafiye/vurgu/nefes; seçilen dil ve Music DNA'ya sadakat; amaçlı ad-lib; her bölümde anlatı ilerlemesi.
- Açık kullanıcı talebi yalnızca ilgili üretim için istisna oluşturabilir; kalıcı standardı değiştirmez.
- Yeni Stage kayıtlarında, QA/kabul testlerinde, runtime prompt ve üretim zincirinde bu standardın korunduğu doğrulanmalı. Kullanıcının açık kararı olmadan gevşetilmemeli.
- Teknik devam görevi: kaynak arşivinden gerçek üretim prompt zincirini incele; kalite maddelerini Lyrics üretim prompt'una kontrollü ve geriye uyumlu şekilde bağla; dil profilleri, Music DNA, kullanıcı hikâyesi önceliği, Styles/Lyrics sözleşmesi ve Stage198 entegrasyonunu koruyan Node.js testleri ekle/çalıştır. Gerçek kaynak ve test olmadan uygulandı diye raporlama.
- Bu commit dokümantasyon ve kalıcı proje kuralı kaydıdır; runtime kodu, APK, canlı Render/Gemini veya cihaz testi değişikliği değildir.
