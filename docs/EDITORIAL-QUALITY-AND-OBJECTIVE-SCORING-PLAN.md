# MelodiDNA — Editoryal Kalite ve Objektif Puanlama Geliştirme Planı

**Belge türü:** Onaylanmış geliştirme yönü / uygulama öncesi plan  
**Hedef:** Bir sonraki kalite odaklı sürüm  
**Durum:** Plan GitHub'a kaydedildi; bu belge tek başına motor kodunun değiştirildiği veya yeni sürümün tamamlandığı anlamına gelmez.  
**Bağlayıcı kaynak:** `docs/GENERAL-SONGWRITING-AND-EDITORIAL-QUALITY-STANDARD.md`

## 1. Ana karar

Bir sonraki sürümün odağı yeni hikâye/tema çeşitliliği üretmek değil, mevcut hikâye çeşitliliğini koruyarak söz yazarlığı ve editoryal değerlendirme kalitesini yükseltmektir.

Stage302–303 ile geliştirilen insan merkezli hikâye çeşitliliği, olay örgüsü farklılığı, anlamsal tekrar azaltma ve yumuşak motif soğutma korunacaktır. Bu mimariyi yeniden tasarlamak, tema döngüsünü daraltmak veya eski nesne merkezli anlatı kalıplarına dönmek bu çalışmanın kapsamı dışındadır.

İki eşit derecede önemli sonuç hedeflenir:

1. Üretim, önceki başarılı sürümlerde yakalanan doğal, yaşayan Türkçe ve türüne uygun söz yazarlığı seviyesini yeniden kazanmalı veya aşmalıdır.
2. Editoryal motorlar, birbirlerinin sonuçlarından etkilenmeden gerçek kaliteyi, somut kanıtlarla ve kalibre edilmiş ölçütlerle puanlamalıdır.

## 2. Korunacak mevcut yetenekler

- Stage302–303 insan merkezli hikâye çeşitliliği ve semantik farklılaştırma.
- 16 aşk dışı / 16 eşleştirilmiş aşk temalı döngü ve kullanıcı özel hikâyesinin otomatik konseptten ayrı tutulması.
- Nesne ve mekânların yasaklanmaması; yalnızca hikâyeye gerçek katkı sağladığında kullanılması.
- Birincil Music DNA'nın belirleyici olması; ikincil etiketlerin yalnızca katman oluşturması.
- Türlere göre değişen şiirsellik, kelime seçimi, cümle yapısı ve vokal akışı.
- Düşük puanın ilk üretimi engellememesi.
- Tam şarkı otomatik yeniden yazımının ve motif tespitinden doğan ek Gemini çağrısının kullanılmaması.
- Doğal kelime değiştirme ve kullanıcının seçtiği bölüm için Gemini ile düzenleme akışı.

## 3. Söz yazarlığı kalitesinde hedeflenen iyileştirmeler

### 3.1 Yaşayan Türkçe

- Güncel, doğal, idiomatik ve dilbilgisi doğru Türkçe.
- Çeviri kokan, yapay, devrikliği anlamsızlaşan veya yalnızca kafiye için kurulmuş dizelerin azaltılması.
- Her satırın tek başına ve şarkının anlatısı içinde anlaşılır olması.
- Kelime seçiminin karaktere, bağlama, duyguya ve birincil Music DNA'ya uyması.
- Anlam ve doğal söyleyişin kafiye, gösterişli kelime veya metafordan önce gelmesi.

### 3.2 Music DNA'ya göre anlatım

Tek tip şiirsellik veya tek tip kelime dağarcığı uygulanmayacaktır.

- Melodik/duygusal profiller: doğal sanatsal anlatım, seçici ve özgün imgeler, duygusal derinlik.
- Pop: akıcı, açık, melodik ve hatırlanabilir ifade.
- Modern Rap/Trap/Drill: çağdaş, doğrudan, ritmik ve karakterli dil; yapay edebî süslerden kaçınma.
- Organik Rap: samimi, gerçekçi, konuşma diline yakın fakat etkili anlatım.
- Anadolu/geleneksel profiller: seçilen geleneğin anlatım tavrı, kültürel bağlamı ve müzikal söyleyişi.
- Diğer profiller: yalnızca doğrulanmış birincil Music DNA rehberliği; belirsiz/fused profillerde gelişigüzel tür varsayımı yapılmaması.

### 3.3 Şarkı yazarlığı ve yapı

