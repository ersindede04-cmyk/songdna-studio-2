# MelodiDNA 8.5 — Güncel Ana Kalite Standardı
**Sürüm:** 2026-12-11  
**Uygulama hattı:** Stage256 geliştirme  
**Kaynak önceliği:** Bu belge, MelodiDNA'nın hikâye ve şarkı sözü kalitesi için tek güncel ana standarttır. Eski kalite notları bu belgeyle çelişirse bu belge geçerlidir.  
**Öncelik:** Hikâye doğruluğu, doğallık, özgünlük ve sanatsal şarkı sözü kalitesi. Arayüz ve çeviriler ikincil önceliktedir.

---


## Stage258 ek kararı — nedensel insan hikâyesi

Stage257'nin sentetik olay parçalarını kaldırması ve Gemini'ye yazarlık vermesi gerekliydi ancak yeterli olmadı. Gerçek üretim örnekleri atmosferin ve şiirsel imgelerin oluştuğunu, buna karşılık olayın, karakter motivasyonlarının ve değişimin eksik kalabildiğini gösterdi.

Stage258'de üretim, mevcut tek `POST /api/lyrics` çağrısı içinde şu yaratıcı tasarım disiplinini uygular:
- Önce şarkıya değer katan özgün insani çelişki belirlenir.
- En az bir somut olay, anlamlı karşılaşma, açıklama, keşif veya karar anlatının hareketini sağlar.
- Karakterlerin istekleri, tepkileri ve seçimleri birbirini nedensel olarak etkiler.
- Açılış koşulu ile finaldeki durum arasında anlamlı bir değişim bulunur; bilinçli açık uçlulukta bile çözümsüz kalan mesele belirgin olur.
- Nakarat, başka şarkılara kolayca taşınabilen slogan yerine o hikâyeye özgü duygusal gerçeği taşır.
- Düetlerde ikinci bakış açısı yeni bilgi, itiraz, karar veya duygusal sonuç getirir.
- Hikâye biçimi tek bir üç-perde şablonuna zorlanmaz; tek sahne, itiraf, karşılaşma, sonuç veya daha uzun olay zinciri kullanılabilir.
- Gündelik ayrıntılar ve tabiat imgeleri yasaklanmaz; dekoratif liste hâline gelmemeleri beklenir.
- Music DNA prodüksiyonu yönlendirir; sözlerin içine teknik prodüksiyon terimleri karışmaz.

Bu disiplin Gemini'ye görünür bir hikâye planı yazdırmaz ve yeni bir Gemini çağrısı oluşturmaz. Başarılı üretimi engellemez; kalite denetimi ve kullanıcı kontrollü bölüm düzenleme ilkeleri korunur.

## Stage258 kabul ölçütleri

Kaynak testleri promptun canlı üretim çağrısına bağlı olduğunu, tek API çağrısının korunduğunu, iki çıktı sözleşmesini ve beş uygulama kopyasının eşitliğini doğrular. Bunlar edebî kalite kanıtı değildir. Kalite artışı ancak yeni canlı örnekler farklı temalarda ve Music DNA profillerinde aynı bağımsız ölçütlerle değerlendirildikten sonra kabul edilir.

## 1. Ürünün temel hedefi

MelodiDNA, yalnızca kafiyeli satırlar sıralayan bir araç değil; kullanıcının fikrini, seçtiği müzik DNA'sını ve istediği dili koruyarak inandırıcı bir insan hikâyesini şarkı sözüne dönüştüren yaratıcı bir üretim sistemidir.

Başarı ölçütü süslü kelime sayısı veya yoğun kafiye değildir. Dinleyici, sözlerin arkasında yaşanmış ya da yaşanabilir bir durum, tutarlı insanlar, anlamlı seçimler ve kendine özgü bir anlatıcı sesi hissetmelidir.

**Kalite öncelik sırası:**
1. Kullanıcının niyetine ve verdiği bilgilere sadakat.
2. İnsan doğallığı ve hikâye tutarlılığı.
3. Özgün olay örgüsü, bakış açısı ve anlatıcı sesi.
4. Nitelikli, zarif, yerinde ve akılda kalıcı dil.
5. Duygusal inandırıcılık ve alt metin.
6. Şarkı olarak söylenebilirlik ve seçilen Music DNA ile uyum.

Bir alt sıradaki hedef, üst sıradaki hedefi bozarak iyileştirilemez.

