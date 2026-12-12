# MelodiDNA Stage268 — Yedi Şarkılık Editoryal Test, Eksik Analizi ve Önceki Sürümlerle Karşılaştırma

**Uygulama sürümü:** 8.5.12 · Stage268 · Build 111  
**Çalışma dalı:** `stage268-human-truth-scene-progression`  
**Değerlendirme kapsamı:** Kullanıcının paylaştığı yedi farklı Türkçe şarkı ve Music DNA istemi  
**Değerlendirme türü:** Şarkı sözü metni üzerinden editoryal inceleme  
**Değerlendirme tarihi:** 2026-12-12

> **Yöntem sınırı:** Puanlar metin editoryal değerlendirmesidir; Suno ses çıktısı, beste, gerçek vokal icrası, telaffuz, miks veya dinleyici testi değildir. Testler farklı konu ve tür istemleriyle üretildi; aynı brief'in Stage267 ve Stage268'de eşleştirilmiş üretimleri değildir. Bu nedenle sürüm etkisini kanıtlayan kontrollü A/B testi sayılmaz.

## 1. Stage268 yedi testin puanları

| # | Şarkı / ayırt edici konu | Music DNA | Puan / 10 | Başlıca gözlem |
|---|---|---|---:|---|
| 1 | Kuşaklar arası aile bağı | Organic Afro House | 6,7 | Baba ve anneye ait somut hatıralar güçlü; anlatının ilerleyen bölümleri soyutlaşıyor, bazı imgeler ve dizeler doğal değil. |
| 2 | İlk karşılaşma ve sakarlık | Melodic Trap / R&B | 6,9 | Gözlük, ceket düğmesi, dökülen şeker ve kalemler gibi yaşanmış ayrıntılar etkili; nakarat uzun, bazı ifadeler yapay ve Bridge yeni bir dönüş yaratmıyor. |
| 3 | İki insanın dayanışması | Modern Trap / Drill | 5,9 | Tema anlaşılır; ancak olay, karakterlerin somut eylemi ve değişim eksik. Yara, karanlık, kıvılcım gibi genel imgeler anlatının yerini alıyor. |
| 4 | Sessiz yakınlık ve ortak rutin | Emotional Trap / Cloud Rap | 6,3 | Çay, masa ve sessizlik atmosfer kuruyor; ikinci kıta ilk kıtanın duygusunu tekrar ediyor, nakarat ve Bridge yeterince özgül değil. |
| 5 | Atölye ve ustalık anlayışı | Melodic Rap / Hip-Hop / R&B | 6,8 | Atölye, torna, çelik ve vida karakterin dünyasını kuruyor; ustalık/kusur çatışması güçlü. Bazı dizelerde anlam ve doğal Türkçe bozuluyor. |
| 6 | Uzun ilişkide yeniden başlama | Boom Bap / Soul Hip-Hop | 6,1 | Yeniden keşif fikri anlaşılır; kış-bahar, duvar, kırık parçalar ve güneş gibi tanıdık imgeler yoğun, ilişkinin geçmişindeki somut neden belirsiz. |
| 7 | Başarının kişisel bedeli | Turkish Pop / Folk Groove | 6,6 | Başarı ve kendine yabancılaşma çatışması güçlü; ödüller/duvarlar gibi sahne ayrıntıları işe yarıyor. Karakterin kaybı ve kararının sonucu yeterince somut değil. |

**Yedi test ortalaması: 6,47 / 10**  
Hesaplama: (6,7 + 6,9 + 5,9 + 6,3 + 6,8 + 6,1 + 6,6) / 7 = 6,4714…  
**Medyan:** 6,6 · **En düşük:** 5,9 · **En yüksek:** 6,9 · **Aralık:** 1,0 puan.

## 2. Önceki sürüm ve test gruplarıyla sayısal karşılaştırma

Önceki GitHub kayıtlarında bulunan ortalamalar:

| Sürüm / test grubu | Şarkı sayısı | Ortalama |
|---|---:|---:|
| Stage265 — önceki raporlanan grup | 6 | 5,43 |
| Stage266 — önceki raporlanan grup | 6 | 5,51 |
| Stage267 — ilk altı şarkılık grup | 6 | 5,66 |
| Stage267 — ikinci altı şarkılık grup | 6 | 6,82 |
| **Stage268 — bu yedi test** | **7** | **6,47** |

Stage268 grubunun önceki raporlanan ortalamalara göre sayısal farkı:

