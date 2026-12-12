# Stage270–279 Komut Denetimi ve Stage280 Alternatif Deney Tasarımı

Tarih: 2026-12-12  
İncelenen kaynak: `stage270-natural-songwriting-craft` → `stage279-hybrid-songwriting-core`  
Çalışma dalı: `stage280-genre-prompt-experiments`  
İnceleme yöntemi: Her aşamanın gerçek uygulama betiği, prompt metni, test dosyası ve kalite raporu incelendi.

## 1. Kesin bulgular

1. Stage270–279 geliştirme dalları GitHub'da mevcut; her aşamanın gerçek uygulama betiği ve odak testi incelendi.
2. Stage270–276 döneminde kalite talimatları katman katman büyütüldü. Stage276 raporunda, örnek bir üretim bağlamında temel prompt ve yedi yazarlık katmanı toplam **50.350 karakter** olarak ölçüldü. Bu token sayısı değildir.
3. Stage277, yalnızca Organic Afro House için kısa bir söz rehberi seçerek eski yığın yaklaşımını değiştirdi. Diğer düşük puanlı profiller sonraki karşılaştırmaya kadar eski çok katmanlı yapıda bırakıldı.
4. Stage278, Afro House kısa rehberine Stage270 kalite çekirdeğini ve insan hikâyesi yaklaşımını ekledi; diğer profillerin eski yığınını korudu.
5. Stage279, Afro House'u değiştirmedi; Modern Trap/Drill ile Melodic/Emotional Trap için ek katmanlar yazdı. Melodic Rap/Hip-Hop/R&B ve Turkish Pop değişmeden bırakıldı.
6. Stage279 odak testleri 11/11 geçti; tarihsel test paketi 241 testte 196 başarılı, 45 başarısız sonuç verdi. Bunlar kod testleridir, şarkı kalite ölçümü değildir.
7. Stage279 için aynı brieflerle yapılmış kör/eşleştirilmiş gerçek şarkı testi ve doğrulanmış kalite ortalaması bulunamadı.

## 2. Aşamaların gerçek yaklaşımı ve sonuç sınırı

| Aşama | Gerçekte uygulanan yöntem | Gerçek kalite verisi | Denetim sonucu |
|---|---|---|---|
| Stage270 | Doğal cümle, anlam, neden-sonuç, bölüm ilerlemesi, nakarat çıpası, başlık, düet ve söylenebilirlik için kapsamlı 13 maddelik yazarlık protokolü; mevcut lyrics çağrısına eklendi. | 6 şarkı, 7.25/10 | Güçlü temel; fakat sonraki katmanlar eklendikçe aynı ilkeler tekrarlandı. |
| Stage271 | Stage270'in üzerine ayrı ve ayrıntılı doğal kullanım, sade anlam, dekoratif dolgu, detay gerçekliği, Verse 2 ve hook protokolü eklendi. | 6 şarkı, 7.03/10 | Ortalama Stage270'in 0.22 puan altında. Daha fazla kuralın kalite artışı sağlamadığı görüldü; aynı brieflerle kontrollü test değildi. |
| Stage272 | Stage271 katmanı kaldırılıp yerine daha kompakt kanıta dayalı refinement getirildi; Stage270 çekirdeği korundu. | 6 şarkı, 7.18/10 | Stage271'e göre +0.15; Stage270'in 0.07 altında. Kısaltma toparlanma sağladı, fakat kaliteyi 8+ seviyesine taşımadı. |
| Stage273 | Stage272 refinement'ı değiştirildi; doğal dil, hook, rap/drill anti-slogan, Afro döngüsel form ve en küçük onarım hedeflendi. | Ayrı güvenilir puan seti yok | Daha hedefli bir yaklaşım; gerçek şarkı sonucu kaydedilmedi. |
| Stage274 | 8+ hedefli, geniş kapsamlı yaratıcı üretim standardı: insan gerçeği, açık konu alanı, form farkındalığı, tür uyumu ve bağımsız kalite boyutları. | 7 şarkı, 7.04/10 | Hedef yükseltildi ancak ölçülen örnek ortalaması hedefe ulaşmadı. |
| Stage275 | Stage274 yerine kanıta dayalı zanaat protokolü: düz anlam, doğal ses, rol ötesi karakter, nedensellik, hook, kafiye disiplini ve seçici editörlük. | Doğrulanmış ayrı puan seti yok | Ayrı bir gerçek üretim sonucu bulunmuyor. |
| Stage276 | Stage275'e ek olarak tür profilleri ve dil/prozodi kontrolleri eklendi; Afro, Melodic Rap/Trap ve Drill için özel yönergeler tanımlandı. | 6 şarkı, 6.73/10 | Bu dönemin en düşük kaydedilmiş grup ortalaması. Gerçek çalışma zamanı promptu 50.350 karaktere ulaşmıştı. |
| Stage277 | Afro House için 1.500 karakterden kısa, groove ve vokal tekrarına odaklı rehber; diğer profiller eski yığın olarak korundu. | Afro House için tek 7.5 referans; sürüm ortalaması yok | Kısaltma umut verici tek örnek verdi; A/B/C aynı brief testi tamamlanmadı. |
| Stage278 | Afro House'ta kısa yaratıcı rehber + Stage270 kalite çekirdeği + insan hikâyesi; diğer profiller aynen korundu. | Doğrulanmış Stage278 puan seti yok | Yaratıcı yaklaşım ile kalite çekirdeğini birleştirdi; fakat gerçek sonuç verisi yok. |
| Stage279 | Afro House aynen korundu; Modern Trap/Drill ve Melodic/Emotional Trap'e odaklı ek rehber eklendi; diğer profiller korundu. | Doğrulanmış Stage279 puan seti yok | Odak testleri promptun doğru seçildiğini doğruladı; Gemini çıktısının kalitesini doğrulamadı. |

