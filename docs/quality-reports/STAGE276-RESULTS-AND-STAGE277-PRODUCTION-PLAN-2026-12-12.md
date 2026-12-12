# MelodiDNA — Stage276 Sonuçları ve Stage277 Üretim Kararları
Tarih: 2026-12-12
Raporun amacı: Stage277 öncesi mevcut gerçek şarkı puanlarını sabitlemek ve üretim sırasını kayıt altına almak.
Kaynak dal: stage276-quality-baseline-and-lyric-fit
Çalışma dalı: stage277-concise-style-instructions
Temel commit: 92929b0d0aaad7c95ef07ad90b5f736f77be272c
Uygulama kimliği: com.songdna.studio

## 1. Stage276 yeni altı örnek değerlendirmesi
| Örnek / tanımlayıcı konu | Music DNA | Puan /10 | Temel bulgu |
|---|---|---:|---|
| Kuşaklar, aile hatırası ve anneden kalan değerler | Organic Afro House | 6.4 | Metafor yığılması, genel nakarat, uzun kıtalar; tekrarın anlamı yeterince büyütmemesi |
| İlk karşılaşma ve kahve kazası | Melodic Trap | 7.1 | Bazı doğal olmayan Türkçe ifadeler, zaman ve nesne devamlılığı sorunları |
| Dostluk ve güven | Modern Trap / Drill | 6.2 | Slogan dili, yapay kelime birliktelikleri, belirgin olay ve kişisel anlatıcı eksikliği |
| Yakın ilişki ve duygusal güven | Emotional Trap / Melodic Rap / Cloud Rap | 7.0 | Duygusal süreklilik var; bazı klişe ifadeler, belirsiz gelişim ve uzun dizeler |
| Baba-oğul ve ustalık öğrenimi | Melodic Rap / Hip-Hop / R&B | 6.3 | Meslek odağı karakteri daraltıyor; bozuk/garip ifadeler ve zayıf nakarat |
| Eski iki sevgilinin yeniden karşılaşması | Turkish Pop / Slow 4/4 | 7.4 | Hikâye anlaşılır; bazı klişe metaforlar, zaman-mekân tutarsızlığı ve köprü tekrarı |

Toplam puan: 40.4
Ortalama: 40.4 / 6 = **6.73/10**

Bu altı örnek farklı brieflerden oluşur; kontrollü sürüm karşılaştırması değildir. Puanlar ilgili örneklerin editoryal değerlendirmesidir, türlerin kesin/kalıcı ortalaması değildir. Ses dosyası sunulmadığından vokal performansı, gerçek melodiye oturma veya miks kalitesi puanlanmamıştır.

## 2. Önceki baz çizgisiyle birlikte okuma
- Stage270: 7.25/10 (altı örnek)
- Stage271: 7.03/10 (altı örnek)
- Stage272: 7.18/10 (altı örnek)
- Stage274: 7.04/10 (yedi kullanıcı örneği; 49.3/7)
- Stage276 yeni altı örnek: 6.73/10

Bu gruplar aynı brieflerle üretilmiş eşleştirilmiş testler değildir. Aralarındaki farklar tek başına sürümün kaliteyi artırdığı veya düşürdüğü anlamına gelmez.

## 3. Koruma ve sadeleştirme kararı
**7.0/10 ve üzeri puan alan örneklerde kullanılan tarz talimatları korunacak.** Gereksiz yeniden yazım, toplu sadeleştirme veya başarılı müzik kimliğini değiştirme yapılmayacak. Bir örneğin 7+ alması tek başına bütün o türün kusursuz olduğunu kanıtlamaz; ancak mevcut başarılı talimatları korumak için yeterli ihtiyat sebebidir.

**7.0/10 altındaki örneklerde** talimatlar satır satır incelenecek. Yararlı yönlendirmeler tutulacak; tekrarlanan, birbiriyle çakışan, muğlak, aşırı ayrıntılı veya Gemini'nin yaratıcı alanını gereksiz daraltan kısımlar sadeleştirilecek. Her zayıf Music DNA için kısa ve somut bir tanım hazırlanacak: o tarzda sözlerin nasıl bir anlatım, cümle yoğunluğu, tekrar, nakarat ve vokal akışı taşıması gerektiği.

Bu puan eşiği yalnızca mevcut örnekler üzerinden koruma/sadeleştirme önceliğidir; tek örnekten tür geneli hükmü çıkarılmaz.

## 4. Stage277 üretim sırası
1. **Koruma envanteri:** 7+ örneklerde kullanılan talimatları değişiklik dışında tut; hangi profil ve prompt parçalarının korunduğunu dosyada açıkça kaydet.
2. **Gerçek prompt denetimi:** Stage270–276 katmanlarının Gemini'ye giden son çalışma zamanı talimatında nasıl birleştiğini, tekrarları ve çakışmaları belirle. Kodda bulunan parçalarla gerçek çağrıya eklenen son metni birbirinden ayır.
3. **İlk düşük puanlı alan: Organic Afro House.** Aynı yaratıcı brief, dil, BPM ve vokal rolü sabit tutularak üç yaklaşım karşılaştır:
   - A: Mevcut Stage270–276 talimat yığını.
   - B: Sadeleştirilmiş, yalnızca Afro House söz yaklaşımını net tarif eden talimat.
   - C: Önce insan hikâyesini doğal ve güçlü biçimde kuran, ardından söz yoğunluğu ve tekrarını Afro House groove'una uyarlayan yaklaşım.