- Stage265 grubuna göre **+1,04**
- Stage266 grubuna göre **+0,96**
- Stage267 ilk grubuna göre **+0,81**
- Stage267 ikinci grubuna göre **−0,35**

### Bu karşılaştırma ne söylüyor?

Stage268'in yedi testlik ortalaması, Stage265, Stage266 ve Stage267'nin ilk altı şarkılık grubundan yüksek; Stage267'nin ikinci grubundan düşüktür. Bu, Stage268 çıktılarının önceki düşük puanlı gruplara göre olumlu bir seviyede olduğunu; ancak Stage267'nin en iyi raporlanan grubunu henüz geçmediğini gösteren **betimleyici bir karşılaştırmadır**.

Bu farklar doğrudan Stage268 kod değişikliğinin etkisi olarak yorumlanamaz. Gruplar aynı prompt, tema, tür, vokal ve üretim koşullarında eşleştirilmedi. Ayrıca Stage267 ikinci grup 6,82 ortalamayla Stage268 grubundan 0,35 puan yüksektir. Bu nedenle “Stage268 kesin olarak daha iyi” veya “Stage268 geriledi” sonucu çıkarılamaz.

Kullanıcının önceki Stage267 ikinci grubunu daha olumlu bulduğu notu, editoryal puanlardan ayrı kullanıcı gözlemi olarak korunmalıdır.

## 3. Yedi testte tekrar eden eksikler

### A. Doğal Türkçe ve anlamsal doğruluk — en önemli açık

Bazı satırlar yalnızca şiirsel tercih değil, Türkçede doğal kullanım veya anlam bağlantısı bakımından sorunlu:

- Test 1: “Korku değil, bu sadece görünmez bir bağ” — anlatılan kuşaklar arası duyguyu açıklıyor ama önceki sahneden yeterince türemiyor.
- Test 2: “Bitti perde” — doğal Türkçe kullanım değil.
- Test 3: “Yalan dünyada tek gerçek, paylaştığımız bu düz” — “bu düz” anlamı belirsiz.
- Test 3: “İki yabancı değil, aynı yaranın iziyiz” — özne ve benzetme ilişkisi anlamsal olarak oturmuyor.
- Test 5: “Eski bir torna sesi, sanki ruhumla sarhoş” — bağdaştırma doğal değil.
- Test 5: “Her hata bir hatırası” — dilbilgisi ve anlam sorunu var.
- Test 5: “Metal soğuk ama içimde yanıyor yazı” — “yazı”nın bağlamdaki anlamı belirsiz.
- Test 6: “Ama ışık yakıyor içimi, ismin her hece” — sözdizimi ve anlam bağlantısı zayıf.
- Test 7: “Zirve dediğin, bulutlardan biraz daha yakın” — imge anlaşılır bir düşünceye bağlanmıyor.

**Geliştirme gereği:** Her dize, kafiye ve ritimden bağımsız olarak önce düz Türkçeyle ne söylediği açıklanabilmeli. Özne-yüklem, tamlama, deyim, sözcük anlamı ve bağlam kontrolü yapılmalı. Anlamı belirsiz satır yalnızca kulağa şiirsel geldiği için korunmamalı.

### B. Sahne var; ancak sahne her zaman olay ve sonuca dönüşmüyor

Olumlu somut ayrıntılar:
- Test 1: Babanın elleri, odun, annenin sandığındaki şal.
- Test 2: Gözlük, yanlış iliklenmiş ceket, masaya dökülen şeker ve kalemler.
- Test 5: Torna, çelik, zımpara, vida ve kusurlu parça.
- Test 7: Ödüllerle dolu raf ve sessiz oda.

Bu ayrıntılar en güçlü şarkı anlarını oluşturuyor. Ancak bazı şarkılarda ayrıntı yalnızca atmosfer/dekor olarak kalıyor. Karakterin bir kararına, ilişkisine veya sonraki gelişmeye neden olmuyor.

**Geliştirme gereği:** Her ana ayrıntının işlevi olmalı: karakteri tanıtmalı, bir olayı başlatmalı, çatışmayı derinleştirmeli veya sonraki bölümde anlam kazanmalı. Her şarkıya zorunlu dramatik olay eklenmemeli; fakat seçilen anlatı biçiminde gerçek bir anlam ilerlemesi bulunmalı.

### C. Kıtalar aynı duyguyu yeniden anlatabiliyor

Özellikle Test 4 ve Test 6'da ikinci kıta yeni bir bilgi veya davranış getirmek yerine ilk kıtanın atmosferini yeniden ifade ediyor. Test 3'te de karanlık ve dayanışma fikri farklı imgelerle tekrarlanıyor.

