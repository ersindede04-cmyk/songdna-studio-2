# MelodiDNA 8.5.6 (Stage262) — Toplu Gerçek Kullanıcı Şarkı Test Raporu

- **Sürüm:** 8.5.6
- **Stage:** 262 — Story Progression
- **Rapor türü:** Altı bağımsız gerçek kullanıcı örneğinin toplu editoryal değerlendirmesi
- **Ek örnek:** 1 adet; ana altı test ortalamasına dahil değildir
- **Değerlendirme temeli:** Kullanıcının uygulamadan paylaştığı ilk Gemini şarkı sözleri
- **Önemli sınır:** Bu rapor teknik CI sonucunu değil, şarkı sözlerinin editoryal kalitesini değerlendirir. Puanlar nitelikli insan editoryal değerlendirmeleridir; nesnel/istatistiksel benchmark iddiası taşımaz.

## 1. Yönetici özeti

Altı bağımsız ilk üretimin ortalaması **6,15/10** olarak hesaplanmıştır. En güçlü boyut duygu aktarımıdır (**6,83**). En fazla geliştirme gerektiren boyutlar özgünlük (**5,75**), nakaratın ayırt ediciliği (**5,80**) ve Türkçenin doğallığıdır (**5,82**).

Ana sorun yalnızca birkaç kötü dize değildir. Şarkılar çoğu zaman duyguyu doğrudan söylemekte, fakat onu inandırıcı bir insan davranışı, olay, seçim veya sonuç üzerinden yaşatamamaktadır. İkinci kıta ilk kıtanın hikâyesini ilerletmek yerine aynı duyguyu başka kelimelerle tekrar edebilmektedir. Şarkıda öne çıkarılan nesne ve ayrıntılar (bilet, not, defter, anahtar, eski fotoğraf gibi) sonradan anlamlı bir karşılık bulmadan unutulabilmektedir. Bazı dizeler de dilbilgisel olarak kurulmuş görünse bile Türkçede doğal bir anlam taşımamakta veya dinleyicinin zihninde net bir görüntü oluşturmamaktadır.

**Sürüm hükmü:** Bu altı örnek, Stage262'nin yaratıcı yönlendirmesinin tek başına hedeflenen profesyonel şarkı yazarlığı standardını henüz güvenilir biçimde sağlayamadığını gösteriyor. Bu, teknik derleme veya entegrasyon başarısızlığı anlamına gelmez; ayrı bir yaratıcı kalite bulgusudur.

## 2. Puanlama yöntemi

Her şarkı ilk Gemini çıktısı üzerinden yedi ayrı ölçütte değerlendirilmiştir:

1. Hikâye tutarlılığı ve ilerlemesi
2. Duygu aktarımı
3. Özgünlük
4. Türkçenin doğallığı
5. Sanatsal anlatım
6. Akış ve söylenebilirlik
7. Nakarat / hook gücü

Bir ölçütteki puan diğer ölçütleri otomatik olarak yükseltmez. Sonradan yapılan veya yapılabilecek LYRICMIND düzenlemeleri ilk Gemini puanını geriye dönük değiştirmez. Bu test döngüsünde LYRICMIND sonrası düzenlenmiş metinlere ait karşılaştırmalı puanlar sağlanmadığından böyle bir iyileşme iddiası kurulmamıştır.

## 3. Altı bağımsız testin ayrıntılı değerlendirmesi

### Test 1 — Baba ve kuşaklar arası miras
- **Music DNA / tempo:** Organic Afro House, 105 BPM
- **Konu:** Babanın geçmişi, bıraktığı izler ve çocuğun kendi yoluna çıkması
- **İlk Gemini puanı:** **6,5/10**
- **Ölçütler:** Hikâye 6,5 · Duygu 7,2 · Özgünlük 6,2 · Türkçe 5,8 · Sanatsal anlatım 7,0 · Akış 6,5 · Hook 6,0