4. **Sonraki düşük puanlı alanlar:** Modern Trap / Drill; ardından Melodic Rap / Hip-Hop / R&B. Her biri için aynı ilke: yararlı talimatları koru, gereksiz kısıtları çıkar, kısa ve açık tarz tanımı yaz.
5. **Karşılaştırmalı değerlendirme:** Aynı brief ve aynı koşullarda üretilen örnekleri kör ve bağımsız puanla. Hikâye, doğal dil, karakter, anlam açıklığı, hook/nakarat, bölüm ilerlemesi, flow/prozodi ve Music DNA'ya söz uyumu ayrı değerlendirilir. Bir boyutun zayıflığı genel ortalamayla gizlenmez.
6. **Seçim ve entegrasyon:** Daha iyi sonuç veren yaklaşım doğrulanmadan üretim koduna varsayılan olarak alınmaz. Kanıt yetersizse mevcut sürüm korunur ve test genişletilir.

## 5. Değişmeyecek sınırlar
- Music DNA'nın prodüksiyon kimliği, BPM, groove, enstrüman, bas, synth, perküsyon, düzenleme, enerji, vokal rolleri ve kullanıcı seçimleri korunur.
- Çalışma yalnızca söz üretim talimatlarının sadeleştirilmesi ve netleştirilmesidir.
- İyi puan alan talimatlar korunur; bütün profillere aynı sadeleştirme uygulanmaz.
- Kullanıcı brief'i, insan hikâyesi ve doğal anlatım önceliklidir; tür tanımı hikâyeyi veya anlamı ezmez.
- Tek mevcut lyrics API çağrısı, iki çıktı (Suno Styles + Lyrics) korunur.
- Ek planlayıcı/API çağrısı, puan nedeniyle üretim engeli, otomatik tam şarkı yeniden yazımı veya üçüncü çıktı eklenmez.
- Render deploy, varsayılan dala merge ve release imzalama ayrıca açıkça onaylanmadan yapılmaz.

## 6. Ölçüm ilkesi
Her üretim için gerçek brief, seçilen Music DNA, dil, BPM, vokal rolü, kullanılan talimat varyantı ve tam çıktı kaydedilir. Değerlendiriciler hangi varyantın üretildiğini görmeden boyutları puanlar. Aynı varyanttan tek çıktı nihai karar için yeterli sayılmaz; sonuçlar tekrarlı örneklerle kontrol edilir. Kod testinin başarılı olması tek başına şarkı kalitesinin arttığını göstermez.


## 7. Stage276 çalışma zamanı talimat denetimi
Stage276 kaynak ZIP'i açılarak gerçek uygulama kaynak kodu incelendi. Otomatik ve kullanıcı brief'iyle üretim yollarında, temel `makeLyricsPrompt` metnine aşağıdaki yedi ayrı yazarlık katmanı ekleniyordu:

| Çalışma zamanı bileşeni | Örnek bağlamdaki karakter sayısı |
|---|---:|
| Temel `makeLyricsPrompt` | 27,538 |
| Stage268 Human Truth Scene Architecture | 2,176 |
| Stage268 Selective Editorial Standard | 1,430 |
| Stage269 Natural Language Originality | 2,985 |
| Stage269A Semantic Integrity | 2,791 |
| Stage270 Natural Songwriting Craft | 4,546 |
| Stage275 Evidence-led Lyric Craft | 5,119 |
| Stage276 Genre-aware Lyric Fit | 3,751 |
| Ayraçlarla birlikte toplam | 50,350 |

Bu sayılar aynı örnek bağlamında JavaScript fonksiyonlarının ürettiği metin uzunluklarıdır; token sayısı değildir. Kullanıcı girdisine ve seçilen dile göre değişebilir. Yedi katman, temel prompt üzerine yaklaşık 22.8 bin karakter daha ekliyordu. Bu, düşük puanlı profillerde talimat yoğunluğunun ve tekrarın azaltılabileceğini gösteren teknik bir bulgudur; tek başına düşük puanların sebebini kanıtlamaz.

Önemli ayrıntı: uygulamanın gerçek üretim rotasında bu yedi bileşen doğrudan birleştiriliyor. Stage271, Stage272, Stage273 ve Stage274 isimleri ayrı çağrılar olarak bu son birleştirmede yer almıyor; önceki kaynak düzenlemeleri temel ve diğer fonksiyonlara işlenmiş durumda. Bu nedenle denetim, tahmini bir prompt listesine değil, iki gerçek üretim rotasındaki son birleştirmeye dayanmaktadır.

## 8. Stage277 uygulama kararı
- 7+ kanıtlı örnekleri olan profiller için eski talimat bileşenleri aynen korunur.
- Mevcut düşük puanlı örneklerle ilişkili üç hedefte — Organic Afro House, Modern Trap/Drill ve Melodic Rap/Hip-Hop/R&B — uzun ek katman yığını yerine kısa, türe özgü bir söz tanımı kullanılır.
- Melodic Trap ve Emotional Trap/Melodic Rap/Cloud Rap eşleşmeleri, 7+ örnek koruma kuralı nedeniyle sadeleştirme hedefi değildir.
- Sadeleştirme yalnızca söz üretim rehberliğini etkiler; Music DNA, Styles, BPM, groove, enstrüman, düzenleme, enerji, vokal rolleri ve kullanıcı seçimleri aynı kalır.
- Afro House için A/B/C karşılaştırması: A mevcut yedi katmanlı yaklaşım; B kısa ve doğrudan Afro House söz tanımı; C önce insan hikâyesini kurup sonra Afro House'un cümle yoğunluğu ve tekrar anlayışına uyarlama. Üç varyant aynı brief ve üretim koşullarını kullanmalıdır.
- Stage277'nin ilk kod doğrulaması, Gemini'den gerçek şarkı üretimi veya kör kalite artışı kanıtı olarak sunulmayacaktır. Model çıktıları aynı koşullarda üretilip puanlanmadan kalite artışı ilan edilmeyecektir.
