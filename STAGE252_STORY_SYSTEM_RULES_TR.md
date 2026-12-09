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


## 9. Önceden tanımlanmış şarkı sözü doğallığı ve profesyonel kalite standardı

Stage251 kaynak ağacındaki `backend/server.js` içinde bulunan Stage159 Songwriting Quality Standard ve Stage160 Multilingual Songwriting Standard, Stage252 için korunacak kalite tabanıdır. Bu kurallar hikâye kurallarına ek olarak uygulanır; onların yerine geçmez.

1. **Basitlik, basitleştirilmiş/çocuksu anlatım değildir.** Anlaşılır ve doğal dil kullanılmalı; sırf kolay anlaşılır olsun diye çocuk şarkısı dili, aşırı temel kelime dağarcığı, yapay tekrar veya slogan cümlelerine düşülmemelidir.
2. **Reklam jingle'ı / marka sloganı hissi yasaktır.** Şarkı, ürün tanıtımı, kampanya sloganı, reklam metni veya sürekli aynı kısa sloganı tekrarlayan jenerik bir jingle gibi yazılmamalıdır.
3. **Çocuk şarkısı hissi varsayılan olamaz.** Kullanıcı özellikle çocuk şarkısı istemedikçe tekerleme, aşırı basit uyak, mekanik tekrar, yapay neşe ve okul öncesi şarkı kalıpları kullanılmamalıdır.
4. **Kelime seçimi konuya ve müzikal kimliğe uygun olmalı.** Somut, anlamlı, doğal konuşma/şiir dili kullanılmalı; basitlik adına duygu, nüans, karakter sesi ve özgünlük silinmemelidir. Gerektiğinde zengin ama gösterişsiz kelime seçimi yapılmalıdır.
5. **Nakarat akılda kalıcı olmalı, sloganlaşmamalıdır.** Hook konuya özgü, duygusal ve melodik olarak söylenebilir olmalı; ezberletmek için anlamı boşaltan tekrar veya reklam sloganı ritmi kullanılmamalıdır. Tekrar yalnızca dramatik/müzikal işlevi varsa yapılmalıdır.
6. **Her bölüm anlatıya hizmet etmeli.** Kıta, pre-chorus, nakarat, bridge ve outro aynı fikri eş anlamlı kelimelerle döndürmemeli; uygun olduğunda hikâyeyi ilerletmeli, duyguyu derinleştirmeli veya bakış açısını geliştirmelidir.
7. **Zoraki şiirsellik ve yapay edebiyat yok.** Üst üste klişe metaforlar, soyut dolgu, sahte atasözleri, anlamsız büyük laflar, yalnızca kafiye için seçilmiş kelimeler ve doğal olmayan ters dizim kullanılmamalıdır.
8. **Kafiye anlamın hizmetinde olmalı.** Kafiye, ölçü ve ses uyumu anlamı, dilbilgisini, doğal vurguyu veya telaffuzu bozamaz. Türkçede yalnızca aynı eki tekrarlayarak kafiye üretmek yeterli kabul edilmez.
9. **Doğal söylenebilirlik zorunludur.** Her satır seçilen dilin doğal vurgu, nefes, hece/ifade uzunluğu ve telaffuz akışına uygun olmalıdır. Kâğıt üzerinde şiirsel görünen ama şarkı olarak ağızda takılan satır düzeltilmelidir.
10. **Özgün, konuya kök salmış anlatım.** Genel geçer AI kalıpları, konuya bağlanmayan duygusal cümleler, stok metaforlar ve her şarkıda kullanılabilecek jenerik nakaratlar ayıklanmalıdır.
11. **Dil seçilen dilde yazılır.** Sözler önce başka dilde yazılıp çevrilmez. Her dilin kendi deyimleri, sözdizimi, vurgu, şiir geleneği ve doğal kafiye alışkanlıkları korunur. Kullanıcı belirli lehçe/ağız veya gelenek seçtiyse o seçim önceliklidir.
12. **Müzik DNA'sı ve gelenekle uyum.** Seçilen tür, gelenek, bölge ve vokal kimliği söz varlığını ve anlatım biçimini etkileyebilir; ancak seçilmemiş bölgesel klişeler, enstrümanlar, ağızlar veya kültürel ayrıntılar uydurulamaz.
13. **Ad-lib'ler ana sözlerin yerine geçmez.** Ad-lib yoğunluğu duygu, groove, BPM, boşluklar ve vokal düzenine göre belirlenir; her satıra doldurulmaz, stok ünlemlerle tekrara düşülmez ve kullanıcının özel ifadeleri aynen korunur.
14. **Sessiz editör kontrolü.** Çıktıdan önce yapay, klişe, çocuk şarkısı/jingle gibi, anlamsız tekrarlı, zoraki kafiyeli, çevrilmiş gibi duran veya melodik olarak söylenemeyen satırlar iç denetimden geçirilip düzeltilmelidir.

