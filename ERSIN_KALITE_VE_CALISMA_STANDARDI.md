# ERSİN Kalite ve Çalışma Standardı

**Proje:** MelodiDNA  
**Standart adı:** ERSİN  
**Durum:** Sürekli geçerli çalışma standardı  
**Son güncelleme:** 2026-12-09

Bu belge, MelodiDNA geliştirmesinin tüm oturumlarda aynı kalite, kayıt ve devamlılık kurallarıyla yürütülmesi için kalıcı çalışma sözleşmesidir. Yeni bir ChatGPT oturumu açıldığında önce bu belge ve `STAGE251_MASTER_PROGRESS.md` okunur; kullanıcıdan daha önce verdiği talimatları yeniden yazması istenmez.

## 1. Temel ilke

- Öncelik, çalışan ürünü güvenle geliştirmek ve doğrulanabilir sonuç üretmektir.
- Yapılmış işler, yapılacak işler, açık engeller ve doğrulanmış kanıtlar kalıcı olarak kaydedilir.
- Tamamlanmış işler, yeni bir ihtiyaç veya regresyon gerekçesi yoksa tekrar yapılmaz.
- Gerçekleştirilmemiş işlem tamamlanmış; çalıştırılmamış test başarılı; üretilmemiş paket hazır olarak gösterilmez.
- Kullanıcının açıkça belirttiği ürün kararları, teknik kısıtları ve tercihleri bu standartla birlikte korunur.

## 2. Araç ve Python kullanım standardı

- **GitHub birincil ve kalıcı çalışma alanıdır.** Kaynak kodu, dokümantasyon, commit geçmişi, test/QA kayıtları ve devam notları mümkün olduğunca GitHub üzerinde tutulur.
- GitHub dosya okuma/yazma, karşılaştırma, commit, branch ve Actions araçları işi karşılıyorsa Python kullanılmaz.
- **Python varsayılan araç değildir.** Yalnızca zorunlu ve başka uygun araçla güvenilir biçimde yapılamayan işlemlerde kullanılır.
- Python kullanımını azaltmak için aynı işlemi başka bir yürütme ortamına taşıyarak kullanım sınırını dolanma yapılmaz.
- Python kullanım sınırları belirsiz olduğundan gereksiz denemeler, tekrar analizleri ve sırf kolaylık için veri işleme yapılmaz.
- Python gerekli olursa önce işin gerçekten Python gerektirip gerektirmediği değerlendirilir; kullanım mümkün olduğunca tek, planlı ve verimli işlemde tutulur.
- Kullanıcıya sırf oturum devamlılığı için tekrar tekrar ZIP indirtme/yükletme veya aynı bilgileri yeniden yazdırma yoluna gidilmez. Önce GitHub'daki mevcut branch, tag, commit, artifact ve proje kayıtları araştırılır.

## 3. Oturumlar arası devamlılık

Her yeni oturumda şu sıra izlenir:

1. Depo ve aktif çalışma dalı doğrulanır.
2. `STAGE251_MASTER_PROGRESS.md` ve bu standart dosyası okunur.
3. Son commit, değişen dosyalar ve varsa son CI/Actions sonuçları kontrol edilir.
4. Son oturumda tamamlanan işler ile açık görevler birbirinden ayrılır.
5. Önceden tamamlanmış işler tekrarlanmadan en yüksek öncelikli, engeli olmayan görevden devam edilir.
6. Kaynak veya yetki eksikliği varsa varsayım üretilmez; engel ve güvenli sonraki adım kayda geçirilir.

Oturumun bitmesi, ücretsiz kullanım hakkının sona ermesi veya yeni sohbet açılması proje hafızasını sıfırlamaz. Kalıcı gerçek kaynak GitHub kayıtlarıdır; sohbet belleği tek başına proje kayıt sistemi kabul edilmez.

## 4. Kayıt ve commit standardı

- Her anlamlı değişiklik GitHub'a açıklayıcı commit ile kaydedilir.
- Ana ilerleme kaydı; sürüm kimliğini, kaynak tabanını, tamamlanan işleri, açık işleri, bilinen engelleri, korunacak bileşenleri, test sonuçlarını ve son işlem/commit bilgisini içerir.
- Uygun olduğunda kaynak paketinin SHA-256 ve boyutu, manifest, QA raporu, changelog ve CI/Actions run bağlantısı kaydedilir.
- Bir test için PASS yalnızca gerçekten çalıştırılıp başarılı sonuç alındığında yazılır. Test edilmemiş kapsam açıkça belirtilir.
- CI sonucu yalnızca ait olduğu commit, dal, sürüm ve workflow kapsamında kanıt sayılır; eski sürümün başarısı yeni sürüme mal edilmez.
- Her oturum sonunda en son güvenilir durum, sıradaki görev ve varsa devam engeli ana kayda eklenir.

