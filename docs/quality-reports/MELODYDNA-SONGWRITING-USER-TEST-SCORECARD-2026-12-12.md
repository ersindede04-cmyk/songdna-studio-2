# MelodiDNA — Şarkı Sözü Kullanıcı Testleri ve Editoryal Puanlama

**Tarih:** 12 Aralık 2026  
**Kapsam:** Bu oturumda paylaşılan altı farklı şarkı sözü örneği  
**Amaç:** MelodiDNA'nın şarkı yazarlığı kalitesini aynı ölçütlerle izlemek; tekrarlayan kusurları geliştirme ve regresyon testlerine dönüştürmek.

> **Önemli yöntem notu:** Bu puanlar, paylaşılan metin ve Suno Styles açıklaması üzerinden yapılan editoryal değerlendirmelerdir. Gerçek ses kaydı, melodi, vokal performansı veya dinleyici testi ölçümü değildir. Söylenebilirlik/müzikal uyum puanı bu nedenle söz ve tarif edilen düzenleme üzerinden tahminidir. Puanlar otomatik kalite motorunun çıktısı olarak sunulmamalıdır.

## 1. Sabit değerlendirme ölçütleri

Her farklı şarkı altı ölçütte 10 üzerinden değerlendirilir:

1. **Hikâye ve tutarlılık:** Olay, duygu ve bölümler birbirini mantıklı biçimde izliyor mu?
2. **Doğal Türkçe:** Cümleler doğal, anlaşılır ve dilbilgisi bakımından doğru mu?
3. **Karakter ve yaşanmışlık:** Kişiler, davranışlar ve somut ayrıntılar inandırıcı mı?
4. **Duygusal etki:** Dinleyicide sahici ve tutarlı bir duygu oluşturuyor mu?
5. **Nakarat ve özgünlük:** Nakarat hatırlanabilir mi; şarkıya özgü bir kimliği var mı?
6. **Söylenebilirlik ve müzikal uyum:** Hece akışı, vurgu ve ifade seçilen türün vokal yaklaşımına uygun mu?

Puanlama ilkeleri:
- Uyak, ritim veya şiirsel görünüm; anlam bozukluğunu telafi etmez.
- Aynı duygunun tekrar edilmesi, hikâyenin ilerlemesi sayılmaz.
- Her kıta yeni olay, bilgi, duygu veya bakış açısı eklemelidir.
- Somut ve özgün ayrıntılar, genel/geçer metaforlarla gereksiz yere değiştirilmemelidir.
- Düşük puan üretimi engellemek için değil, editoryal iyileştirme alanlarını göstermek için kullanılır.
- Aynı sözlerin yalnızca farklı bir müzik promptuyla yeniden paylaşılması yeni bir şarkı testi sayılmaz.

## 2. Test sonuçları

| # | Müzik türü / şarkı | Hikâye | Türkçe | Karakter | Duygu | Nakarat / özgünlük | Müzikal uyum | Genel |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | Organic Afro House — Kuşaklar arası miras | 7.5 | 6.5 | 8.0 | 8.0 | 6.5 | 7.5 | **7.4** |
| 2 | Melodic Trap — İlk buluşma ve sakarlık | 7.5 | 7.0 | 8.0 | 8.0 | 7.5 | 7.5 | **7.6** |
| 3 | Modern Trap / Drill — Dostluk ve dayanışma | 6.5 | 5.5 | 7.0 | 7.0 | 7.0 | 7.5 | **6.8** |
| 4 | Emotional Trap — Sessiz ve yerleşik sevgi | 8.0 | 7.5 | 8.5 | 8.5 | 7.5 | 7.5 | **7.9** |
| 5 | Melodic Rap / Hip-Hop — Zanaatkârın hayatı | 7.0 | 6.0 | 7.5 | 7.0 | 6.5 | 7.0 | **6.7** |
| 6 | Turkish Pop — Gözlerindeki Yabancı | 7.5 | 6.0 | 7.5 | 7.5 | 7.0 | 7.0 | **7.1** |

### Genel istatistik