### Kaydedilmiş şarkı ortalamaları

| Sürüm | Şarkı sayısı | Ortalama |
|---|---:|---:|
| Stage270 | 6 | 7.25 |
| Stage271 | 6 | 7.03 |
| Stage272 | 6 | 7.18 |
| Stage273 | — | Ölçülmedi |
| Stage274 | 7 | 7.04 |
| Stage275 | — | Ölçülmedi |
| Stage276 | 6 | 6.73 |
| Stage277 | — | Sürüm ortalaması yok |
| Stage278 | — | Ölçülmedi |
| Stage279 | — | Ölçülmedi |

Bu gruplar aynı brief, dil, tempo, vokal ve üretim koşullarında eşleştirilmiş deneyler değildir. Ortalama farkları tek başına nedensel sürüm etkisi sayılmaz.

## 3. Düşük puanlarda tekrar eden kusurlar

- Doğal konuşma dilinden uzak tamlamalar, yanlış kelime birliktelikleri ve zorlama söz dizimi.
- Bir fikri taşıyan belirgin olay veya insan davranışı yerine genel sloganlar.
- Şarkıya özel nakarat cümlesi yerine başka şarkılara da taşınabilecek ifadeler.
- Meslek veya sembolik rolün karakterin yerini alması.
- Kıtaların aynı duyguyu yeniden söylemesi; olay, düşünce veya bakış açısının ilerlememesi.
- Afro House'ta uzun kıtaların döngüsel groove'a gereksiz yük bindirmesi veya tekrarın anlam kazanmaması.
- Drill'de sertlik ve punchline beklentisinin anlatıcıyı klişeye sürüklemesi.
- Melodic Rap/Hip-Hop'ta rap akışı ile melodik nakaratın doğal biçimde ayrışmaması.
- Talimatların çok sayıda benzer “yapma/denetle/onar” maddesiyle büyümesi.

## 4. Başarısız veya yetersiz kalmış yöntem örüntüleri

Bunlar tek başına her kusurun kesin sebebi değildir; kaynak kod ve test verilerinden görülen risklerdir.

1. **Talimat ekleyerek kaliteyi artırma:** Stage270 üzerine Stage271, ardından başka refinement katmanları eklendi. Tekrarlanan kısıtlar yaratıcı odağı dağıtabilir.
2. **Bir katmanı değiştirip toplam yükü koruma:** Stage272 ve Stage273 bir önceki katmanı değiştirdi; ancak sonraki aşamalarda diğer geniş katmanlar tekrar eklendi.
3. **Bütün türlere ortak kontrol listesi uygulama:** Aynı hikâye, bölüm ve hook beklentileri döngüsel dans müziği ile anlatı odaklı rapta farklı sonuç verebilir.
4. **Sadece bir zayıf türe kısaltma uygulama:** Stage277/278 Afro House'u sadeleştirdi; Modern Trap/Drill ve Melodic Rap tarafındaki uzun yığın aynı anda çözülmedi.
5. **Kısa promptu tek örnekle doğrulama:** 7.5'lik Afro House örneği umut vericidir ama aynı briefle A/B/C tekrarı olmadan yöntemin üstünlüğünü kanıtlamaz.
6. **Prompt varlığını kalite kanıtı sayma:** Stage279 testleri yönergelerin doğru seçildiğini kontrol etti; gerçek şarkı çıktısını puanlamadı.
7. **Hook'u sadece “özgün ve akılda kalıcı” diye tarif etme:** Bu hedef doğru olsa da modele şarkıya özgü düşünceyi nasıl bulacağı konusunda yeterli yaratıcı mekanizma sunmuyor.

## 5. Stage280 için yeni, daha önceki yığınlardan farklı deneyler

Başarılı mevcut promptlar **A kontrolü olarak aynen korunur**. B ve C yeni alternatiflerdir; hiçbirisi gerçek şarkı karşılaştırması yapılmadan varsayılan üretime alınmaz.

### Organic Afro House