## 5. Değişiklik ve onay sınırı

- Küçük, geri alınabilir ve mevcut mimariyle uyumlu teknik kararlarda kullanıcıdan ayrıca onay istenmez; en güvenli seçenek uygulanır.
- Mimariyi, veri modelini, üretim davranışını, kullanıcı verilerini, güvenlik sınırlarını veya canlı servisi ciddi biçimde etkileyen değişikliklerde önce kullanıcı onayı alınır.
- Kullanıcı tarafından açıkça korunması istenen çalışan özellikler, sırf sadeleştirme veya refactor gerekçesiyle kaldırılmaz.
- Kaynak dosyası görülmeden, gerçek kontrol/parametre bağlantısı doğrulanmadan runtime koduna tahmini yama yapılmaz.

## 6. MelodiDNA için değişmez kalite koşulları

- Mevcut Stage198 tabanlı `songdna-ai-api` Render hizmeti, eski uygulama sürümleri çalışmaya devam etsin diye geçiş tamamlanana kadar olduğu gibi korunur; bu koruma yeni backend'i Stage198 mimarisine bağlı tutmaz. Yeni backend ve yeni Render hizmeti bağımsız/paralel geliştirilir. Eski hizmete müdahale, kapatma veya üretim geçişi ayrıca açık kullanıcı onayı gerektirir.
- `applicationId: com.songdna.studio`, sürüm adı ve versionCode yalnızca doğrulanmış sürüm kararıyla değiştirilir.
- Üretim motorları, katalog kimlikleri, 28 şarkı dili profili, Styles/Lyrics çıktı sözleşmesi, mevcut form kontrol ID/değerleri ve olay bağlantıları korunur.
- 14 arayüz dilinde doğal, tutarlı ve karışık dil sızıntısı içermeyen yerelleştirme hedeflenir.
- `DNA`, `Music DNA`, `Vocal DNA`, `Intro DNA` ürün/teknik yazımları tüm arayüz dillerinde aynen korunur.
- Türkçe müzik terminolojisi gerilemesi, Ad-lib anlamsal yerelleştirmesi, yinelenen şarkı fikri alanlarının birleştirilmesi ve sade gezinme/akordeon düzeni ana proje kaydındaki açık görev ve kabul ölçütlerine göre ele alınır.
- Root, www ve Android WebView kaynak kopyalarının eşitliği; manifestler; Stage198 pinleri; ilgili regresyon testleri değişiklik kapsamına göre doğrulanır.

## 7. Önceliklendirme ve raporlama

- Önce nihai paketi engelleyen hatalar, sonra veri/özellik bütünlüğü, yerelleştirme, kullanılabilirlik ve görsel iyileştirmeler ele alınır.
- Aynı iş farklı isimlerle yeniden açılmaz; önceki sonuç ve kanıt kontrol edilir.
- Her raporda şu ayrım açık tutulur: **tamamlandı ve doğrulandı**, **uygulandı fakat doğrulanmadı**, **açık**, **engelli**.
- Kullanıcıya yalnızca gerçek ilerleme bildirilir. Araç sınırı veya erişim sorunu varsa saklanmaz; ancak aynı engel gereksiz yere tekrar tekrar anlatılmaz.

## 8. Yeni oturum başlangıç talimatı

MelodiDNA geliştirmesine GitHub'daki son doğrulanmış durumdan devam et. Önce bu ERSİN standardını ve `STAGE251_MASTER_PROGRESS.md` dosyasını oku; son commit ve CI kanıtlarını kontrol et. Tamamlanan işleri tekrarlama. GitHub araçları yeterliyse Python kullanma. Küçük teknik kararlarda onay isteme; ciddi mimari veya sistem değişikliklerinde onay al. Çalışan özellikleri ve Stage198 Render entegrasyonunu koru. Her anlamlı değişiklikten sonra hedefli testleri çalıştır, sonucu dürüstçe raporla, commit et ve ana proje kaydını güncelle. Kullanıcıdan daha önce verdiği bilgileri veya dosyaları tekrar istemeden önce GitHub'daki mevcut kaynakları araştır.