**Geliştirme gereği:** Verse 2, Verse 1'in eş anlamlı tekrarı olmamalı. Yeni bilgi, sonuç, davranış, anı, karşıt bakış veya değişen ilişki sunmalı. Şarkı olay örgüsü gerektirmiyorsa ilerleme, perspektif veya duygusal derinlik değişimiyle sağlanmalı.

### D. Hazır metafor ve imge kümeleri özgünlüğü azaltıyor

Yedi testte tekrar veya aşırı kullanım eğilimi gösteren imgeler:
- ışık, karanlık, gölge, kıvılcım;
- kış, bahar, mevsim ve fırtına;
- duvar, düğüm, kırık parçalar ve yara;
- sessizlik, boşluk, yol ve yeniden başlama.

Bu kelimeler tek başına yasak veya yanlış değildir. Sorun, karakterin özel deneyiminden doğmadan hazır duygusal dekor olarak kullanılmasıdır.

**Geliştirme gereği:** Önceki yakın dönem şarkıların imge ve ifade alanları kontrol edilmeli; aynı metafor yeni şarkıya yalnızca tema duygusal olduğu için taşınmamalı. Yeni ve tuhaf nesneler eklemek yerine karaktere ait gerçek ayrıntı seçilmeli.

### E. Nakaratın özgüllüğü ve uzunluğu

Test 2'nin nakaratı uzun ve açıklayıcı. Test 3'te ana fikir var ancak genel dayanışma sloganına yaklaşıyor. Test 4 ve Test 6'da nakaratlar tanıdık romantik ifadeler taşıyor. Test 5'te güçlü bir soru var; devamındaki satırlar bu soruyu gereğinden fazla açıklıyor.

**Geliştirme gereği:** Nakarat kısa olmak zorunda değil; fakat her satır aynı ana duyguyu güçlendirmeli. Şarkının yalnızca o hikâyeden çıkabilecek doğal ve hatırlanabilir bir cümlesi bulunmalı. Nakarat, kıtaların özeti veya genel yaşam mesajı olmamalı.

### F. Bridge gerçek bir işlev veya dönüş üretmiyor

Test 1, 2, 4 ve 6'da Bridge çoğunlukla önceki duyguyu yeniden ifade ediyor. Test 7'de karşılıklı vokal ilginç ancak kadın karakterin kimliği ve cevabının anlatıdaki yeri belirsiz.

**Geliştirme gereği:** Bridge; itiraf, karar, yüzleşme, yeni bilgi, perspektif değişimi veya bilinçli müzikal karşıtlık sunmalı. Sadece yeni metaforlar veya öğüt eklememeli. Düet kullanılıyorsa iki sesin neden farklı konuştuğu anlaşılmalı.

### G. Söylenebilirlik ve bölüm yoğunluğu

Bazı satırlar uzun ve birden fazla düşünce taşıyor. Özellikle Test 2'nin nakaratı ve Test 5'in bazı kıtaları, 105 BPM'de nefes, vurgu ve hece yoğunluğu bakımından dikkat istiyor.

**Geliştirme gereği:** Metin düzeyinde hece yoğunluğu, doğal kelime vurgusu ve nefes alanları gözden geçirilmeli. Kesin vokal/ritim kararı için Suno ses çıktısı ayrıca dinlenmeli; metin incelemesi gerçek icra testi değildir.

## 4. Yedi testten çıkan yaklaşık kriter ortalamaları

Aşağıdaki ortalamalar, her şarkı için önceki editoryal yanıtlarda verilen kriter puanlarının aritmetik ortalamasıdır. Bunlar resmi otomatik uygulama skorları değil, bu rapordaki insan editoryal değerlendirmelerinin özetidir.

| Kriter | Yedi test ortalaması |
|---|---:|
| İnsanî duygu ve samimiyet | 7,64 |
| Hikâye ve anlatı tutarlılığı | 6,79 |
| Nakaratın akılda kalıcılığı | 6,50 |
| Music DNA uyumu | 6,57 |
| Söylenebilirlik ve akış | 6,36 |
| Bölümler arası ilerleme | 6,21 |
| Doğal Türkçe | 6,21 |
| Özgünlük ve imgeler | 6,14 |

**Yorum:** En güçlü alan insanî duygu ve samimiyet. En zayıf alanlar özgünlük, doğal Türkçe ve bölümler arası ilerleme. Bu sonuç, modelin duygusal temayı bulabildiğini ancak bunu özgün, doğal ve gelişen bir şarkı anlatısına dönüştürmekte zorlandığını gösteriyor.