- **A — Mevcut Stage279/278 komutu:** Hiç değiştirilmeden kontrol grubu.
- **B — Motif-öncelikli döngü:** Önce parçanın taşıyacağı tek kısa vokal fikri bulunur. Ana motif, anlamı değiştiren 2–3 varyasyonla ilerler. Çağrı-cevap yalnızca seçilen vokal rolleri ve anlam ilişkisi uygunsa kullanılır. Uzun pop kıtası veya zorunlu hikâye yoktur.
- **C — Mikro-sahne → döngü:** Brief gerçekten bir yaşanmış an içeriyorsa tek bir küçük davranış/karar seçilir. Bu an kısa bir vokal cümlesine dönüştürülür; tekrarlar aynı cümleyi boşça çoğaltmak yerine duygusal anlamını değiştirir. Hikâye yoksa uydurulmaz.

### Modern Trap / Drill

- **A — Mevcut Stage279 komutu:** Hiç değiştirilmeden kontrol grubu.
- **B — Ses/konuşma ritmi öncelikli:** Anlatıcının brief'e özgü konuşma biçimi ve düşünce akışı kurulur. Satır uzunlukları ve duraklar bu sesin doğal ritminden çıkar. Punchline zorunlu değildir; güçlü satır, anlatıcının çelişkisinden veya kararından doğar.
- **C — Gerilim ve sonuç mimarisi:** Şarkı, brief uygunsa gözlem → baskı/çelişki → seçim → sonuç akışıyla kurulur. Bu bir olay örgüsü zorunluluğu değildir. Nakarat, şarkının özgül düşüncesini kısa biçimde taşır. Kafiye ve sertlik, anlamdan sonra gelir.

### Melodic Rap / Hip-Hop / R&B

- **A — Mevcut Stage279/278 komutu:** Hiç değiştirilmeden kontrol grubu.
- **B — Kadans-öncelikli yazım:** Kıta, doğal konuşma ritmiyle ve değişken yoğunlukla kurulur. Nakarat daha açık, uzun nefesli ve melodik bir düşünceye dönüşür. Rap-melodi ayrımı sabit hece sayısıyla değil, cümle uzunluğu, vurgu ve sesli harf akışıyla sağlanır.
- **C — İlişki ve bakış açısı hareketi:** Karakteri meslek veya etiket yerine ilişki, davranış, hafıza, çelişki veya karar üzerinden tanımla. İkinci kıta ilk kıtaya yeni bir bakış açısı veya sonuç ekler; nakarat bu ilişkinin yalnızca bu şarkıya ait cümlesini taşır.

## 6. Başarılı profillerin korunması

- 7+ kanıtlı örnekleri bulunan Melodic Trap, Emotional Trap ve Turkish Pop gibi profillerin mevcut komutları karşılaştırma yapılmadan değiştirilmez.
- Stage279'un Melodic/Emotional Trap'e eklediği yeni katman, geçmişteki başarılı komutun kendisiyle karıştırılmaz. Yeni katmanın korunması veya kaldırılması aynı brieflerle test edilmelidir.
- Bir profilin tek bir düşük puanı, o profilin bütün komutunu başarısız ilan etmek için yeterli değildir.
- Başarılı komutun orijinal metni ayrı arşivlenir; deney varyantı ayrı dosyada tutulur.

## 7. Deney protokolü

1. Her zayıf profil için A/B/C aynı brief, dil, BPM, vokal rolleri, model ve üretim koşullarıyla çalıştırılır.
2. Her varyant için tek çıktı nihai karar sayılmaz; her briefte en az üç bağımsız tekrar hedeflenir.
3. Varyant isimleri puanlayıcıdan gizlenir.
4. Doğal dil, anlam/tutarlılık, karakter, özgünlük, hook, flow/prozodi ve tür uyumu ayrı puanlanır.
5. Bir boyutun yüksek puanı başka bir boyuttaki düşüşü gizlemez.
6. Yeni yöntem, yalnızca aynı profilde tekrarlı testlerde mevcut A kontrolünü geçerse seçilir.
7. Ses dosyası yoksa gerçek vokal, melodi, miks ve prodüksiyon başarısı iddia edilmez.
8. Yeni alternatifler henüz deney tasarımıdır; gerçek model üretimi ve kör puanlama yapılmadan “başarılı” ilan edilmez.

## 8. Ürün koruma sınırları

- Music DNA, Styles, BPM, groove, enstrümanlar, enerji, aranje, vokal rolleri ve kullanıcı seçimleri değiştirilmez.
- Çalışma yalnızca söz üretim komutlarına yöneliktir.
- Tek mevcut lyrics API isteği, Styles + Lyrics çıktısı korunur.
- Ek planlayıcı/API çağrısı, puan kapısı, üretim engeli veya otomatik tam şarkı yeniden yazımı eklenmez.
- Varsayılan dal, Render ve üretim dağıtımı ayrıca açıkça onaylanmadan değiştirilmez.