- Karakter, motivasyon, olay ve sonuç arasındaki nedensel bağ.
- Kıtaların aynı fikri tekrar etmek yerine yeni bilgi, eylem veya duygusal gelişim sunması.
- Şarkıya özgü, merkezî fikri olan ve hatırlanabilir nakarat.
- Zorlanmış kafiye yerine doğal kafiye; uygun hece, vurgu, nefes ve vokal cümlesi.
- Gereksiz metafor, klişe, açıklayıcı duygu cümlesi ve dekoratif nesne envanterlerinin ayıklanması.

## 4. Bağımsız editoryal değerlendirme motorları

Her motor yalnızca kendi sorumluluk alanını puanlar. Bir motorun yüksek puanı başka bir motorun düşük puanını yükseltemez; genel puan da alt puanları geriye dönük değiştiremez.

| Boyut / motor | Bağımsız sorumluluk |
|---|---|
| Dil doğallığı | Güncel Türkçe, deyimsel kullanım, dilbilgisi, doğal söyleniş |
| Anlam açıklığı | Satırların açık anlamı, zamir/referans netliği, semantik tutarlılık |
| Hikâye ve özgünlük | İnsanî durum, olay/ilişki farklılığı, klişe ve tekrar riski |
| Nedensel bütünlük | Olayların nedeni-sonucu, kıtalar arası ilerleme |
| Karakter inandırıcılığı | Motivasyon, davranış, ilişki ve tepki tutarlılığı |
| Duygusal etki | Duygunun inandırıcılığı ve özgün aktarımı |
| Nakarat | Merkezî fikir, şarkıya özgülük, hatırlanabilirlik |
| Kafiye ve vokal akışı | Kafiye doğallığı, hece, vurgu, nefes ve metinsel söylenebilirlik |
| Music Fit | Birincil Music DNA, BPM/groove ve türün dil tavrıyla uyum |
| Yapısal kalite | Bölümlerin işlevi, bütünlük ve gereksiz tekrar |

Bu boyutların mevcut kodda kaç ayrı uygulama olarak bulunduğu inceleme aşamasında doğrulanmalıdır. Bu tablo istenen sorumluluk ayrımını tanımlar; henüz motorların kodda bu ayrımla uygulandığı iddiası değildir.

## 5. Objektif puanlama ve kalibrasyon

### 5.1 Ortak 1–10 ölçek çerçevesi

| Aralık | Genel anlam |
|---|---|
| 1–2 | Çok ciddi ve yaygın kusurlar; temel işlev yerine gelmiyor |
| 3–4 | Zayıf; belirgin ve tekrarlanan kusurlar |
| 5–6 | Kısmen işlevsel; önemli düzeltme gerektiren sorunlar |
| 7–8 | İyi; genel olarak başarılı, ancak açıkça tanımlanabilen kusurlar var |
| 9 | Çok güçlü; ilgili boyutta küçük ve sınırlı kusurlar |
| 10 | İstisnai; ilgili boyutta belirgin kusur saptanmıyor ve referans standardı karşılıyor |

Bu aralıklar puan kotası değildir. Her boyut için ayrıca kendi alanına özgü davranışsal örnekler ve sınır örnekleri hazırlanmalıdır. 9–10 puanlar sırf dağılımı güzelleştirmek için verilmemeli; fakat yapay bir puan kotası da konulmamalıdır.

### 5.2 Kanıta dayalı puan

Her motor aşağıdakileri üretmelidir:

- Sayısal puan.
- Puanı destekleyen somut satır/bölüm kanıtı.
- Bulunan kusurun türü ve önem derecesi.
- Puan kaybının kısa gerekçesi.
- Sorun yoksa neden yüksek puan verildiğinin açıklaması.
- Değerlendirme kapsamı dışında kalan unsurların açıkça belirtilmesi.

Bir motor yalnızca genel izlenimle puan vermemelidir. Örneğin dil doğallığı motoru, hikâyenin duygusal gücünü gerekçe göstererek dil puanını yükseltemez.

### 5.3 Kalibrasyon doğrulaması

- Her boyut için 1–10 seviyelerini temsil eden etiketli örnekler hazırlanmalı.
- Sınır örnekleri ve belirgin hata örnekleri değerlendirilmelidir.
- Aynı metnin tekrarlı değerlendirmelerinde puan oynaklığı ölçülmelidir.
- Puanlar ile hata açıklamaları arasında tutarlılık aranmalıdır.
- Puan dağılımı raporlanmalı; 7–9 bandına yığılma incelenmeli, fakat yalnızca dağılım uğruna puan düşürülmemelidir.
- Bir boyuttaki kusurun başka boyuta sızması için çapraz etki testleri yapılmalıdır.
- Genel ortalama alt puanları maskelememeli; kritik zayıf boyutlar ayrıca görünür olmalıdır.

### 5.4 Genel puan