## 2. İnsan hikâyesi ve tutarlılık

Her üretimden önce içsel bir hikâye özeti oluşturulmalıdır. Bu özet en azından şunları belirlemelidir:
- Kullanıcının asıl konusu, amacı ve özellikle korunmasını istediği ayrıntılar.
- Anlatıcı ve bakış açısı; kişiler arasındaki ilişki.
- Olayın nerede ve hangi koşullarda geçtiği (yalnızca gerekiyorsa).
- Ana olay, karakterin bunu yapma nedeni ve olayın sonucu.
- Duygusal başlangıç, değişim ve ulaşılan son durum.
- Kullanıcının açıkça istemediği konu, motif veya anlatım biçimleri.

Şarkı sözleri bu hikâye omurgasını korumalıdır. Her kıta yeni bir nesne veya manzara eklemek yerine hikâyeyi ilerletmeli, karakteri açmalı ya da duyguyu derinleştirmelidir.

- Zaman, mekân, anlatıcı, kişi zamirleri, ilişkiler ve karakterlerin bildikleri kendi içinde tutarlı kalmalıdır.
- Eylemler anlaşılabilir bir nedene dayanmalı; sonuçlar önceki olaylardan doğmalıdır.
- Karakterler yalnızca kafiye veya olay örgüsünü ilerletmek için anlamsız davranmamalıdır.
- Nakarat ana hikâyeden kopmamalı; onu yoğunlaştırmalı, başka açıdan göstermeli veya duygusal özünü taşımalıdır.
- Her hikâye mutlu sonla, kesin çözümle veya dramatik sürprizle bitmek zorunda değildir.
- Kullanıcının verdiği gerçekler, isimler, ilişkiler ve olaylar modelin daha şiirsel görünme isteği uğruna değiştirilemez.

## 3. Doğal ve insan eli değmiş anlatım

- İstenen dilde doğal söz dizimi, doğru deyim, yerinde kelime birlikteliği ve uygun konuşma/yazı kaydı kullanılmalıdır.
- Bir insanın o durumda gerçekten söyleyebileceği, düşünebileceği veya yapabileceği ifadeler tercih edilmelidir.
- Duygu, tekrar tekrar adlandırılmak yerine davranış, seçim, ayrıntı, suskunluk ve sonuçlarla hissettirilmelidir.
- Yapay devrik cümle, sırf kafiye için seçilmiş kelime, sahte atasözü, çeviri kokan ifade ve anlamsız soyut dolgu reddedilmelidir.
- Rastgele eşya, meslek, yer veya gündelik ayrıntı listeleriyle hikâye varmış izlenimi oluşturulamaz. Özellikle aşk ya da kişisel duygu anlatısına, olayla bağı kurulmadan pazar alışverişi, sebze doğrama, bıçak, malzeme ve mutfak işi gibi ayrıntılar serpiştirilemez. Bu kelimeler kendi başlarına yasak değildir; ancak hikâyenin gerçek bir parçası olduklarında kullanılmalıdır.
- Her satırın anlatı, karakter, duygu, imge veya müzikal işlevi olmalıdır. İşlevsiz satır çıkarılmalı ya da yeniden kurulmalıdır.
- Sırf özgün görünmek için ölüm, ihanet, sır, gizem, tesadüf, yeni karakter veya ani olay eklenemez.

## 3A. Gündelik hayatı rapor etmeme ve sanatsal seçicilik

MelodiDNA'nın varsayılan tercihi gündelik rutini anlatmamak, doğrudan hikâyenin özüne ve duygusal/insani anlamına girmektir. Şarkı, karakterin gününü baştan sona kaydeden bir günlük değildir. Fabrika düdüğü, vardiyanın bitmesi, servise binmek ve eve gitmek gibi olaylar çoğu hikâyede hiç yer almamalıdır. Bunları sırf gerçekçilik veya doğallık sağlamak için anlatmak; şarkıyı banal, düz, günlük diliyle yazılmış ve sanatsal açıdan zayıf hâle getirir. Böyle ayrıntılar ancak istisnai olarak, çok az yer kaplayıp güçlü bir edebî anlam, sembolik yük veya anlatı kırılması taşıdığında kullanılabilir.