## 5. Önceki Stage267 bulgularıyla ortak ve yeni noktalar

Stage267 raporlarında da şu sorunlar kaydedilmişti:
- somut ayrıntının dekor olarak kalması;
- kıtaların aynı duyguyu tekrarlaması;
- yapay Türkçe ve anlam bozukluğu;
- hazır metafor ve romantik kalıplar;
- karakterlerin davranış ve konuşmayla ayrışmaması;
- nakaratın şarkıya özgü bir merkez bulamaması.

Stage268 testlerinde bu sorunların tümü ortadan kalkmamış. Bununla birlikte Test 2 ve Test 5 gibi örneklerde karaktere ait somut davranış ve nesneler daha belirgin; Test 5'te düşünce çatışması daha net. Bu olumlu örnekler var, ancak yedi testin tamamında istikrarlı değil.

## 6. Geliştirme öncelikleri

Öncelik sırası:

1. **Dize düzeyinde doğal Türkçe ve anlam doğrulaması:** Anlamsız veya yapay ifadeyi kafiye için koruma.
2. **İşlevli sahne ve nedensellik:** Ayrıntıyı karakterin davranışı, seçimi veya sonucuna bağlama.
3. **Bölüm ilerlemesi:** Verse 2 ve Bridge'in yeni anlam üretmesini sağlama.
4. **Özgünlük ve motif tekrar kontrolü:** Yakın dönem imgelerini ve hazır metaforları bağlam içinde izleme.
5. **Şarkıya özgü nakarat:** Kısa/uzun kalıp dayatmadan doğal, ayırt edici ana fikri bulma.
6. **Prosodi ve vokal akışı:** Hece yoğunluğu, vurgu ve nefes alanlarını Music DNA ile eşleştirme.
7. **Kullanıcı talimatı ve müzik kimliği koruması:** Ana tür, ana dil, vokal rolleri ve seçilebilir katmanların korunması.

## 7. Stage269 için önerilen doğrulama planı

Stage269'un yalnızca prompt'u uzatması veya yeni bir hikâye planlama API çağrısı eklemesi önerilmez. Önce mevcut tek üretim çağrısı içinde dil, anlam, bölüm işlevi ve tekrar kontrolünün en küçük, ölçülebilir iyileştirmesi hedeflenmelidir.

Kabul için:
- aynı sabit brief'ler Stage268 ve Stage269'da çalıştırılmalı;
- ana tür, dil, BPM, vokal koşulları ve kullanıcı brief'i aynı tutulmalı;
- mümkünse sürüm bilgisi gizlenerek kör değerlendirme yapılmalı;
- doğal Türkçe, hikâye ilerlemesi, özgünlük ve nakarat ayrı puanlanmalı;
- iyi satırların korunup korunmadığı kontrol edilmeli;
- gerçek Suno ses testi metin değerlendirmesinden ayrı raporlanmalı.

**Stage268 kabul kararı:** Bu yedi farklı istemli test, yazım kalitesindeki mevcut durumu ve eksikleri gösterir; ancak Stage268'in kabul standardında öngörülen aynı altı brief ile eşleştirilmiş Stage267/Stage268 karşılaştırmasının yerine geçmez. Bu nedenle Stage268'in bütün kabul koşullarını geçtiği ilan edilmemelidir.

## 8. Korunan ürün ve mimari sınırlar

- Tek mevcut lyrics üretim çağrısı korunmalı; ayrı story-planner API eklenmemeli.
- Puan ilk üretimi engellememeli.
- Otomatik tam şarkı rewrite eklenmemeli.
- Kullanıcının başlattığı seçili bölüm düzenleme akışı korunmalı.
- Styles + Lyrics sözleşmesi ve ana Music DNA korunmalı.
- Render Stage252 uyumluluğu, Android paket adı ve mevcut dil kapsamı korunmalı.
- Ana dal birleştirmesi ve Render dağıtımı ayrıca onay alınmadan yapılmamalı.

**Sonuç:** Stage268 yedi test ortalaması 6,47/10. Bu, Stage265, Stage266 ve Stage267'nin ilk raporlanan grubundan sayısal olarak yüksek; Stage267'nin ikinci grubundan düşüktür. En büyük açık, duygu bulamamak değil; duyguyu doğal Türkçe, özgün ayrıntı ve gerçek bölüm ilerlemesiyle taşıyamamaktır. Stage269'un önceliği bu üç sorunu aynı anda ama en küçük ve ölçülebilir müdahalelerle azaltmak olmalıdır.