**İşe yarayan taraflar**
- Babanın eski ceketindeki koku üzerinden açılan başlangıç, soyut bir “baba sevgisi” cümlesinden daha kişisel ve duyusal bir giriş sunuyor.
- “O bir liman inşa etti, ben denize açıldım” dizesi kuşaklar arası farkı kısa ve anlaşılır biçimde kuruyor.
- Duygusal çekirdek dinleyiciye ulaşabilecek nitelikte.

**Eksikler ve nedenleri**
- İkinci kıtada anlatıcıya yeni bir olay, keşif veya karar yaşatılmıyor; düşünceler soyut düzeyde kalıyor.
- “Sandım ki dünyayı sadece ben keşfettim sanılırdı” ifadesi doğal Türkçe akışına sahip değil; cümle anlamı ilk dinleyişte netleşmiyor.
- Ağaç/kök/dal/tohum ile liman/deniz/yol/ayak izi imgeleri aynı şarkıda çoğalıyor. Bir ana imge seçilip diğerleri onun hizmetinde kullanılmalı.
- “Hay ve hey” kullanımı doğal bir anlam veya müzikal gerekçe taşımıyor; kafiye/ünlem doldurması izlenimi veriyor.
- “En derin emir” ifadesi Türkçede doğal değil ve baba-çocuk ilişkisini açıklamak yerine yapaylaştırıyor.
- Final, açılıştaki ceketin kokusu fikrine geri dönüyor fakat bu dönüş yeni bir anlam veya dramatik karşılık üretmiyor.

**Geliştirme ihtiyacı:** Miras fikri, anlatıcının babasının yaptığı somut bir şeyi kendi hayatında tekrar ettiği veya ondan farklı bir seçim yaptığı küçük ama belirleyici bir olayla gösterilmeli. Final bu olaya bağlanmalı.

### Test 2 — “Kırık Bardak ve Kahkaha”
- **Music DNA / tempo:** Melodic Trap / Emotional Trap / R&B, 105 BPM
- **Konu:** İlk karşılaşmada çayın dökülmesi, mahcubiyet ve birlikte gülmek
- **İlk Gemini puanı:** **6,3/10**
- **Ölçütler:** Hikâye 6,5 · Duygu 7,0 · Özgünlük 6,0 · Türkçe 5,8 · Sanatsal anlatım 6,5 · Akış 6,5 · Hook 6,0

**İşe yarayan taraflar**
- İlk karşılaşmadaki sakarlık, şarkıya doğal bir olay ve görsel başlangıç sağlıyor.
- Mahcubiyetin birlikte gülmeye dönüşmesi sıcak, insani bir ilişki zemini kuruyor.
- Erkek/kadın vokal karşılıklı söyleyişine elverişli bir fikir var.

**Eksikler ve nedenleri**
- “Kaşığın sesi biraz fazla bozuk” ifadesi bağlamda neyin bozuk olduğunu açıklamıyor; nesneye yüklenen nitelik anlamsal olarak belirsiz.
- “Sanki düşüyoruz bir tuzağa” olayın hafif ve komik tonuyla uyuşmayan, dışarıdan eklenmiş dramatik bir söz.
- “Kusurlarımız bizim evimiz” ve “iki farklı deniz” gibi dizeler sahnenin özgün ayrıntılarını bırakıp genel romantik metaforlara yöneliyor.
- “Kendimden bir parça çalmam”, “çok sevdiğim için susuyorum”, “düşeriz en komik dizelere” ve “benim yanımda eğil” ifadeleri doğal anlam ve söyleyiş bakımından sorunlu.
- İkinci kıtada menü ve insanların gülmesi gibi yeni ayrıntılar beliriyor; fakat bunlar sahnenin ilerlemesine veya ilişkinin değişmesine yeterince bağlanmıyor.
- Köprü ilk karşılaşmadaki kazayı tekrar ediyor; finalde ilişkinin geldiği yeni nokta hissedilmiyor.

**Geliştirme ihtiyacı:** Komik ilk olayın ardından karakterlerin birbirine yaklaşmasını gösteren ikinci bir küçük davranış veya konuşma kurulmalı. Nakarat, genel aşk cümlesi yerine bu iki kişinin yalnızca kendilerine ait ortak şakasını taşımalı.

