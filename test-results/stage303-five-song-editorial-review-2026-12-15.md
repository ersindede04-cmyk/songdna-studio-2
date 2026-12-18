# MelodiDNA — Güncel Şarkı Kalitesi Değerlendirmesi ve Test Kaydı

**Tarih:** 2026-12-15  
**Kayıt türü:** Kullanıcıyla yürütülen nitel şarkı sözü değerlendirmesi ve Stage303 teknik doğrulama özeti  
**Önemli sınır:** Şarkı puanları konuşma içindeki editoryal değerlendirmelerdir; kontrollü, kör, istatistiksel olarak temsilî veya ses dinleme testi değildir.

## 1. Son beş şarkılık değerlendirme

| Şarkı | Değerlendirme puanı |
|---|---:|
| Kendi Sesim | 7.3/10 |
| Yanlış Anlaşılan İlk Cümle | 6.9/10 |
| Yükün Yarısı | 7.2/10 |
| Son Kapısı | 6.5/10 |
| Masa Altı Rüzgarları | 7.4/10 |
| **Ortalama** | **7.06/10** |

Bu beş puanın ortalaması aritmetik olarak 7.06/10'dur. Bu sonuç yalnızca bu örnek grubunun betimleyici özetidir; genel ürün kalitesi veya tüm üretimlerin beklenen puanı olarak yorumlanmamalıdır.

## 2. Gözlenen çeşitlilik kazanımları

Son örneklerde insan merkezli çatışmalar ve ilişki dinamikleri birbirinden ayrışmıştır:

- Kendi Sesim: aile beklentileri ve kişinin kendi kararını sahiplenmesi.
- Yanlış Anlaşılan İlk Cümle: ilk karşılaşmadaki yanlış anlaşılmanın ilişkiyi bitirmesi.
- Yükün Yarısı: dostlukta yardım isteme ve sorumluluğu paylaşma.
- Son Kapısı: kendini kaybetmeden ayrılma ve kuşak/değer çatışması.
- Masa Altı Rüzgarları: iş yaşamında adalet/dürüstlük ve baba-oğul çatışması.

Bu örnekler, hikâyelerin yalnızca aynı nesne ve mekânlar etrafında dönmediğine dair olumlu bir işarettir. Bununla birlikte daha fazla üretimle doğrulanmalıdır; beş örnek çeşitlilik başarısını kesin olarak kanıtlamaz.

## 3. Tekrarlayan editoryal sorunlar

- Bazı dizelerde doğal Türkçe ve anlamsal açıklık sorunları.
- Olayların neden-sonuç bağlantısında veya hikâyenin başlangıç varsayımında eksiklik.
- Karakter ilişkilerinde ve davranışlarında yeterince kurulmamış bağlantılar.
- Nakaratın güçlü ve şarkıya özgü bir ana fikir taşımaması.
- Zorlanmış metaforlar, klişeler veya yalnızca kafiye için seçilmiş ifadeler.
- Kıtaların bazen hikâyeyi ilerletmek yerine duyguyu açıklaması.
- Bazı satırların seçilen Music DNA'ya göre ritmik/söylenebilirlik bakımından zayıf kalması.

Örnek olarak Masa Altı Rüzgarları değerlendirmesinde “bakıyor derin bir kaza” ve “en dik dibi” ifadeleri doğal Türkçe/anlam sorunlarına örnek gösterilmiştir. Bunlar tekil metin kanıtlarıdır; bütün üretimlerde aynı hata bulunduğu anlamına gelmez.

## 4. Önceki referans benchmark

Daha önce GitHub'da kaydedilen beş şarkılık Benchmark v1 kaydı:

- Örnek sayısı: 5.
- Ortalama: 7.40/10.
- Medyan: 7.50/10.
- En düşük / en yüksek: 6.80 / 8.10.
- Aralık: 1.30.
- Boyut ortalamalarında en yüksek Music DNA uyumu: 8.02.
- Boyut ortalamalarında en düşük akılda kalıcılık: 7.08.

Bu eski benchmark ile 2026-12-15 tarihli yeni beşli doğrudan kontrollü A/B karşılaştırması değildir. Örneklerin üretim koşulları, değerlendirme kalibrasyonu ve metin setleri eşitlenmiş değildir. Dolayısıyla ortalama farkından tek başına kalite gerilemesi veya iyileşmesi sonucu çıkarılamaz.

## 5. Stage303 teknik doğrulama kaydı

Stage303 8.5.46 / versionCode 146 için daha önce kaydedilen doğrulama:

- GitHub Actions run: 49408152431 — başarılı.
- Android applicationId: `com.songdna.studio`.
- Java 17, Android SDK 35, Gradle 8.9 ve Debug APK paketleme başarılı.
- Odaklı kaynak testleri: 23/23 tekrar doğrulamasında geçti.
- Rastgele tohum kullanan Stage252 coherence testinde ilk denemelerden birinde zayıf-tohum beklentisi başarısız olmuş; ardından beş bağımsız tekil tekrar ve tam test paketi başarılı olmuştur.
- APK SHA-256: `7939102d3bc062ef18f56cc7b73b0c52852952cad0c2d179aaebc791fa877c22`.
- Source ZIP SHA-256: `1ce6e3a5f5275ee39f8b2e2f3341851db633338c99507d601110bf70df8935ed`.

Teknik testler hikâye motorunun, paketlemenin ve entegrasyonun belirtilen kontrollerini doğrular. Tek başına daha iyi gerçek şarkı sözü yazıldığını veya puanlama motorlarının insan değerlendirmesiyle kalibre olduğunu kanıtlamaz.

## 6. Henüz yapılmamış doğrulamalar

- Stage301 ve Stage303 arasında aynı Music DNA ve benzer isteklerle eşleştirilmiş kör A/B üretim testi.
- Aynı şarkının her puanlama motoru tarafından tekrar tekrar değerlendirilmesi ve puan oynaklığı ölçümü.
- Bir motorun puanının başka motor puanlarına etkisini ölçen çapraz bağımsızlık testi.
- Her motor için 1–10 aralığında etiketli referans örnekleriyle kalibrasyon.
- Ana dili Türkçe olan bağımsız değerlendiricilerle karşılaştırma.
- Gerçek cihazda yeni üretim doğrulaması ve Suno ses çıktılarının dinlenmesi.

## 7. Sonuç ve bir sonraki test yönü

Şu anki kanıtlar, hikâye/tema çeşitliliğinde umut verici ilerleme ve editoryal doğallıkta giderilmesi gereken sorunlar olduğunu gösteriyor. Bir sonraki kalite sürümünde Stage302–303 çeşitliliği korunmalı; öncelik yaşayan Türkçe, doğal ifade, anlamsal ve nedensel bütünlük, karakter inandırıcılığı, türüne uygun söz yazarlığı ve nakarat kalitesine verilmelidir.

Ayrıca puanlama motorları yalnızca yüksek puan vermeye değil, her boyutun gerçek kusur ve güçlü yanlarını ayırt etmeye göre kalibre edilmelidir. Her puan somut satır/bölüm kanıtıyla gerekçelendirilmelidir. Puanlar birbirini telafi etmemeli; düşük puan ilk üretimi engellememelidir.

**Bu kayıt bir değerlendirme ve test özeti niteliğindedir; Stage304 kod değişikliği veya yeni motorların uygulandığı iddiası değildir.**
