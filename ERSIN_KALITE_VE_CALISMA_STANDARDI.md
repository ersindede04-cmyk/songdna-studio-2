# ERSİN Kalite ve Çalışma Standardı

**Proje:** MelodiDNA  
**Standart adı:** ERSİN  
**Durum:** Sürekli geçerli çalışma standardı  
**Son güncelleme:** 2026-12-11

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
2. `STAGE252_MASTER_PROGRESS.md` (yoksa en güncel Stage252 ana ilerleme kaydı) ve bu standart dosyası okunur.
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

- **Birincil backend/Render referansı Stage252'dir.** MelodiDNA uygulaması Stage198'e mimari veya dağıtım açısından bağımlı kabul edilmez.
- Stage198, gerektiğinde eski uygulama sürümleriyle uyumluluk, karşılaştırma veya geçici geri dönüş için tutulabilecek **ikinci/alternatif backend** konumundadır; Stage252'nin yerine zorunlu temel değildir.
- Stage252'ye geçişte mevcut uygulamanın API sözleşmesi, kimlik doğrulaması, `APP_ACCESS_TOKEN`/uygulama erişim düzeni, Gemini anahtarının sunucu tarafında tutulması ve üretim akışları korunur. İstemciyi yeni backend'e bağlamak için gerekli adres/yapılandırma değişikliği kontrollü ve testli yapılır; çalışan uygulama özellikleri kaldırılmaz.
- Stage198 ve Stage252 arasında otomatik failover veya eşzamanlı çift istek varsayılmaz. Böyle bir davranış ancak açıkça tasarlanıp test edilirse eklenir. Stage198'in varlığı, Stage252'nin doğru çalıştığının kanıtı sayılmaz.
- Render servisinin Stage252 olarak güncellenmiş olması yeni geliştirme tabanıdır; bundan sonraki değişikliklerde gerçek servis kimliği, deploy commit'i, Root Directory, Build/Start komutları ve environment değişkenlerinin isim/varlık durumu kayda alınır. Gizli değerler asla okunmaz veya loglanmaz.
- Canlı serviste yıkıcı değişiklik, servis silme, secret değiştirme veya deploy davranışını değiştirme öncesinde kanıt ve gerekli kullanıcı onayı aranır.
- `applicationId: com.songdna.studio`, sürüm adı ve versionCode yalnızca doğrulanmış sürüm kararıyla değiştirilir.
- Üretim motorları, katalog kimlikleri, 28 şarkı dili profili, Styles/Lyrics çıktı sözleşmesi, mevcut form kontrol ID/değerleri ve olay bağlantıları korunur.
- 14 arayüz dilinde doğal, tutarlı ve karışık dil sızıntısı içermeyen yerelleştirme hedeflenir.
- `DNA`, `Music DNA`, `Vocal DNA`, `Intro DNA` ürün/teknik yazımları tüm arayüz dillerinde aynen korunur.
- Türkçe müzik terminolojisi gerilemesi, Ad-lib anlamsal yerelleştirmesi, yinelenen şarkı fikri alanlarının birleştirilmesi ve sade gezinme/akordeon düzeni ana proje kaydındaki açık görev ve kabul ölçütlerine göre ele alınır.
- Root, www ve Android WebView kaynak kopyalarının eşitliği; manifestler; Stage252 backend yapılandırması/API sözleşmesi; Stage198 alternatif uyumluluk kontrolleri ve ilgili regresyon testleri değişiklik kapsamına göre doğrulanır.

## 7. Önceliklendirme ve raporlama

- Önce nihai paketi engelleyen hatalar, sonra veri/özellik bütünlüğü, yerelleştirme, kullanılabilirlik ve görsel iyileştirmeler ele alınır.
- Aynı iş farklı isimlerle yeniden açılmaz; önceki sonuç ve kanıt kontrol edilir.
- Her raporda şu ayrım açık tutulur: **tamamlandı ve doğrulandı**, **uygulandı fakat doğrulanmadı**, **açık**, **engelli**.
- Kullanıcıya yalnızca gerçek ilerleme bildirilir. Araç sınırı veya erişim sorunu varsa saklanmaz; ancak aynı engel gereksiz yere tekrar tekrar anlatılmaz.

## 8. Yeni oturum başlangıç talimatı

MelodiDNA geliştirmesine GitHub'daki son doğrulanmış durumdan devam et. Önce bu ERSİN standardını ve `STAGE252_MASTER_PROGRESS.md` (yoksa en güncel Stage252 ana ilerleme kaydı) dosyasını oku; son commit ve CI kanıtlarını kontrol et. Tamamlanan işleri tekrarlama. GitHub araçları yeterliyse Python kullanma. Küçük teknik kararlarda onay isteme; ciddi mimari veya sistem değişikliklerinde onay al. Stage252 Render altyapısını birincil hedef kabul et; Stage198'i yalnızca gerektiğinde kullanılabilecek alternatif/uyumluluk seçeneği olarak koru, zorunlu bağımlılık yapma. Her anlamlı değişiklikten sonra hedefli testleri çalıştır, sonucu dürüstçe raporla, commit et ve ana proje kaydını güncelle. Kullanıcıdan daha önce verdiği bilgileri veya dosyaları tekrar istemeden önce GitHub'daki mevcut kaynakları araştır.

---
Bu standart kullanıcı tarafından 2026-12-09 tarihinde talep edilmiş, 2026-12-11 tarihinde Stage252 birincil Render altyapısı ve Stage198 alternatif backend kararıyla güncellenmiştir; MelodiDNA'nın kalıcı kalite/çalışma standardıdır.

## 9. Stage252 bağımsız geliştirme ve geriye uyumluluk ilkesi

- Yeni MelodiDNA geliştirmeleri Stage252 altyapısının yetenekleri esas alınarak tasarlanır; Stage198'in eski teknik sınırları yeni mimariyi gereksiz yere kısıtlamaz.
- Stage252, Stage198'den bağımsız çalışabilecek birincil sistemdir. Stage198'e zorunlu kod, servis, dağıtım veya çalışma zamanı bağımlılığı oluşturulmaz.
- Stage198 yalnızca ihtiyaç halinde eski istemci sürümlerini desteklemek, davranışları karşılaştırmak veya kontrollü geri dönüş sağlamak için alternatif olarak tutulur.
- Yeni altyapıya geçişte mevcut uygulamanın doğrulanmış kullanıcı özellikleri, üretim kalitesi, Styles/Lyrics sözleşmesi, kataloglar, dil profilleri, kimlik doğrulama ve Android uygulama kimliği korunur. Bunlar yeni sistemle uyumlu hale getirilir; sırf altyapı değişiyor diye kaldırılmaz.
- Stage198 ile Stage252 arasında veri, istek veya kullanıcı oturumu paylaşımı; otomatik yönlendirme, yedekleme ya da failover varmış gibi varsayılmaz. Gerekli görülürse ayrı tasarlanır, güvenlik ve regresyon testleriyle doğrulanır.
- Stage252'nin üstünlüğü yalnızca sürüm numarasıyla kabul edilmez. API sağlık kontrolü, kimlik doğrulama, gerçek üretim isteği, hata davranışı, loglar ve istemci uyumluluğu kanıtlarıyla değerlendirilir. Test edilmemiş kapsam açıkça belirtilir.
- Geliştirme hedefi eski sistemi taklit etmek değil; çalışan MelodiDNA özelliklerini koruyarak Stage252 üzerinde daha bağımsız, sürdürülebilir ve geliştirilebilir bir sistem oluşturmaktır.