### Test 3 — Uzak şehirlerde süren arkadaşlık
- **Music DNA / tempo:** Modern Trap / Drill, 105 BPM
- **Konu:** Eski dostlar, birlikte atlatılan zor günler ve farklı şehirlere savrulmak
- **İlk Gemini puanı:** **5,9/10**
- **Ölçütler:** Hikâye 5,8 · Duygu 6,5 · Özgünlük 5,2 · Türkçe 6,2 · Sanatsal anlatım 6,0 · Akış 6,2 · Hook 5,5

**İşe yarayan taraflar**
- Eski ceket ve unutulmuş anahtar gibi nesneler ortak geçmişi somutlaştırabilecek ayrıntılar.
- “Seninle çizdiğimiz rotalar şimdi tozlu raflarda” geçmişe dönük bir bağ kuruyor.
- Köprüde erkek/kadın karşılıklı konuşma fikri müzikal açıdan kullanılabilir.

**Eksikler ve nedenleri**
- Ateş başında yaşandığı ima edilen zor dönem, belirli bir olay veya davranışla anlatılmıyor; dinleyici ne yaşandığını öğrenemiyor.
- “İki yarım cümleyiz”, “kopuk bağ” ve “aynı kalp çarpıyor” gibi ifadeler dostluğa özgü bir hikâye kurmuyor; kolayca başka bir aşk şarkısına da taşınabilir.
- Nakarat “Dostluk dediğin, geçilen tüm o zor yollardan” düşüncesini başlatıyor ancak tamamlanmış, akılda kalan bir cümleye dönüşmüyor.
- Köprü ve final, iki arkadaşın bugünkü ilişkisini değiştiren bir karşılaşma, telefon, karar veya eylem sunmuyor.
- Drill kimliği yalnızca etiket düzeyinde kalıyor; ritmik yoğunluk ve vokal tavrı sözlerin hece yapısına belirgin biçimde yansımıyor.

**Geliştirme ihtiyacı:** Geçmişte birlikte atlatılan tek bir özgün olay seçilmeli; bugünkü uzaklıkla bu olay arasında anlamlı bir bağ kurulmalı. Nakarat dostluğu tanımlamak yerine iki arkadaşın paylaştığı somut bir anı veya sözü taşımalı.

### Test 4 — Sessizce büyüyen romantizm
- **Music DNA / tempo:** Emotional Trap / Melodic Rap / Cloud Rap, 105 BPM
- **Konu:** Bilet, aynı köşe, kahve ve kitaba bırakılmış not üzerinden gelişen sessiz yakınlık
- **İlk Gemini puanı:** **5,7/10**
- **Ölçütler:** Hikâye 5,8 · Duygu 6,3 · Özgünlük 5,5 · Türkçe 4,8 · Sanatsal anlatım 6,2 · Akış 5,8 · Hook 5,5

**İşe yarayan taraflar**
- Eski bilet, aynı köşe ve kitaptaki “Okurken beni hatırla” notu, şarkıya özgü bir romantik anlatı kurabilecek güçlü malzemeler.
- Sessiz yakınlık fikri seçilen müzikal atmosferle uyumlu.

**Eksikler ve nedenleri**
- “Huzun” yazımı/anlamı belirsiz; “bu bana en güzel kot” ifadesi ise anlamlı bir Türkçe dize oluşturmuyor.
- “Sıradan bir günün kalbinde açtık bu yolla”, “huzurunla doluyor bu hesap” ve “dünyanın tüm gürültüsünü seninle yok etmeden” gibi dizeler doğal söyleyişe sahip değil veya anlamı açık değil.
- Kitaba bırakılan not hikâyede önemli bir ayrıntı olarak tanıtılıyor ama sonrasında karşılık bulmuyor.
- İkinci kıta ilk kıtanın olayını ilerletmiyor; köprüde cümle kuruluşları bozuluyor.
- Final, bu iki kişinin hikâyesinden doğan özel bir sonuç yerine genel romantik ifadelerle kapanıyor.