Genel puan yalnızca açıkça belgelenmiş bir birleştirme yöntemiyle hesaplanmalıdır. Boyut puanlarını birbirine telafi ettiren keyfî bonus/ceza mekanizması kullanılmamalıdır. Genel puan her zaman boyut puanları ve gerekçelerle birlikte gösterilmelidir. Ağırlıklar, veri ve kalibrasyon incelemesi tamamlanmadan varsayılarak değiştirilmemelidir.

## 6. Test ve doğrulama planı

1. Stage301'in önceki başarılı şarkı benchmark'ı referans olarak korunur.
2. Stage303'ün hikâye çeşitliliği davranışı ayrı regresyon testleriyle korunur.
3. Aynı birincil Music DNA ve benzer istek koşullarıyla eşleştirilmiş üretimler hazırlanır.
4. Eski/yeni üretimler mümkün olduğunca kör değerlendirilir.
5. Farklı Music DNA gruplarında doğal dil, anlam, hikâye, nakarat, akış ve Music Fit ayrı ayrı puanlanır.
6. Her motor için tekrar edilebilirlik, kanıt kalitesi ve çapraz puan etkisi test edilir.
7. Puan kalibrasyonu için insan değerlendirmeleriyle karşılaştırma yapılır; Türkçe dil uzmanı/ana dil konuşuru incelemesi gerektiği yerde ayrıca kaydedilir.
8. Metin üzerinden doğrulanamayan ses performansı, gerçek groove veya dinleyici etkisi kesinmiş gibi puanlanmaz; ses testi ayrı kanıt olarak tutulur.
9. Regresyon testleri Stage302–303 çeşitliliğinin ve mevcut kullanıcı düzenleme akışının bozulmadığını doğrular.

## 7. Değişmez üretim ve güvenlik sınırları

- Düşük editoryal puan ilk şarkı üretimini engellemez.
- Düşük puan nedeniyle otomatik tam şarkı yeniden yazımı yapılmaz.
- Motif tespiti yeni Gemini çağrısı veya tam şarkı tekrar üretimi tetiklemez.
- Kullanıcı seçimi olmadan seçilmiş bölüm düzenleme yapılmaz.
- Hikâye motoru kalite standardını geçersiz kılamaz.
- Bu çalışma Render Stage252, backend servisleri, API sözleşmesi, sırlar, ortam değişkenleri veya dağıtım ayarlarını değiştirmez.
- Android uygulama kimliği `com.songdna.studio` korunur.

## 8. Uygulama sırası ve kabul ölçütleri

### Aşama A — Kod ve prompt denetimi
Mevcut üretim zinciri, aktif prompt bileşenleri, tüm puanlama motorları, birleştirme mantığı ve runtime mirror'ları incelenir. Her motorun gerçek sorumluluğu ve veri bağımlılıkları haritalanır.

### Aşama B — Dil kalitesinin iyileştirilmesi
Doğal Türkçe, anlam, nedensellik, karakter, tür uyumu, nakarat ve söylenebilirlik hataları kaynaklarına göre düzeltilir. Hikâye çeşitliliği koduna müdahale edilmez.

### Aşama C — Puanlama kalibrasyonu
Her motor için ölçüt, örnek çıpalar, kanıt formatı ve bağımsızlık testleri uygulanır. Genel puan davranışı şeffaflaştırılır.

### Aşama D — Kontrollü karşılaştırma
Stage301 referansı ile yeni üretimler eşleştirilir. Kalite artışı hem insan değerlendirmesi hem motor puanlarıyla doğrulanır.

### Aşama E — Regresyon ve paketleme
Otomatik testler, runtime mirror eşitliği, Android Gradle 8.9/SDK35/Java17 paketleme ve uygulama kimliği doğrulanır.

### Kabul koşulları
- Hikâye çeşitliliği Stage303 seviyesinin altına düşmez.
- Doğal Türkçe ve editoryal kalite, önceki başarılı referans seviyesine ulaşır veya onu aşar.
- Puanlar somut kanıta dayanır ve motorlar arasında çapraz etki bulunmaz.
- Aynı girdide puanlama tutarlılığı kabul edilebilir seviyededir.
- Düşük puan üretimi engellemez ve tam şarkı otomatik yeniden yazımı geri gelmez.
- Android paket kimliği ve mevcut üretim iş akışı korunur.
- Render Stage252'de değişiklik yapılmaz.

## 9. Şu anki durum

Bu belge planı ve kabul ölçütlerini kaydeder. Bu commit ile uygulama kodu, promptlar veya puanlama motorları değiştirilmiş değildir. Kod denetimi ve uygulama ayrı bir geliştirme aşamasıdır.