### Kalite kontrolünde ayrı ayrı değerlendirilecek eksenler

- Dil doğallığı ve deyimsel doğruluk
- Kelime dağarcığının konuya uygunluğu ve yeterli nüansı
- Çocuk şarkısı/jingle/slogan hissinden kaçınma
- Klişe ve jenerik AI kalıbı yoğunluğu
- Hook'un özgünlüğü ve anlamlı tekrarı
- Hikâye ilerlemesi ve duygusal mantık
- Kafiye, vurgu, nefes ve söylenebilirlik
- Music DNA, seçilen gelenek ve vokal kimliğiyle uyum

Bu bölüm mevcut Stage159/160 kalite standardını Stage252 için açık ve test edilebilir hale getirir. Kullanıcı özellikle reklam jingle'ı, çocuk şarkısı, tekerleme veya sade çocuk dili isterse bu yasaklar o talep kapsamında uygulanmaz; kullanıcı tercihi esas alınır.

## 10. Stage252 ve sonraki tüm sürümler için değişmez kalite kuralları

Bu bölüm Stage252 (8.1.1) ile başlar ve Stage253, Stage254 ve sonraki bütün Stage sürümlerinde kalıcı proje standardıdır. Yeni faz, sürüm, kaynak paketi, model/prompt yenilemesi, refactor veya arayüz değişikliği bu standardı zayıflatamaz, silemez ya da varsayılan davranıştan çıkaramaz.