**Geliştirme ihtiyacı:** Dil doğallığı için üretim sonrası yalnızca yazım kontrolü değil, bağlam içinde anlam ve günlük Türkçe söyleyiş denetimi gerekli. Notun okunması, yanıtlanması veya yanlış anlaşılması gibi bir olay şarkının dramatik omurgasını oluşturabilir.

### Test 5 — Usta ve çırak: emeğin aktarılması
- **Music DNA / tempo:** Melodic Rap / Hip-Hop / R&B, 105 BPM
- **Konu:** Ustanın emeği, zanaat ve çırağa aktarılan insanî miras
- **İlk Gemini puanı:** **6,4/10**
- **Ölçütler:** Hikâye 6,5 · Duygu 7,0 · Özgünlük 5,8 · Türkçe 6,5 · Sanatsal anlatım 6,8 · Akış 6,2 · Hook 6,0

**İşe yarayan taraflar**
- Yarım kalmış çizim ve çırağın ustayı izlemesi, kuşaklar arası aktarım için görsel bir başlangıç sunuyor.
- “Ona neyi anlatmalı? İşin sırrını mı, yoksa yorgunluğunu mu?” sorusu temanın insanî tarafına yaklaşıyor.
- Ustanın yalnızca teknik bilgi değil, emeğin bedelini de aktarması fikri değerli.

**Eksikler ve nedenleri**
- Zanaatın ne olduğu belirgin değil; bu nedenle aletler, malzeme, işin sesi ve ustanın hareketleri gibi şarkıya özgü ayrıntılar oluşmuyor.
- Çırak sahneye giriyor ama ustayla gerçek bir etkileşim yaşamıyor; soru sormuyor, hata yapmıyor, bir şey öğrenmiyor veya bir seçimde bulunmuyor.
- “Dünya dönüyor ama ben yerimde durmuşum”, “kırılsa da sessizce toparlanan” ve “her vuruşta biraz daha ben oluyorum” gibi satırlar genel ve tanıdık.
- “Kendi sesimi bulmaya çalışış” doğal Türkçe değil.
- Final çırağın öğrendiği veya kendi başına yaptığı bir işle ustanın etkisini birleştirmiyor.

**Geliştirme ihtiyacı:** Önce zanaatın kendisi belirlenmeli; ardından usta-çırak arasında küçük bir gerçek iş anı yazılmalı. Çırağın yaptığı hata, ustanın müdahalesi ve çırağın sonunda kendi başına tamamladığı iş, hikâyeyi doğal biçimde ilerletebilir.

### Test 6 — Uzun ilişkide yeniden birbirini bulmak
- **Music DNA / tempo:** Boom Bap / Soul Hip-Hop / Melodic Rap, 105 BPM
- **Konu:** Aynı evde rutine kapılmış çiftin eski fotoğraf ve unutulmuş defter aracılığıyla birbirini yeniden keşfetmesi
- **İlk Gemini puanı:** **6,1/10**
- **Ölçütler:** Hikâye 6,2 · Duygu 7,0 · Özgünlük 5,8 · Türkçe 5,8 · Sanatsal anlatım 6,5 · Akış 6,2 · Hook 5,8

**İşe yarayan taraflar**
- Uzun ilişkinin gündelik rutini anlaşılır bir başlangıç noktası.
- Eski fotoğraf ve unutulmuş defter, geçmişle bugünü birleştirebilecek somut anlatı araçları.
- İki ayrı vokal bakış açısı ilişkiyi karşılıklı anlatmaya elverişli.

**Eksikler ve nedenleri**
- “Ben de o satırda öldüm” ifadesi şarkının genel tonuna göre aşırı ve bağlamı belirsiz.
- “Hayallerin kıyısına atladım” doğal bir Türkçe imge değil.
- “Sensin o aradığım nefesi” dilbilgisel ve anlamsal olarak aksıyor.
- “Yeni aşkın kokusu” gibi ifadeler ilişkinin yıllar içinde biriken özgün ayrıntılarını genel romantik kalıba indiriyor.
- Defter hikâyede tanıtılıyor ancak içinde ne yazdığı veya neden önemli olduğu açıklanmıyor.
- Kadın vokalin kıtası defter ayrıntısını devralıp anlamlandırmıyor; iki bakış açısı arasında dramatik bağ zayıf.
- Final, çiftin somut bir davranışla birbirine yeniden yaklaşmasını göstermiyor.