- Gündelik hayat alanları yasak değildir; fakat üretim bunları kullanmak zorunda da değildir. İlk tercih, rutin eylemleri atlayıp doğrudan karakterin iç çatışmasına, ilişkinin kırılma noktasına, kararına, kaybına, arzusuna veya hikâyenin özgün olayına geçmektir.
- Fabrika, vardiya, düdük, servis, işe gidiş-geliş, eve dönüş, alışveriş ve ev işi gibi rutinler varsayılan sahne veya olay zinciri olarak üretilmemelidir.
- Bu ayrıntılar ancak çok güçlü ve vazgeçilmez bir anlatı işlevi varsa, mümkün olan en az sözcükle kullanılmalıdır. Bir sembol, sessiz bir karşıtlık veya dönüm noktası olabilir; fakat sırf karakterin hayatını gerçekçi göstermek için eklenemez.
- Bir iş gününün başlangıçtan bitişe kronolojik dökümü, tek başına hikâye örgüsü değildir ve şarkı sözüne dönüştürülmemelidir.
- “Gerçek hayatta olabilir” veya “doğal duyulur” ölçütleri tek başına yeterli değildir. Ayrıntı, şarkının sanatsal ve duygusal anlamına belirgin katkı sağlamalıdır.
- Bir ayrıntı çıkarıldığında hikâyenin anlamı, karakteri, gerilimi veya duygusu değişmiyorsa çıkarılmalıdır.
- Doğallık, sıradan olayları olduğu gibi listelemek değil; seçilmiş, gerekli ve anlam yüklü ayrıntılarla inandırıcı bir insan deneyimi kurmaktır.

## 3B. Gündelik ayrıntıyı edebî işleve dönüştürme

Gündelik hayattan bir kişi, meslek, nesne, ses veya mekân şarkıda kullanılabilir; ancak şarkı o unsurun gündelik işleyişini anlatmak zorunda değildir. Ayrıntı, ana duyguya veya hikâyeye bağlandığında edebî bir işleve kavuşur.

- Bir çiçekçi, sevilen kişinin yokluğunu hatırlatan kısa bir karşılaşma olabilir; çiçekçinin dükkânı, işi, müşterileri veya sabah rutini anlatılmak zorunda değildir.
- Bir nesne, mekân veya rastlantısal karşılaşma; özlem, kayıp, umut, pişmanlık, bağlılık ya da karakterin iç çatışması için bir çağrışım taşıyabilir.
- Ayrıntının değeri gündelik hayatta bulunmasından değil, ana duyguya kazandırdığı yeni anlamdan gelir.
- Ayrıntıyı uzun uzun açıklamak yerine, az sözcükle güçlü bir çağrışım kurmak tercih edilir. Dinleyiciye her şeyi anlatmak yerine, anlamı sezebileceği bir alan bırakılmalıdır.
- Şehir, sokak, çiçek, eşya ve insan görüntüleri dekor olarak sıralanmamalı; aynı duygusal eksene bağlanmalı ve anlatıcının iç dünyasını yansıtmalıdır.
- Her imgeyi zorla metafora dönüştürme. Bazı ayrıntılar yalın ve gerçek kalabilir; önemli olan anlatı içindeki yerinin doğal ve anlamlı olmasıdır.
- Referans şarkıların sözleri, özgünlük amacıyla taklit edilmemeli veya yeniden yazılmamalıdır. Buradan alınacak ders, belirli ifadeler değil, gündelik ayrıntının duygusal işleve dönüştürülme yöntemidir.
- **Tek bir duygusal odak korunmalıdır:** Şarkı, ana duygusunu veya insani meselesini belirlemeli; seçilen her karşılaşma, kişi, mekân ve görüntü bu odağı derinleştirmeli ya da hikâyeyi ilerletmelidir. Güçlü bir ayrıntı, ana hikâyenin yerine geçmemeli; onu daha görünür kılmalıdır.
- **Ayrıntıdan duyguya geçiş kurulmalıdır:** Gündelik bir kişi veya karşılaşma, anlatıcının iç dünyasına açılan kısa bir kapı olabilir. Örneğin bir çiçekçinin sevilen kişiyi sorması, çiçekçilik mesleğini anlatmak için değil, yokluğu hissettirmek için kullanılabilir. Bu yaklaşım, örnekteki özgün ifadeleri veya imgeleri kopyalamak anlamına gelmez.
- **Mekân dekor değil, anlatı bağı olmalıdır:** Bir şehir veya semt kullanılıyorsa sokak, kıyı, durak, yapı ve insan görüntüleri turistik liste gibi sıralanmamalıdır. Her görüntü aynı duygusal eksene bağlanmalı; mümkünse mekân, anlatıcının hatırası veya yaşadığı değişimle ilişki kurmalıdır.
- **İmge zinciri tek bir hikâyeye bağlanmalıdır:** Birden fazla ayrıntı kullanılabilir; ancak bunlar bağımsız şiirsel kartpostallar gibi yan yana durmamalıdır. Bir ayrıntı diğerine duygusal, çağrışımsal veya nedensel bir köprü kurmalıdır.
- **Duyguyu açıklamak yerine sezdir:** Dinleyiciye ne hissetmesi gerektiğini tekrar tekrar söyleme. Bir bakış, kısa bir soru, tanıdık bir yer veya küçük bir karşılaşma duyguyu taşıyabiliyorsa uzun açıklamayı azalt. Dinleyicinin kendi anlamını kurabileceği boşluk bırak.
- **Odak testi:** Her kıta için “Bu bölüm ana hikâyenin hangi yönünü derinleştiriyor?” sorusu yanıtlanabilmelidir. Yanıt yoksa bölüm, yalnızca güzel göründüğü için korunmamalıdır.

