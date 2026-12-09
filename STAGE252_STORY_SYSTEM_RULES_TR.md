# Stage252 Hikâye Sistemi Kesin Kuralları

**Aşama:** Stage252  
**Sürüm:** 8.1.1  
**Durum:** Stage252 için bağlayıcı ürün ve regresyon kuralları  
**Kaynak:** ERSİN Kalite ve Çalışma Standardı, Stage251 ana kayıt dosyası, Stage252 hikâye sistemi baseline QA ve kullanıcının Stage252 öncelik kararı.

Bu belge mevcut ürün davranışını, korunması gereken sözleşmeleri ve Stage252 kalite kabul ölçütlerini birbirinden ayırır. Bir test çalıştırılmadan kuralın uygulandığı veya geçtiği iddia edilmez.

## 1. Kullanıcı hikâyesi önceliği

1. Kullanıcının verdiği anlamlı hikâye/konu metni, otomatik hikâye üretiminden önceliklidir.
2. Kullanıcının metni otomatik seed, Story DNA, Story Diversity veya Original Story Memory tarafından sessizce değiştirilmez; bu motorlar metni destekleyebilir, tutarlılık ve tekrar kontrolü yapabilir.
3. Kullanıcı hikâyesi varken otomatik hikâye planı kullanıcı talimatının yerine geçmez.
4. Tek kanonik hikâye alanı olan `naturalCommand` sözleşmesi korunur. Eski ayrı `userStoryRequest` / `songCreationMode` alanları geri getirilmez.
5. Kullanıcı hikâyesinin özü, karakterleri, ilişkileri, olayları, bakış açısı ve istediği sonuç Lyrics çıktısında korunmalıdır. Kullanıcının açıkça istemediği yeni ana karakter, olay veya farklı final eklenmemelidir.

## 2. Otomatik hikâye üretimi

1. Kanonik kullanıcı hikâyesi alanı boşsa otomatik hikâye planlama devreye girebilir.
2. Otomatik plan en az şu bileşenleri anlamlı bir nedensel zincir içinde birleştirmelidir: karakter, mekân, başlatıcı olay, çatışma, dönüm noktası ve sonuç/final.
3. Bileşenler birbirinden bağımsız rastgele seçilmiş gibi durmamalı; karakterin amacı, olayın nedeni, çatışmanın kaynağı, dönüm noktasının etkisi ve finalin sonucu birbirini açıklamalıdır.
4. Mevcut 32-slot çeşitlilik/kategori ve aşk döngüsü korunmalıdır. Yeni coherence seçimi bu döngüyü atlamamalı, sıfırlamamalı veya tek bir kategoriye yığmamalıdır.
5. Mevcut 8 başarılı üretimlik bileşen cooldown kuralı korunmalıdır. Başarısız üretimler başarılı üretim sayacını ilerletmemelidir.
6. Çeşitlilik uğruna anlamsız veya çelişkili hikâye üretilemez. Öncelik sırası: mantık ve nedensellik, karakter/olay devamlılığı, özgünlük, çeşitlilik.

## 3. Story DNA ve Original Story Memory

1. Story DNA aynı şarkı/seri içindeki anlatı dalı ve karakter devamlılığını korumaya yardımcı olur.
2. Original Story Memory önceki şarkılardaki belirgin olay, motif, karakter ve anlatı benzerliklerini tekrar riskine karşı kontrol eder.
3. Bellek kontrolü kullanıcının açık hikâyesini otomatik olarak başka bir hikâyeye dönüştürmek için kullanılamaz.
4. Benzerlik engeli, kullanıcı talimatını bozmak yerine yalnızca otomatik üretilen seed/varsayılan motif için alternatif üretim veya onarım tetikleyebilir.
5. Kalıcı hikâye belleği yalnızca başarılı biçimde teslim edilmiş Lyrics sonrasında güncellenir. Başarısız, yarım kalmış veya kullanıcıya teslim edilmemiş üretim belleğe başarılı eser olarak yazılmaz.

## 4. Lyrics aktarım sadakati

1. Onaylanmış hikâye planının temel karakterleri, olay sırası, çatışması, dönüm noktası ve sonucu Lyrics içinde izlenebilir olmalıdır.
2. Şarkı formuna uyarlama serbesttir; ancak ana hikâyenin anlamı, neden-sonuç ilişkisi veya finali tersine çevrilemez.
3. Lyrics üretiminden önce yapılan benzerlik kontrolü tek başına yeterli değildir. Üretim sonrası çıktı, onaylı planla sadakat ve çelişki açısından ayrıca denetlenmelidir.
4. Çıktı planı ihlal ediyorsa, mevcut üretim mimarisine uygun sınırlı bir onarım/yeniden üretim denenebilir. Onarım döngüsü sınırsız olmamalı ve kullanıcı hikâyesini otomatik seed'e çevirmemelidir.
5. Styles/Lyrics çıktı sözleşmesi, mevcut üretim alanları ve Music DNA entegrasyonu korunmalıdır.