**Geliştirme ihtiyacı:** Defterdeki gerçek bir cümle veya eski bir plan ortaya çıkarılmalı. Çift bu ayrıntı üzerinden konuşmalı ya da birlikte küçük bir şey yapmalı. “Yeniden sevmek” ilan edilmek yerine davranışla duyurulmalı.

## 4. Altı testin toplu puanları

| Ölçüt | Ortalama |
|---|---:|
| Hikâye tutarlılığı ve ilerlemesi | **6,22** |
| Duygu aktarımı | **6,83** |
| Özgünlük | **5,75** |
| Türkçenin doğallığı | **5,82** |
| Sanatsal anlatım | **6,50** |
| Akış ve söylenebilirlik | **6,23** |
| Nakarat / hook | **5,80** |
| **Altı şarkının genel ortalaması** | **6,15/10** |

Şarkı bazlı ilk üretim puanları: **6,5 · 6,3 · 5,9 · 5,7 · 6,4 · 6,1**.

## 5. Ortak hata analizi ve olası kök nedenler

### 5.1 Duygu var, yaşanmış olay eksik
Duygu puanı diğer boyutlardan yüksek olsa da karakterlerin ne yaptığı, ne söylediği, neyi riske attığı veya hangi küçük kararı verdiği çoğu şarkıda yeterince görünmüyor. Duygu çoğunlukla doğrudan ifade ediliyor. Dinleyiciye duyguyu kendi başına keşfedeceği bir sahne bırakılmıyor.

### 5.2 İkinci kıta gerçek ilerleme sağlamıyor
Verse 2 sıklıkla ilk kıtanın duygusunu yeniden anlatıyor. Yeni bilgi, tepki, sonuç, hatıra veya bakış açısı değişimi düzenli biçimde oluşmuyor. Bölüm isimleri ve biçimsel şema tek başına hikâye ilerlemesi sağlamıyor.

### 5.3 Tanıtılan ayrıntılar karşılıksız kalıyor
Bilet, kitap notu, eski fotoğraf, defter, anahtar ve yarım çizim gibi ayrıntılar merak uyandırıyor fakat daha sonra olay örgüsünde kullanılmıyor. Bu, şarkıda kurulup ödenmeyen anlatı vaatleri oluşturuyor.

### 5.4 Özgün sahne genel metaforlarla kayboluyor
Kişiye ve olaya ait ayrıntılar ilerleyen bölümlerde deniz, yol, kalp, sessizlik, gölge, ev, yarım cümle gibi kolay taşınabilir kalıplara bırakılıyor. Metafor sayısı arttıkça ana imgenin etkisi azalıyor ve imgeler birbirleriyle yarışıyor.

### 5.5 Türkçe doğallığı yalnızca yazım denetimi değildir
Bazı satırlar kelime düzeyinde Türkçe görünse de cümle olarak doğal değil, anlam bakımından belirsiz veya yanlış sözcük ilişkileri kuruyor. “Daha şiirsel” olma çabası, anlaşılır ve söylenebilir Türkçenin önüne geçmemeli.

### 5.6 Nakarat şarkıya özel bir kimlik taşımıyor
Nakaratlar çoğunlukla temayı özetliyor; şarkının karakterlerine, olayına veya ayrıntısına ait bir cümle üretmiyor. Bazıları yarım kalıyor veya kolay hatırlanacak net bir merkez sunmuyor.

### 5.7 Finalde değişim ilan ediliyor, kazanılmıyor
Final bölümleri “artık değiştim”, “yeniden bulduk” gibi sonuçları söyleyebiliyor; ancak bu sonuca yol açan olay veya davranış önceden gösterilmediği için kapanış yeterince hak edilmiş hissettirmiyor.