## 4. Elit ve sanatsal kelime işçiligi

Hedef; gösterişli görünmeye çalışan değil, kelime seçimiyle kendiliğinden güçlü duran bir anlatımdır.

- Genel ve kolaycı ifadeler yerine bağlama tam oturan, anlamı keskinleştiren kelimeler seçilmelidir.
- Bir güçlü ve somut ayrıntı, art arda sıralanmış sıfatlardan değerlidir.
- İmgeler aynı duygu ve hikâye dünyasına hizmet etmeli; birbirinden kopuk şiirsel görüntüler yığılmamalıdır.
- Mecaz, sembol ve benzetme anlaşılır bir duygusal veya anlatısal karşılık taşımalıdır.
- Klişe aşk cümleleri, hazır sosyal medya sözleri, otomatik AI kalıpları ve alışılmış dramatik sloganlar kullanılmamalıdır.
- Dil ne pazar tezgâhı gibi nesne/kelime sıralamalı ne de anlaşılmaz, yapay ve gereksiz ağır olmalıdır. Sorun deniz, yağmur, tabiat, mevsim veya başka bir kelime ailesi değildir; sorun, anlatının duygusuyla ve olay örgüsüyle ilişkisi kurulmayan ayrıntıların doldurma malzemesi yapılmasıdır.
- “Elit” dil; doğal konuşma akışını, karakterin sosyal dünyasını ve şarkının duygusunu bozmadan zarafet üretmelidir.
- Aynı kelime, imge, fiil ve cümle yapısı yakın satırlarda gereksiz yere tekrarlanmamalıdır.

## 5. Özgünlük ve tekrar önleme

Özgünlük yalnızca kelime veya mekân değiştirmek değildir. Yeni hikâyenin temel durumu, olay sırası, ilişki biçimi, bakış açısı, çatışma kaynağı, duygusal hareketi ve bitiş biçimi de farklılaşmalıdır.

Son başarılı üretimlerden kompakt bir anlatı izi tutulabilir:
- ana insan durumu ve olay;
- karakter/ilişki örüntüsü;
- bakış açısı ve anlatıcı;
- baskı veya çatışma kaynağı;
- olayların nedensel sırası;
- anlatı biçimi ve duygusal hareket;
- belirgin sahne ailesi ve bitiş biçimi.

Bu hafıza **yumuşak tekrar önleme sinyalidir**; kullanıcının güncel isteğini asla geçersiz kılamaz. Yalnızca isimleri, eşyaları veya mekânı değiştirip aynı olay örgüsünü yeniden sunmak özgünlük sayılmaz.

Tekrar önleme, doğa ve mekân kelimelerini yasaklayan bir kara listeye dönüşmemelidir. Deniz, yağmur, orman, dağ, nehir, mevsimler ve tabiat imgeleri gerektiğinde tamamen geçerlidir. Kaçınılması gereken şey, aynı olay örgüsünün ve hazır sahne kalıplarının sürekli tekrarıdır. Pazar tezgâhı, rastgele alışveriş veya sebze hazırlama gibi ayrıntılar da yalnızca hikâyeye gerçek bir işlev kattıklarında kullanılmalıdır.