## 5. Başarı, hata ve sayaç kuralları

1. 32-slot döngüsü ve 8 başarılı üretimlik cooldown yalnızca uygulamanın başarı ölçütünü karşılayan ve kullanıcıya teslim edilen üretimlerde ilerler.
2. Hata, iptal, boş Lyrics, servis hatası veya teslim edilemeyen üretim başarılı üretim olarak sayılmaz.
3. Original Story Memory yalnızca başarılı teslimattan sonra yazılır.
4. Onarım/yeniden deneme başarısız olursa önceki geçerli bellek ve döngü durumu korunur.
5. Bu kurallar testlerde hem başarılı hem başarısız üretim senaryolarıyla doğrulanmalıdır.

## 6. Korunacak teknik sözleşmeler

- Story DNA, Story Diversity ve Original Story Memory motorları kaynak incelemesi ve regresyon olmadan topluca yeniden yazılmaz.
- Stage198 Render backend, `/api/story-plan` dahil backend API/auth sözleşmesi, Render yapılandırması ve tek `GEMINI_API_KEY` korunur.
- Stage198 backend'deki eski beşli hikâye döngüsü talimatı ile istemcideki 32-slot döngü çelişkisi çözülmeden frontend otomatik planlama backend endpoint'ine bağlanmaz.
- Mevcut form kontrol ID/değerleri/olay bağlantıları, Music DNA katalog kimlikleri, 28 şarkı dili profili ve Styles/Lyrics sözleşmesi korunur.
- Root, www ve Android WebView kaynak aynaları eşit tutulur.
- Stage252 sürüm adı 8.1.1'dir. Android versionCode gerçek Gradle/build kaynağı incelenmeden varsayılmaz.
- Canlı Render dağıtımı ve canlı Gemini/Render çağrısı açıkça istenmedikçe yapılmaz.

## 7. Zorunlu kabul testleri

Aşağıdaki maddeler Stage252 hikâye sisteminin kabul ölçütleridir. Henüz tamamlanmış oldukları anlamına gelmez.

1. Kullanıcı hikâyesi doluyken otomatik seed planının kullanıcı hikâyesini ezmediği doğrulanır.
2. Kullanıcı hikâyesi boşken 32-slot otomatik planlamanın devreye girdiği doğrulanır.
3. Altı otomatik hikâye bileşeninin nedensel ve anlamsal uyumu sentetik örneklerle kontrol edilir.
4. Karakter, anlatıcı bakış açısı, zaman çizgisi ve olay sırası tutarlılığı kontrol edilir.
5. Story DNA / Original Story Memory tekrar engellerinin otomatik seed üzerinde çalıştığı, kullanıcı hikâyesini bozmadığı doğrulanır.
6. Lyrics çıktısının onaylı planla karakter, olay, çatışma, dönüm noktası ve final sadakati kontrol edilir.
7. Hatalı Lyrics için onarım sınırı ve başarısız onarım davranışı test edilir.
8. Başarılı teslimatta bellek ve sayaçların bir kez güncellendiği; hata/iptal/boş çıktı durumunda değişmediği doğrulanır.
9. 32-slot kategori/aşk döngüsü ve 8 başarılı üretimlik cooldown regresyon testleri korunur.
10. Styles/Lyrics, Music DNA ve mevcut üretim akışlarında regresyon olmadığı doğrulanır.

## 8. Öncelik ve raporlama

- Stage252'de önce hikâye sistemi ve şarkı fikrinden gerçek Lyrics teslimine uzanan uçtan uca kullanılabilirlik ele alınır.
- Yerelleştirme/Ad-lib metadata çevirileri kullanıcı hikâyesi ve üretim akışı doğrulanana kadar beklemede kalır.
- Her değişiklik küçük, geri alınabilir ve ayrı commit olmalıdır; ilgili Node.js testleri ve syntax kontrolleri çalıştırılır.
- Her kabul maddesi **PASS**, **FAIL**, **NOT TESTED** veya **BLOCKED** olarak raporlanır. Kaynak seviyesi test, gerçek Gemini/Render testi veya fiziksel cihaz testi yerine gösterilmez.
- Kaynakta doğrulanmayan davranışa yama yapılmaz. Önce gerçek çağrı zinciri ve veri akışı izlenir.