### 5.8 Müzik DNA'sı ile söz prosodisi arasındaki bağ
Özellikle Drill örneğinde seçilen müzik kimliğinin ritmik karakteri sözlerin hece yapısına ve vokal akışına yeterince yansımıyor. Stil etiketlerini prompta yazmak, sözlerin o groove üzerinde doğal çalışacağını garanti etmiyor.

## 6. Sonradan gelen ek örnek — ana ortalamaya dahil değildir

### “BAŞARIYI TATMAK”
- **Music DNA / tempo:** Turkish Pop / Slow 4/4 / Turkish Folk Groove / Melodic Pop, 105 BPM
- **Konu:** Başarı, kişisel fedakârlık, yalnızlık ve zirvede kendini kaybetmek
- **Ek örnek puanı:** **6,4/10**
- **Ölçütler:** Hikâye 6,5 · Duygu 7,2 · Özgünlük 5,8 · Türkçe 6,0 · Sanatsal anlatım 6,8 · Akış 6,3 · Hook 6,0

**Güçlü satırlar**
- “Kendimi kendimden biraz daha uzaklaştırdım”
- “Kazandım derken, kaybettim kendimi”
- “Sahne ışıkları söndüğünde / Kendi gölgenle yalnız kalmak”

**Eksikler**
- “Sanki yavaşça dökülüyor her bir harf” ifadesi bağlamda neyin döküldüğünü açıklamıyor; imge ile olay arasında bağ eksik.
- “Tanımıyor beni, yüzümdeki bu çizgileri” ifadesinin öznesi ve anlamı net değil.
- “Zirve dediğin yer, ne kadar yalnız olmalı” doğal söyleyişe sahip değil.
- Zirve, gölge ve sessizlik imgeleri kullanılıyor fakat başarı uğruna ödenen bedeli gösteren belirli bir olay yok.
- Finalde kişisel bir anı veya davranış üzerinden kapanış kurulmamış.

**Geliştirme ihtiyacı:** Başarının bedeli soyut yalnızlık cümleleriyle değil, anlatıcının kaçırdığı bir aile anı, yerine getiremediği bir söz veya artık geri alamadığı bir seçim gibi somut bir olayla gösterilmeli.

**İstatistik kuralı:** Bu örnek altı bağımsız test tamamlandıktan sonra geldiği için ana ortalamaya katılmamıştır. Altı testin genel ortalaması **6,15/10 olarak kalır**. Ek örnek yalnızca nitel bulguları destekleyen ayrı bir gözlem olarak saklanır.

## 7. Bir sonraki geliştirme için öncelik sırası

Bu öncelikler yaratıcı rehberdir; katı şablon veya her şarkıya zorunlu olay örgüsü dayatması değildir. Şarkının biçimi, türü, anlatıcısı ve kullanıcının verdiği hikâye korunmalıdır.

### P0 — Şarkının merkezinde yaşayan, somut bir insan hikâyesi
- Konunun içinden doğal bir olay, davranış, karar veya karşılaşma bul.
- Karakterleri meslek etiketi veya tema başlığı olarak kullanma; istekleri, alışkanlıkları, çelişkileri ve ilişkileri olsun.
- Duyguyu açıklamak yerine mümkün olduğunda davranış, diyalog ve sonuç üzerinden göster.
- Kullanıcının verdiği özel olayları, isimleri, ilişkileri ve hariç tutulan konuları koru.

### P0 — Bölümler arasında gerçek ilerleme
- Verse 1 bir durum veya sahne kursun.
- Verse 2, ilk kıtayı tekrar etmek yerine yeni bilgi, tepki, sonuç, hatıra veya değişen bakış açısı getirsin.
- Köprü her şarkıda zorunlu bir sürpriz veya çatışma yaratmasın; varsa anlamlı bir perspektif değişimi sağlasın.
- Final, daha önce kurulan ayrıntı veya olayın anlamlı karşılığını versin.