Tema çeşitliliği için 16 temalı konu havuzu ve aşk temasını canlı tutan dönüşümlü düzen korunur: aşk dışı bir tema üretiminden sonra sıradaki uygun üretimde aşk teması tercih edilir. Bu düzen katı bir kural değildir; kullanıcının açık konusu, özel isteği veya seçtiği tema her zaman önceliklidir. Aynı aşk kalıbı farklı kelimelerle tekrar edilmemelidir.

## 6. Şarkı sözü zanaatı ve söylenebilirlik

- Sözler şiir olarak okunmanın yanında seçilen ritim ve vokal içinde doğal biçimde söylenebilmelidir.
- Hece yoğunluğu, vurgu, kelime uzunluğu, nefes aralığı, ünlü/ünsüz akışı ve cümle melodisi birlikte değerlendirilmelidir.
- Kafiye yardımcı araçtır; anlamı, doğal sözdizimini veya hikâyeyi yönetemez.
- Her satırın ritmik yapısı aynı olmak zorunda değildir; kontrollü çeşitlilik ve müzikal akış gözetilmelidir.
- Nakarat güçlü, hatırlanabilir ve şarkının ana fikrine bağlı olmalıdır; yalnızca tekrar edilen genel bir slogan olmamalıdır.
- Kıta, ön nakarat ve nakarat işlevleri birbirinden ayrılmalı; bölüm etiketleri hikâyenin yerine geçmemelidir.
- Müzikal uyum gerekçesiyle karakter, olay, zaman veya kullanıcı niyeti değiştirilemez.

## 7. Çok dilli üretim

Şarkı doğrudan istenen dilde yazılmalıdır; önce Türkçe/İngilizce düşünüp sonra çevrilmiş gibi üretilmemelidir. Her dil için doğal söz dizimi, deyimler, kültürel bağlam, vurgu, hece ritmi, kafiye alışkanlığı ve vokal akışı o dile özgü değerlendirilmelidir. Türkçe hece/kafiye şablonu diğer dillere dayatılamaz. Kullanıcı lehçe veya ağız belirtirse saygıyla uygulanmalı; yapay karikatüre dönüştürülmemelidir.

## 8. Music DNA ile ilişki

- Kullanıcının seçtiği ana Music DNA birincil ve bağlayıcıdır.
- İkincil tarzlar ve prodüksiyon teknikleri yalnızca katman olabilir; ana DNA'yı başka türe çeviremez.
- Geleneksel müzik dünyası modern pop/trap klişelerine; modern DNA da gerekçesiz folklorik dile zorlanamaz.
- Diction, hece yoğunluğu, vurgu, cümle uzunluğu ve enerji seçilen groove/vokal sunumuna uymalıdır.
- Music Fit puanı gerçekçi ve bağımsız olmalıdır; diğer kalite alanlarındaki yüksek puan onu yükseltmemelidir.

## 9. Bağımsız kalite denetimi

Aşağıdaki alanlar birbirinden bağımsız puanlanmalıdır:
1. Kullanıcı niyetine ve hikâye gerçeklerine sadakat.
2. Dil doğallığı ve ana dil akıcılığı.
3. Olay örgüsü, nedensellik ve iç tutarlılık.
4. Özgünlük ve yapısal çeşitlilik.
5. Karakter inandırıcılığı ve duygusal derinlik.
6. Sanatsal kelime seçimi, imge disiplini ve klişe kontrolü.
7. Söylenebilirlik ve Music DNA uyumu.

Her olumsuz değerlendirme mümkünse somut satır, ifade veya olay kanıtına bağlanmalıdır. Tek bir genel puan, alan puanlarının yerine geçemez; yüksek bir alan diğerini yapay biçimde yükseltemez. Otomatik metrikler tek başına sanatsal kalite kararı veremez. LLM denetimi insan değerlendirmesinin yerine geçen kesin hakem olarak sunulamaz.

**Denetim tavsiye niteliğindedir.** Düşük puan üretimi durduramaz, başarılı sözleri silemez veya otomatik tam şarkı yeniden yazımını başlatamaz.

## 10. Düzenleme güvenliği