- Bu standardın sahibi Stage252 kural belgesidir. Gelecek sürümlerin master progress, kalite standardı, QA/kabul testleri ve oturum devir kayıtlarında bu belgeye açık referans bulunmalıdır.
- Üretim prompt'ları ve ilgili kalite denetimleri, bu standardı yalnızca dokümantasyonda anmakla kalmamalı; gerçek şarkı sözü üretim zincirinde uygulamalıdır.
- Dilin doğal ve anlaşılır olması, kelimelerin basit/çocuksu, yüzeysel veya tekdüze olması anlamına gelmez. Konuya ve anlatıcıya uygun nüanslı, canlı ve özgün ifade tercih edilir.
- Varsayılan çıktı reklam jingle'ı, marka sloganı, kampanya metni, tekerleme veya çocuk şarkısı gibi duyulmamalıdır. Kullanıcı açıkça böyle bir tür/üslup istemedikçe bu estetik üretime sızmamalıdır.
- Nakaratın akılda kalıcılığı slogan tekrarıyla sağlanmamalı; hook şarkının konusu, hikâyesi ve duygusundan doğmalıdır. Tekrar yalnızca müzikal/anlamsal işlevi varsa kullanılmalıdır.
- Kafiye, ölçü, ritim ve ses uyumu anlamı, doğal dilbilgisini, kelime seçimini, vurgu veya telaffuzu bozmamalıdır. Kafiye uğruna anlamsız kelime, devrik/bozuk cümle veya dolgu satırı yazılamaz.
- Her bölüm yeni bir olay, bakış, ayrıntı veya duygusal gelişim sağlamalı; aynı düşünce eş anlamlılarla döndürülmemelidir.
- Şarkı, seçilen dilde doğrudan yazılmalı; başka dilden çevrilmiş gibi duran sözdizimi ve deyimler kullanılmamalıdır. Her dilin kendi doğal şiir, vurgu, kafiye, lehçe ve söyleyiş özellikleri gözetilmelidir.
- Seçilen Music DNA, tür, gelenek ve vokal kimliği korunmalı; kullanıcı seçmediği bölgesel/kültürel klişeler eklenmemelidir.
- Ad-lib ana sözlerin önüne geçmemeli; yoğunluğu bağlama ve müzikal boşluklara göre belirlenmeli, stok ünlemlerle satırlar doldurulmamalıdır.
- Her üretimde teslim öncesi editoryal kalite kontrol yapılmalı; jingle/çocuk şarkısı hissi, yapay basitleştirme, klişe, jenerik AI ifadesi, zoraki kafiye, anlamsız tekrar ve söylenemez satırlar düzeltilmelidir.
- Kullanıcının belirli bir isteği (ör. bilerek çocuk şarkısı veya reklam jingle'ı yazdırması) yalnızca o üretim için açık istisnadır; kalıcı proje standardını değiştirmez. Kullanıcının hikâyesi, konusu, özel ifadeleri ve diğer açık yaratıcı tercihleri korunur.

**Sürüm geçişi şartı:** Her Stage252+ sürümünde değişiklik yapan kişi bu kuralları okuduğunu, koruduğunu ve ilgili runtime prompt/test kapsamını kontrol ettiğini master progress ve handoff dosyasında belirtmelidir. Kuralları etkileyen bir değişiklik ancak kullanıcının açık kararıyla ve kapsamı belgelenerek yapılabilir.


## 11. Runtime uygulama ve doğrulama kaydı — 2026-12-09

- Kalıcı Stage159/160 kalite kuralları artık gerçek client-side `makeLyricsPrompt` üretim prompt'una uygulanıyor; yalnızca dokümantasyon notu değil.
- Prompt, varsayılan üretimde basit/çocuksu dil, reklam jingle'ı, marka sloganı, tekerleme, çocuk şarkısı, mekanik tekrar, jenerik klişe ve zoraki kafiyeyi açıkça engeller. Kullanıcı yalnızca ilgili üretim için açıkça bu üslubu isterse istisna uygulanır.
- Nüanslı ve konuya özgü kelime seçimi, seçilen dilin doğal sözdizimi, söylenebilirlik, bölüm bazlı anlatı ilerlemesi, anlamlı hook ve Music DNA sadakati zorunludur.
- Stage233 regresyon testi bu kuralları prompt çıktısında doğrular. Hedefli regresyonlar 15/15 PASS; JS syntax 8/8 PASS.
- APK, fiziksel cihaz, WebView ve canlı Gemini/Render testleri bu kayıtta NOT TESTED olarak kalır.


## 12. Hikâye seed nedensel tutarlılığı

- Otomatik seed; karakter, mekân, başlatıcı olay, çatışma, dönüm noktası ve final arasında açık nedensel bağ kurmalıdır.
- Karakterin rolü seçilen mekâna makul biçimde ait olmalı; olay mekânın ve karakterin durumundan doğal biçimde doğmalıdır.
- Çatışma, olayın yarattığı sonuç veya baskıdan kaynaklanmalı; dönüm noktası karakterin çatışmayla baş etme biçimini değiştirmeli; final dönüm noktasının doğal sonucu olmalıdır.
- Birbirine bağlanamayan bileşenler yalnızca çeşitlilik uğruna aynı seed'e doldurulamaz. Otomatik seçimde anlamsal/nedensel puanlama kullanılabilir.
- Bu puanlama kullanıcı tarafından açıkça verilen hikâyeyi yeniden yazma yetkisi vermez. Kullanıcı hikâyesi her zaman önceliklidir.
- 32-slot kategori/aşk eşleşmesi, 8 başarılı üretim cooldown'u ve yalnızca başarılı teslimatta bellek/sayaç ilerlemesi değişmezdir.