---
Bu standart kullanıcı tarafından 2026-12-09 tarihinde talep edilmiş ve MelodiDNA'nın kalıcı kalite/çalışma standardı olarak kabul edilmiştir.

## 9. Yeni geliştirme ve doğrulama kapıları (2026-12-10)

Bu bölüm mevcut ERSİN standardına eklenmiştir; önceki maddeleri yürürlükten kaldırmaz.

### 9.1 Sürüm ve kaynak bütünlüğü
- Bir Stage numarası veya sürüm adı verilmiş olması, o sürümün tamamlandığı ya da güvenilir olduğu anlamına gelmez.
- Bir aşama ancak kaynak ağacı/ZIP kimliği ve SHA-256 doğrulanmış, arşiv bütünlüğü kontrol edilmiş, manifest ve gerçek içerik incelenmiş, hedefli testler çalıştırılmış ve gerekiyorsa çalışan APK/servis kanıtı elde edilmişse **tamamlandı ve doğrulandı** olarak işaretlenebilir.
- Yarım, karışmış, kopya veya eski kaynaklarla birleşmiş proje ağaçları temiz temel kabul edilmez. Kaynağın hangi sürüme ait olduğu belirsizse geliştirme durdurulur ve belirsizlik kayda geçirilir.
- Stage252 yalnızca gerçek kaynak arşivi/kaynak ağacı doğrulandıktan sonra uygulama geliştirme tabanı kabul edilir. Stage253/254/255 gibi proje aşaması etiketleri tek başına yayımlanmış veya tamamlanmış ürün sürümü sayılmaz.
- Her kabul kapısı kanıta dayanır: kaynak kimliği, commit, test komutları/sonuçları, APK veya servis doğrulaması. Yapılmamış test PASS yazılamaz.

### 9.2 Paralel backend ve Render güvenliği

- Yeni backend, eski backend dizininden ayrı ve açıkça adlandırılmış bir dizinde, temiz ve bağımsız bir mimariyle geliştirilir; eski kaynaklar üzerine yazılmaz ve iki kod tabanı karıştırılmaz. Yeni mimari, yalnızca geçmişteki Stage198 teknik tercihlerini sürdürmek zorunda değildir.
- Mevcut Stage198 tabanlı `songdna-ai-api` Render hizmeti, ayarları, secret'ları, adresi ve çalışan eski istemciler için API sözleşmesi geçiş süresince dokunulmadan korunur. Bu, yeni backend'in Stage198'e bağımlı olması anlamına gelmez; eski hizmet yalnızca çalışan eski sistem ve geri dönüş güvencesi olarak tutulur.
- İkinci Render hizmeti yeni backend için ayrı oluşturulur ve eski hizmetle paralel çalışır. Yeni hizmetin kurulması, secret tanımlanması ve gerçek servis çağrıları öncesinde kullanıcıdan gerekli açık onay alınır.
- Stage198 API sözleşmesi eski istemciler için uyumluluk tabanıdır: /health, /api/lyrics, /api/style, /api/command, /api/lyrics-audit, /api/story-plan; X-App-Token; mevcut istek ve başarılı yanıt alanları; hata sınıfları ve güvenlik sınırları korunur. Yeni sistemin iç mimarisi bu sözleşmeye mahkûm değildir; yalnızca eski istemcilerle uyumluluk gereken arayüzlerde adaptör/uyumluluk katmanı kullanılır.
- Stage252 istemci çağrı noktaları gerçek kaynak kodundan çıkarılmadan endpoint, body veya response alanları varsayımla değiştirilmez.
- Model allowlist'i, yapılandırılmış model listesindeki geçerli ve desteklenen modelleri sessizce elememelidir. Desteklenmeyen kimlikler açıkça raporlanmalı; model sırası korunmalı ve fallback davranışı test edilmelidir.
- Geçici kota/kapasite/servis hataları, ağ hatası ve zaman aşımında sınırlı, izlenebilir fallback uygulanır. Kalıcı istek veya kimlik doğrulama hatalarında gereksiz model dolaşımı yapılmaz.
- Testler varsayılan olarak mock tabanlıdır; gerçek Gemini çağrısı, ikinci Render servisi oluşturma, secret tanımlama, canlı trafik veya üretime geçiş için kullanıcıdan ayrı ve açık onay alınır.
- Yeni servis doğrulanıp kullanıcı geçişe onay vermeden eski servis kapatılmaz, silinmez veya değiştirilmez. Rollback yolu korunur.