- **Farklı şarkı sayısı:** 6
- **Puan toplamı:** 43.5
- **Aritmetik ortalama:** **7.25 / 10**
- **En yüksek puan:** 7.9 — Emotional Trap
- **En düşük puan:** 6.7 — Melodic Rap / Hip-Hop
- **Tekrar testi:** Zanaatkâr şarkısının aynı sözlerle farklı bir Melodic Rap promptu altında tekrar sunulan versiyonu 6.7 olarak aynı puanı aldı; yeni şarkı olarak ortalamaya eklenmedi. Bu, puan tutarlılığı kontrolüdür.

## 3. Şarkı bazında temel bulgular

### Test 1 — Organic Afro House: Kuşaklar arası miras (7.4/10)
**Güçlü:** Babanın nasırlı elleri, eski sandık, annenin aynası ve dokumalı şal gibi somut aile ayrıntıları.  
**Sorunlar:** “Öbürü küllerinden sönük”, “sanki bir anısal” gibi doğal olmayan ifadeler; soyut “kökler/gölgeler/sırlar” sözlerinin nakaratta yoğunlaşması.  
**Geliştirme hedefi:** Aile hikâyesinin somut ayrıntılarını koruyup yapay dili düzeltmek; nakaratı daha özgün ve kolay hatırlanır kılmak.

### Test 2 — Melodic Trap: İlk buluşma (7.6/10)
**Güçlü:** İki kişinin sakarlıkları üzerinden yakınlaşması; erkek-kadın vokal değişiminin konuya uygunluğu; “Biz birbirimizde kaldık” ana fikri.  
**Sorunlar:** “Dirlik” gibi bağlama uymayan sözcükler; ikinci kıtanın ilk kıtadaki sakarlık ve gülüşme fikrini tekrarlaması.  
**Geliştirme hedefi:** İkinci kıtada buluşma sonrasındaki yeni bir olay veya duygusal gelişme anlatmak.

### Test 3 — Modern Trap / Drill: Dostluk ve dayanışma (6.8/10)
**Güçlü:** Eski dostların yeniden bir araya gelmesi ve birbirine destek olması fikri.  
**Sorunlar:** “Kördüğüm yüzü”, “her fırtına bir gün delil”, “dik dur ve sol” gibi anlamı bozuk dizeler; yeniden bir araya gelme nedeninin belirsizliği; sloganlaşan nakarat.  
**Geliştirme hedefi:** Uyak/ölçü uğruna anlam bozulmasını önlemek; şarkıyı başlatan somut olayı ve karakterlerin ihtiyacını belirginleştirmek.

### Test 4 — Emotional Trap: Sessiz sevgi (7.9/10)
**Güçlü:** Unutulmuş kitap, kurumuş yaprak, çaydanlık ve mutfak telaşı gibi yaşanmışlık hissi veren ayrıntılar; yakınlıktan korkudan güvene geçişi anlatan bridge.  
**Sorunlar:** “Gölge gibi değil, güneş gibi” karşılaştırması, “kendiliğinden” tekrarları, bağın “ağırlaşması” ve yağmur/cam gibi daha önce çok kullanılan imgeler.  
**Geliştirme hedefi:** Somut gündelik ayrıntıları korumak; nakaratı genel aşk cümlelerinden çıkarıp bu ilişkinin kendine özgü ayrıntısına bağlamak.

### Test 5 — Melodic Rap / Hip-Hop: Zanaatkârın hayatı (6.7/10)
**Güçlü:** Çıraklık, ilk yara, yaşlanma izleri ve yeni kuşağa ustalık aktarma potansiyeli.  
**Sorunlar:** “Sabır bir mühlet”, “bir umut kurur”, “geçmişin bir eli” gibi anlam/dil sorunları; ahşap ve gümüş dışında zanaatın gerçek çalışma sürecinin somutlaşmaması; kıtalar arasında belirgin olay örgüsünün olmaması.  
**Geliştirme hedefi:** Meslek temasında yalnızca araç ve malzeme adları kullanmak yerine gerçek iş sürecini, hatayı, beceriyi ve ustanın hayatındaki sonucu anlatmak.