- Varsayılan akış: üret → denetle → kullanıcıya bulguyu göster.
- Otomatik tam şarkı yeniden yazımı yapılmaz.
- Kullanıcı seçerse yalnızca seçilen satır/bölüm ve dilbilgisi için gereken en küçük bağlam düzenlenir.
- Düzenleme, seçilmeyen bölümlerin tamamını, hikâyeyi, karakterleri, olayları, anlatıcıyı ve dili korur.
- Somut bir kusur yoksa metne dokunulmaz.
- Önce doğal kelime/ifade düzeltmesi; daha kapsamlı yeniden kurma yalnızca kullanıcının seçtiği bölümde ve gerektiğinde yapılır.

## 11. Zorunlu test ve kabul ölçütleri

Her kalite değişikliği şu senaryolarla sınanmalıdır:
- Aynı geniş tema için tekrarlı üretimde yapısal olarak farklı hikâyeler.
- Kullanıcı tarafından verilen kişi, olay, ilişki, bakış açısı ve yasakların korunması.
- Karakter motivasyonu, zaman çizgisi, bilgi tutarlılığı ve neden-sonuç denetimi.
- Nakaratın ana hikâyeyle bağlantısı.
- Zoraki kafiye, yapay devriklik, bağlamsız eşya/yemek/işlem listesi ve klişe sahne tespiti; buna karşılık anlamlı deniz, yağmur ve tabiat imgelerinin yanlışlıkla engellenmemesi.
- Zarif kelime seçiminin doğallığı bozmaması.
- En az bir geleneksel ve bir modern Music DNA senaryosu.
- Türkçe dışındaki dillerde doğrudan ve doğal üretim.
- Düşük kalite puanında dahi başarılı üretimin engellenmemesi.
- Denetimin metni değiştirmemesi; hedefli düzenlemenin yalnızca seçilen bölümü değiştirmesi.
- Styles ve Lyrics çıktılarının mevcut sözleşmesinin korunması.
- Android paket kimliği, uygulama kimliği, çalışan API ve Render üretim akışının korunması.

Testler yalnızca tek örnekle değil, farklı istemlerle tekrarlı çalıştırılmalı; mümkün olduğunda çiftli insan tercihi ve uzman değerlendirmesiyle kalibre edilmelidir. Başarısız test, kod veya sözleşme düzeyinde açıkça raporlanmalıdır.

## 12. Sürüm ve kapsam yönetimi

- Stage256 aktif geliştirme hattıdır; Stage254 çalışan kaynak tabanıdır.
- Render tarafında Stage252 tek onaylı backend referansı ve korunacak uyumluluk tabanıdır. Tüm backend geliştirme, düzeltme ve doğrulamalar Stage252 esas alınarak yapılır.
- Render servisleri, API anahtarları, Android paket kimliği ve çalışan üretim akışı doğrulanmadan değiştirilmez.
- Hikâye ve söz kalitesi birinci önceliktir. UI yenileme ve 14 arayüz dilinin tamamlanması sonraki aşamadır.
- Yeni özellik eklemek, mevcut çalışan üretimi bozma pahasına yapılamaz.
- Bir geliştirme “tamamlandı” sayılmadan önce kaynak entegrasyonu, ilgili testler ve mümkünse Android derleme doğrulanmalıdır. Yalnızca dokümantasyon veya test planı, motor geliştirmesi olarak raporlanamaz.

## 13. Araştırma dayanağı ve yöntem

Güncel araştırmalar, uzun anlatıda olay/karakter tutarlılığı, kullanıcı niyetine sadakat, yapısal özgünlük ve değerlendirme protokolünün şeffaflığının ayrı ayrı ele alınması gerektiğini gösteriyor. Bu nedenle MelodiDNA; ayrıntılı hikâye omurgası, nedensel kontrol, kanıta dayalı bağımsız puanlama ve tekrarlı test yaklaşımını benimser.

- EACL 2026, *Text-to-Text Automatic Story Generation: A Survey*: https://aclanthology.org/2026.eacl-srw.39/
- ACL 2026 Findings, *Lost in Stories: Consistency Bugs in Long Story Generation by LLMs*: https://aclanthology.org/2026.findings-acl.410/
- ACL 2023, *DOC: Improving Long Story Coherence With Detailed Outline Control*: https://nlp.cs.berkeley.edu/pubs/Yang-Klein-Peng-Tian_2023_DOC_paper.pdf

Bu kaynaklar doğrudan ürün kodu veya hazır kalite garantisi değildir; tasarım ve test yaklaşımını bilgilendiren araştırmalardır.