### P0 — Doğal Türkçe ve anlamsal bütünlük
- Her satır bağlam içinde tek başına anlaşılır olmalı.
- Kelimeler yalnızca kafiye için seçilmemeli; doğal söz dizimi ve doğru anlam ilişkileri korunmalı.
- Şiirsellik, anlaşılmazlık veya yapay tamlama pahasına üretilmemeli.
- Söylenişte vurgu, hece akışı ve nefes noktaları seçilen groove ile kontrol edilmeli.

### P1 — Özgünlük ve klişe kontrolü
- Şarkının ana imgesini belirle; diğer imgeler bu ana fikri desteklesin.
- Genel metaforları ve sık kullanılan romantik/duygusal sloganları azalt.
- Aynı sahne, nesne, mekân, olay, başlık ve nakarat kalıplarını üretimler arasında tekrar etme.
- Özgünlük yalnızca alışılmadık kelime kullanmak değildir; kişiye özgü ayrıntı ve beklenmedik ama inandırıcı insan davranışıdır.

### P1 — Şarkıya özgü, akılda kalıcı hook
- Nakarat şarkının olayından veya karakterinden doğmalı.
- Kısa, doğal, tekrar edilebilir ve anlamı tamamlanmış olmalı.
- Sadece temayı özetleyen genel cümlelerden kaçın.
- Hook'un melodik tekrar içinde rahat söylenebilirliği kontrol edilmeli.

### P1 — Müzik DNA'sı ve vokal akışı
- Seçilen ana Music DNA korunmalı.
- Hece yoğunluğu, vurgu, iç kafiye, duraklar ve vokal tavrı türe uygun olmalı.
- İkincil etkiler ana DNA'yı başka türe dönüştürmemeli.

### P2 — Son editoryal denetim
- İlk taslak tamamlandıktan sonra satır satır anlam, dil doğallığı, hikâye sürekliliği, imge tutarlılığı, hook ve söylenebilirlik denetlensin.
- Sorunlu satırlar işaretlensin; tüm şarkıyı gereksiz yere yeniden yazmak yerine en küçük gerekli düzeltme tercih edilsin.
- Denetim düşük puan nedeniyle ilk üretimi bloke etmesin.
- LYRICMIND veya başka bir düzenleme uygulanırsa ilk taslak ve düzenlenmiş metin ayrı saklanıp ayrı puanlansın.

## 8. Sonraki sürüm test protokolü

1. Aynı yedi ölçüt sonraki sürümde de kullanılacak.
2. Her yeni sürüm için altı bağımsız ilk üretim değerlendirilecek.
3. Tekrar gönderilen veya aynı metnin varyasyonu olan örnekler bağımsız test sayılmayacak.
4. Altı test tamamlanmadan sürüm geneli başarı hükmü verilmeyecek.
5. Altı testin ortalaması ve ölçüt ortalamaları önceki sürümle karşılaştırılacak.
6. LYRICMIND sonrası düzenlemeler varsa ayrı değerlendirilecek; ilk Gemini puanı değiştirilmeyecek.
7. Her sürüm için tek bir toplu rapor yayımlanacak; test başına ayrı GitHub raporu oluşturulmayacak.

## 9. Sonuç

Stage262 / MelodiDNA 8.5.6 için ana altı test **6,15/10** ortalama vermiştir. Duygu aktarımında belirgin bir potansiyel bulunmasına rağmen profesyonel şarkı yazarlığı standardını aşağı çeken temel sorunlar; somut olay eksikliği, ikinci kıtada ilerleme kurulamaması, karşılıksız bırakılan ayrıntılar, genel metaforlara kaçış, doğal olmayan Türkçe ve şarkıya özel hook eksikliğidir.

Bir sonraki geliştirme bu bulguları doğrudan hedeflemelidir. Öncelik daha fazla bölüm, daha fazla metafor veya daha uzun prompt üretmek değil; daha inandırıcı insan davranışlarıyla ilerleyen, ayrıntılarını unutmayan, doğal Türkçe konuşan ve yalnızca o şarkıya ait bir nakaratı bulunan sözler yazdırmaktır.