### Test 6 — Turkish Pop: Gözlerindeki Yabancı (7.1/10)
**Güçlü:** Uzun ilişkide birbirini yeniden keşfetme fikri; unutulmuş bilet ve “tanıdık yüzün yabancı gelmesi” düşüncesi; başlığın merak uyandırması.  
**Sorunlar:** “Gibice”, “daha bir bey”, “bir meyil” gibi doğal olmayan veya anlamsız ifadeler; erkek ve kadın karakterlerin bakış açılarının yeterince ayrışmaması; ikinci kıta ve bridge'in yeni bir gelişme sunmaması.  
**Geliştirme hedefi:** Düetlerde karakterlere ayrı düşünce ve cevaplar vermek; şarkı başlığındaki özgün fikri nakarat boyunca korumak.

## 4. Tekrarlayan kalite açıkları

Bu altı farklı testte öne çıkan ortak problemler:

1. **Anlamı bozuk dizelerin kabul edilmesi:** “Uyaklı” veya “şiirsel” görünmek anlamlı olmanın önüne geçebiliyor.
2. **Doğal Türkçe eksikliği:** Günlük kullanımda söylenmeyecek kelime ve tamlamalar üretiliyor.
3. **Kıta tekrarları:** İkinci kıta yeni olay/duygu getirmek yerine ilk kıtanın fikrini yeniden anlatabiliyor.
4. **Soyut ve klişe ifadelerin yoğunluğu:** Kökler, gölgeler, kader, fırtına, küller, zaman ve yol gibi imgeler özgün ayrıntıların yerini alabiliyor.
5. **Nakarat kimliğinin zayıflığı:** Başlangıçta özgün bir tema bulunsa bile nakarat genel aşk/dayanışma kalıplarına dönebiliyor.
6. **Düet perspektiflerinin ayrışmaması:** Erkek ve kadın vokaller aynı fikri tekrar edebiliyor; gerçek karşılıklı konuşma ve duygusal cevap oluşmayabiliyor.
7. **Meslek/tema yüzeyselliği:** Mesleğe ait birkaç nesne kullanılıyor ama o işi yapan insanın gerçek deneyimi anlatılmıyor.
8. **Tür uyumunun yalnızca promptta kalması:** Müzik türü tanımlanıyor ancak hece yerleşimi, vokal akışı ve bölüm dinamikleri sözlere yeterince yansımayabiliyor.

## 5. MelodiDNA geliştirme ve regresyon kontrol listesi

Yeni yazarlık sürümlerinde şu kontroller ayrı ayrı test edilmelidir:

- [ ] Her dize tek başına ve bağlam içinde anlamlı.
- [ ] Uyak veya ölçü uğruna dilbilgisi ve anlam bozulmuyor.
- [ ] Doğal Türkçe ve doğal kelime birliktelikleri korunuyor.
- [ ] Her kıta yeni olay, bilgi, duygu veya bakış açısı getiriyor.
- [ ] İkinci kıta ilk kıtanın tekrarına dönüşmüyor.
- [ ] Nakarat şarkıya özgü, akılda kalıcı bir ana fikir taşıyor.
- [ ] Somut ve özgün ayrıntılar genel metaforlarla değiştirilmiyor.
- [ ] Düet vokalleri ayrı karakter perspektifleri taşıyor.
- [ ] Meslek/tema şarkıları gerçek deneyim ve süreç içeriyor.
- [ ] Sözlerin hece, vurgu ve vokal akışı seçilen müzik türüyle uyumlu.
- [ ] Kalite denetimi düşük puanlı ilk üretimi engellemiyor; sorunları raporluyor ve kullanıcıya seçili bölüm düzeltme olanağı sunuyor.

## 6. Kullanım ve yorumlama sınırları

- Bu rapor yalnızca burada paylaşılan altı farklı söz örneğini kapsar; tüm MelodiDNA üretimlerini temsil eden istatistiksel bir örneklem değildir.
- 7.25 ortalama, bu altı örneğin basit aritmetik ortalamasıdır; kullanıcı memnuniyeti, Suno ses kalitesi veya gerçek dinleyici başarısı değildir.
- Aynı sözlerin farklı Styles promptuyla tekrar edilmesi yeni bağımsız örnek sayılmamıştır.
- Puanlar sonraki sürümlerde aynı ölçütlerle yeniden değerlendirme yapılabilmesi için başlangıç karşılaştırma seti olarak kullanılmalıdır.