### 9.3 Şarkı sözü ve müzikal kalite standardı
- Kalite denetim motorları birbirinden bağımsız puan üretir. Bir motorun puanı diğer motorun puanını yükseltmez veya düşürmez; genel sonuç, tanımlı bağımsız ölçümlerin şeffaf ortalamasıdır.
- Puanlar gerçekçi ve kalibre edilmiş olmalıdır. Her çıktıya otomatik yüksek puan verilmez; güçlü ve zayıf taraflar somut ölçütlerle açıklanır.
- **Music Fit** yalnızca tür etiketi eşleşmesi değildir. Seçilen ana Music DNA ve üretim alanına göre BPM/tempo, groove, hece yoğunluğu, vurgu yerleşimi, vokal akışı ve söylenebilirlik, davul/altyapı uyumu, melodik cümle uzunluğu ve seçilen müzik katmanları birlikte değerlendirilir.
- Ana seçili Music DNA korunur. İkincil teknikler yalnızca destekleyici katman olur; geleneksel ve modern üretim kimlikleri birbirine karıştırılmaz.
- İlk şarkı sözü üretimi, kalite puanı düşük diye engellenmez veya silinmez. Denetim sonucu üretimden ayrı çalışır; kullanıcıya puan ve gerçek sorunları gösterir.
- Editoryal araç öncelikle puanlama, sorunlu satırları/ifadeleri işaretleme ve kullanıcının seçtiği bölüm üzerinde sınırlı düzeltme sağlar. Kullanıcı açıkça istemedikçe tüm şarkıyı otomatik yeniden yazmaz.
- Doğal kelime/ifade düzeltmesi korunur. Daha büyük değişiklik gerekiyorsa yalnızca seçilen satır, dörtlük veya kıta; gerekli bağlam kadar içerikle yeniden yazılır. Şarkının anlatıcısı, olayları, karakterleri, zamanı, yeri ve ana hikâyesi korunur.
- Zoraki kafiye, yapay dil, ters devrik cümle, anlamsız dolgu, klişe yığılması, sırf uyak için kullanılan kelime ve çeviri kokan ifadeler kalite kusurudur. Her dilde doğal konuşma ve şarkıda rahat söylenebilirlik aranır.
- Hikâye çeşitliliği gerçek farklılık üretmelidir: aynı mekân, olay, karakter rolü, anlatıcı bakışı, başlık veya sahne ailesi art arda tekrar edilmez. Kullanıcının açıkça seçtiği konu ve ayrıntılar çeşitlilik mekanizması tarafından ezilmez. Seçili geleneksel/modern müzik bağlamına uygun dünya ve söz varlığı kullanılır.
- Şarkı üretimi, denetim, düzeltme ve kalite puanlama birbirinden ayrılır. Denetim/iyileştirme hatası ana şarkı üretimini bozup üretim başarısızlığına dönüştürmemelidir.

### 9.4 Arayüz ve yerelleştirme kabul ölçütleri
- 14 arayüz dilinin her biri ayrı ayrı uçtan uca denetlenir; yalnızca menü başlıklarının çevrilmesi yeterli değildir. Butonlar, açıklamalar, hata mesajları, boş durumlar, modal/akordeon içerikleri ve üretim sonuç çevresi de hedef dilde olmalıdır.
- Türkçe dışındaki dillerde Türkçe/İngilizce karışık metin, yanlış dil fallback'i ve başka dile ait çevirinin kopyalanması kabul edilmez.
- Styles ve Lyrics iki ana çıktı olarak kalır; kullanıcı açıkça ürün kararı vermedikçe üçüncü bir çıktı türü eklenmez. Serbest konu/istek alanı görünür ve kolay erişilir olmalıdır.
- Çalışan mevcut özellikler, kimlikler, olay bağlantıları ve Android paket devamlılığı regresyon testleriyle korunur.

### 9.5 Raporlama
- Her iş kalemi dört durumdan biriyle raporlanır: **tamamlandı ve doğrulandı**, **uygulandı fakat doğrulanmadı**, **açık**, **engelli**.
- Kaynak/manifest/ZIP kontrolü, statik inceleme, mock test, gerçek servis testi ve APK cihaz testi birbirinin yerine kanıt sayılamaz; her biri ayrı belirtilir.
- Yeni backend'in varlığı, yalnızca dokümantasyon veya branch açılmasıyla tamamlanmış sayılmaz. Kod, test, bağımsız servis doğrulaması ve kontrollü istemci geçişi ayrı kabul kapılarıdır.
