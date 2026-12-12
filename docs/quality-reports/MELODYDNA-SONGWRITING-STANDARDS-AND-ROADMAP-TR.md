# MelodiDNA — Şarkı Yazarlığı Standartları ve Geliştirme Yol Haritası

**Belge türü:** Ürün kalite standardı ve aşamalı geliştirme planı  
**Durum:** Tasarım / uygulama standardı; kod değişikliği değildir.  
**Çalışma dalı:** `stage267-human-truth-hook-progression`  
**Dayanak:** Stage267 kapsamında değerlendirilen 12 şarkılık iki test grubu ve Stage268 yazım yaklaşımı önerisi.  
**Temel ilke:** Her şarkı aynı kalıpta yazılmayacak; ancak her şarkı aynı profesyonel kalite ölçütleriyle değerlendirilecek.

---

## 1. Ürün kalite hedefi

MelodiDNA'nın amacı yalnızca teknik olarak şarkı sözü üretmek değildir. Amaç; kullanıcının konu, dil ve Music DNA tercihine sadık kalarak inandırıcı, özgün, doğal, tutarlı ve müziğe uygun şarkı sözleri üretmektir.

Başarı aşağıdaki dört boyutun birlikte karşılanmasıdır:

1. **İnsanî değer:** Gerçek bir duygu, yaşantı, ilişki veya gözlem taşıması.
2. **Yazarlık kalitesi:** Özgün anlatım, tutarlılık, bölüm gelişimi ve güçlü şarkı kimliği.
3. **Dil ve icra edilebilirlik:** Doğal ifade, anlaşılır anlam, ritmik söylenebilirlik.
4. **Ürün güvenilirliği:** Kullanıcı talimatlarına ve mevcut uygulama mimarisine sadakat.

Bir şarkının teknik olarak üretilmiş olması, editoryal açıdan başarılı olduğu anlamına gelmez. CI veya APK derlemesinin başarılı olması da şarkı kalitesinin kanıtı değildir.

## 2. Değişmez yazarlık ilkeleri

### 2.1 İnsan gerçeği önce gelir
- Soyut tema doğrudan kafiyeli satırlara çevrilmez.
- Karakterin arzusu, korkusu, çelişkisi, ilişkisi veya yaşantısı anlaşılır olmalıdır.
- Duygu mümkün olduğunda davranış, konuşma, alışkanlık, anı veya seçim üzerinden gösterilir.
- Her şarkıya zorunlu meslek, mekân, dramatik olay veya ters köşe eklenmez.

### 2.2 Doğal dil kafiyeden önce gelir
Öncelik sırası:

**Anlam → doğal ifade → karakterin sesi → ritmik söylenebilirlik → gerekiyorsa kafiye.**

- Kafiye uğruna dilbilgisi, anlam veya doğal söyleyiş bozulamaz.
- Yapay tamlamalar, anlamsız bağdaştırmalar ve sırf şiirsel görünmek için seçilmiş kelimeler kullanılmaz.
- Şiirsellik ve mecaz korunur; ancak dinleyicinin anlam kurmasını zorlaştıran belirsizlik amaç hâline getirilmez.
- Türkçe ve diğer dillerde deyim, sözdizimi, hitap ve anlatıcı sesi ilgili dilin doğal kullanımına uymalıdır.

### 2.3 Her bölüm bir iş yapar
- Bölümler aynı fikri eş anlamlı kelimelerle tekrar etmemelidir.
- İkinci kıta yeni bir bilgi, davranış, ayrıntı veya bakış açısı getirmelidir.
- Bridge yeni bir işlev taşımalıdır.
- Şarkının formu türe göre esnek kalır; her şarkıya zorunlu dramatik olay örgüsü dayatılmaz.

### 2.4 Özgünlük, tuhaflık demek değildir
- Sırf farklı görünmek için anlamsız konu, nesne veya olay eklenmez.
- Şarkının kendine ait bir insan ayrıntısı, bakış açısı veya ifade biçimi olmalıdır.
- Yakın dönem üretimlerde tekrar eden mekân, imge, karakter davranışı, başlık ve anlatı kalıpları izlenir.
- Yağmur, deniz, yol, eski ev ve benzeri imgeler yasak değildir; yalnızca otomatik dekor olarak veya gereksiz tekrar hâlinde kullanılmamalıdır.

### 2.5 Kullanıcı talimatı ve Music DNA korunur
- Kullanıcının konu, hikâye, karakter, bakış açısı, dil ve dışlama talimatları önceliklidir.
- Ana Music DNA değiştirilmez; ikincil katman ana türün yerine geçmez.
- Styles ve Lyrics çıktıları ayrı kalır.
- Style metni İngilizce ve 1000 karakterin altında tutulur.
- Mevcut vokal, aranje ve dil kontrolleri korunur.

## 3. Şarkı yazarlığı kalite standardı

Her kriter 1–10 arasında bağımsız puanlanır. Puan verirken yalnızca genel izlenim değil, şarkıdan somut kanıt gösterilir.

| Kriter | Ağırlık | Başarı standardı |
|---|---:|---|
| İnsan gerçeği ve duygusal inandırıcılık | 15% | Duygu gerçek bir insan deneyimine dayanır; karakterin isteği/çelişkisi hissedilir. |
| Sahne, karakter ve ayrıntı özgüllüğü | 15% | Ayrıntılar karakteri veya durumu görünür kılar; rastgele dekor değildir. |
| Hikâye / anlam ilerlemesi ve tutarlılık | 15% | Bölümler yeni anlam katar; kişi, zaman, olay ve bakış açısı çelişmez. |
| Dil doğallığı ve anlamsal açıklık | 20% | Dize doğal duyulur; ne söylendiği anlaşılır; kafiye anlamı bozmaz. |
| Özgünlük ve klişe kontrolü | 10% | Şarkıya özgü ifade ve yaklaşım vardır; hazır kalıp ve tekrarlar sınırlıdır. |
| Nakaratın gücü ve şarkıya özgülüğü | 10% | Akılda kalır, söylenebilir ve bu şarkının duygusunu taşır. |
| Bridge'in işlevi | 5% | İtiraf, karar, perspektif değişimi, ilişki dönüşümü veya bilinçli müzikal karşıtlık sunar. |
| Music DNA / vokal akışı uyumu | 10% | Söz yoğunluğu, vurgu, nefes ve ifade seçilen groove ve vokal karakterine uygundur. |
| **Toplam** | **100%** | |

**Puanlama yöntemi:** Kriter puanları birbirinden bağımsız verilir. Ağırlıklı toplam, kriter puanları tamamlandıktan sonra hesaplanır. Bir kriterin yüksek puanı başka bir kriterdeki kusuru gizlemek için kullanılmaz. Genel puan tek başına editoryal açıklama sayılmaz.

### 3.1 Puan çıpaları

| Puan aralığı | Tanım | Değerlendirme |
|---|---|---|
| 1–2 | İşlevini yerine getirmiyor; ciddi anlam/dil/tutarlılık kusuru | Yeniden ele alınmalı |
| 3–4 | Belirgin zayıflıklar; çok sayıda yapay veya genel ifade | Büyük düzeltme gerekli |
| 5–6 | Kısmen çalışıyor; anlaşılır ama sıradan, düzensiz veya yer yer yapay | Geliştirme gerekli |
| 7–8 | Güçlü ve çoğunlukla doğal; sınırlı, belirlenebilir kusurlar | İyi seviye; seçici düzeltme |
| 9 | Çok güçlü, özgün ve tutarlı; küçük kusurlar dışında profesyonel düzey | Yüksek kalite |
| 10 | Olağanüstü, bütün ölçütlerde istisnai ve kanıtlanabilir başarı | Nadir verilmeli |

Puanlar şişirilmez. 7–8 iyi seviye kabul edilir; 9–10 otomatik veya varsayılan puan değildir. 10 puan, yalnızca ölçütün olağanüstü karşılandığı somut örneklerle savunulabiliyorsa verilir.

### 3.2 Puanlama kanıtı
Her kriter için:
- Puan;
- Puanı destekleyen en az bir somut dize/bölüm veya gözlem;
- Varsa kusurun yeri;
- Önerilen en küçük düzeltme.

Kanıt gösterilemiyorsa puan yeniden değerlendirilir. Metin değerlendirmesi, sesli performans hakkında kesin hüküm vermez.

## 4. Bölüm bazlı standartlar

### Verse 1
- Karakteri, ilişkiyi, durumu veya gözlem dünyasını anlaşılır biçimde kurar.
- İlk satırlardan itibaren konuya ait bir ses ve bakış açısı oluşturur.
- Soyut açıklama yerine anlamlı ayrıntılara öncelik verir.

### Pre-Chorus
- Nakarata geçiş için beklenti, gerilim, soru veya duygusal yükseliş oluşturur.
- Nakaratın aynısını önceden söylemez.
- Her şarkıda zorunlu değildir; varsa işlevi belirgin olmalıdır.

### Chorus
- Şarkının duygusal merkezini taşır.
- En az bir belirgin, şarkıya özgü ana ifade/kanca içerir.
- Kıtaların özetine veya genel bir slogana dönüşmez.
- Doğal telaffuzla ve seçilen ritimde söylenebilir.
- Başka bir şarkıya kolayca taşınabiliyorsa özgüllüğü yeniden incelenir.

### Verse 2
- Verse 1'i yeniden anlatmaz.
- Yeni bilgi, davranış, sonuç, anı veya bakış açısı getirir.
- Karakter ve zaman çizgisini korur.

### Bridge
- En az bir anlamlı işlev taşır: itiraf, yüzleşme, karar, perspektif değişimi, ilişkisel dönüşüm veya müzikal/duygusal karşıtlık.
- Genel öğüt veya önceki bölümlerin tekrarı olmaz.
- Kısa olabilir; uzunluk tek başına kalite değildir.

### Outro
- Kurulan duyguyu tamamlar veya bilinçli biçimde açık bırakır.
- Açıklanmamış yeni karakter/olay başlatmaz.
- Gereksiz tekrar ve dolgu içermez.

Bu bölüm standartları şarkı formuna göre uyarlanır; olmayan bir bölüm sırf şablonda var diye eklenmez.

## 5. Dil, anlatıcı ve tutarlılık kontrol listesi

Her üretim aşağıdaki kontrollerden geçirilir:

- [ ] Kimin konuştuğu ve kime seslendiği anlaşılır.
- [ ] Kişi, zaman ve bakış açısı gerekçesiz değişmez.
- [ ] Yeni karakter, nesne veya olay anlatıya hazırlıksız girmez.
- [ ] Dize gerçek anlam taşıyor; yalnızca ses veya kafiye için yazılmamış.
- [ ] Günlük kullanımda yapay duran ifade bulunmuyor veya bilinçli şiirsel tercih olarak savunulabiliyor.
- [ ] Metaforlar aynı anlam dünyasına hizmet ediyor; birbirini boğmuyor.
- [ ] Aynı duygu gereksiz biçimde tekrar edilmiyor.
- [ ] Başlık şarkının içeriğiyle uyumlu; çocukça, rastgele veya yalnızca konu etiketi gibi durmuyor.
- [ ] Kullanıcının özellikle istemediği konu, kelime, anlatım veya karakter eklenmemiş.

## 6. Müzik ve vokal uyumu standardı

Metin düzeyinde kontrol:
- BPM ve groove ile uyumlu hece yoğunluğu;
- Doğal kelime vurgusu ve cümle aksanı;
- Nefes alabilecek ifade uzunluğu;
- Rap akışında hece ve vurgu düzeni;
- Nakaratta tekrar edilebilirlik;
- Vokal rolleri ve karşılıklı söyleme tutarlılığı;
- Ana Music DNA'nın söz ve ifade karakterinin korunması.

**Ses testi zorunlu doğrulama katmanıdır:** Gerçek vokal telaffuzu, melodik vurgu, ritmik oturuş ve dinleyici etkisi Suno çıktısı dinlenerek ayrıca değerlendirilir. Yalnızca söz metninden “ses performansı başarılı” sonucu çıkarılmaz.

## 7. Seçici editörlük standardı

Düzeltme sırası:
1. Doğal kelime/ifade değişikliği;
2. Sorunlu dizeyi düzeltme;
3. Gerekirse ilgili kısa pasajı veya kıtayı yeniden kurma;
4. Kullanıcının seçtiği bölümü Gemini ile düzenleme.

Kurallar:
- Güçlü satırlar korunur.
- Sorunun bulunduğu en küçük anlamlı alan düzeltilir.
- Hikâye, karakter, anlatıcı, olay ve ana duygu kullanıcı talimatı olmadan değiştirilmez.
- Kafiye uğruna yeni anlamsız ifade üretilmez.
- Kalite puanı ilk üretimi engellemez.
- Otomatik tam şarkı yeniden yazımı yapılmaz.
- Kullanıcının başlattığı bölüm düzenleme kontrolü korunur.

## 8. Hikâye çeşitliliği ve tema döngüsü standardı

- 32 konumlu döngü: 16 aşk dışı tema ve 16 aşk alt teması, dönüşümlü sıra.
- Sayaç yalnızca başarılı otomatik üretimden sonra ilerler.
- Manuel konu girişi döngü sayacını ilerletmez.
- Döngü ve mevcut sayaç değeri sürüm geçişlerinde korunur.
- Çeşitlilik yalnızca tema adına göre değil; karakter, ilişki, olay, mekân, bakış açısı ve anlatı biçimine göre değerlendirilir.
- Aşk dışı temalar meslek listesine indirgenmez; hayatın içinden ilişkiler ve deneyimler kapsanır.
- Aynı motifler sırf birkaç kelime değiştirilerek yeniden kullanılmaz.
- Önceki motifler yasak listesine dönüştürülmez; tekrar sıklığı ve bağlamı değerlendirilir.

## 9. Test ve kabul standardı

### 9.1 Sabit karşılaştırma
Eski ve yeni yaklaşım aynı:
- Kullanıcı brief'i;
- Ana Music DNA;
- Dil;
- BPM ve vokal koşulları;
- Üretim ayarları
ile karşılaştırılmalıdır.

Rastgele farklı promptlardan alınan puanlar tek başına sürüm etkisini kanıtlamaz.

### 9.2 Kör editoryal değerlendirme
- Sürüm adları değerlendiriciden gizlenir.
- Her kriter bağımsız puanlanır.
- Her puan kanıtla desteklenir.
- Kullanıcı tercihi, editoryal puandan ayrı kaydedilir.
- Metin puanı ve sesli performans puanı ayrı tutulur.

### 9.3 Stage268 kabul koşulları
Yeni yazım yaklaşımı başarılı sayılmadan önce:
1. Aynı altı brief ile eşleştirilmiş karşılaştırma yapılmalı.
2. Ağırlıklı ortalama editoryal kalite yükselmeli.
3. Doğal dil/anlam puanı düşmemeli.
4. En az 4/6 eşleştirmede kör tercih yeni yaklaşım lehine olmalı.
5. Yapay ifade ve anlatı çelişkileri azalmış olmalı.
6. Kullanıcı talimatı, Music DNA ve mimari korumaları bozulmamalı.

Altı şarkı küçük bir örneklemdir; sonuç olumlu sinyal olarak raporlanır, evrensel kanıt veya kesin istatistiksel sonuç olarak sunulmaz. Başarısız ölçüt varsa ilgili kural revize edilir; tüm prompt gereksiz yere uzatılmaz.

### 9.4 Her sürümün test raporu
Her raporda:
- Sürüm/commit ve test koşulları;
- Kullanılan sabit brief'ler;
- Her şarkının kriter puanları;
- Puanların kanıtları;
- Eski/yeni karşılaştırması;
- Kullanıcı tercihi;
- Ses testi sonucu (yapıldıysa);
- Regresyon ve mimari kontrol sonucu;
- Bilinen sınırlamalar
bulunmalıdır.

## 10. Aşamalı geliştirme yol haritası

Bu numaralar planlanan çalışma paketleridir; henüz tamamlanmış sürüm veya kod değişikliği anlamına gelmez. Her aşama test kabul koşullarını geçmeden sonraki aşama tamamlanmış sayılmaz.

| Aşama | Odak | Teslimat / kabul kanıtı |
|---|---|---|
| Stage268 | İnsan gerçeği, taşıyıcı sahne, anlam ilerlemesi, doğal cümle ve seçici editörlük temeli | Tek çağrılı yazım yaklaşımı, odaklı testler ve eşleştirilmiş altı şarkı değerlendirmesi |
| Stage269 | Dil doğallığı, anlatıcı tutarlılığı, klişe ve özgünlük | Dil/ifade kusur testleri ve başlık/tekrar değerlendirmesi |
| Stage270 | Nakarat ve Bridge kalitesi | Nakarat özgüllüğü ve Bridge işlevi için ayrı değerlendirme paketi |
| Stage271 | Music DNA, BPM, hece, vurgu, nefes ve vokal uyumu | Tür bazlı metin kontrolleri ve gerçek ses denemeleri |
| Stage272 | Seçici editörlük ve kullanıcı kontrollü düzeltme | İyi satırları koruyan, en küçük pasajı düzenleyen testler |
| Stage273 | 32 temalı döngü ve hikâye çeşitliliği | Sayaç, manuel konu ve tekrar çeşitliliği regresyon testleri |
| Stage274 | Bütünleşik kalite doğrulaması | Sabit karşılaştırma, kör değerlendirme, ses testi ve tam regresyon raporu |

Aşamalar gerektiğinde yeniden sıralanabilir veya birleştirilebilir; ancak test kanıtı ve koruma kuralları gevşetilmez.

## 11. Teknik ve ürün koruma kuralları

- Mevcut tek lyrics üretim API çağrısı korunur.
- Ayrı story-planner API veya gereksiz ön üretim çağrısı eklenmez.
- Token, maliyet ve gecikme artışı ölçülmeden yeni işlem eklenmez.
- Render Stage252 uyumluluğu korunur.
- Android applicationId `com.songdna.studio` korunur.
- Gradle 8.9 mevcut doğrulanmış yapılandırma olarak korunur.
- 28 müzik/içerik dili ve 14 arayüz dili kaybolmaz.
- Styles + Lyrics ürün akışı korunur.
- Ana Music DNA ve geleneksel/modern tür ayrımı korunur.
- Mevcut 32 temalı döngü ve sayaç davranışı korunur.
- Üretim puanı üretim engeli değildir.
- Otomatik tam şarkı rewrite yoktur.
- Ana dal, Render servisi ve dağıtım kullanıcı onayı olmadan değiştirilmez.
- Debug APK, release imzalı APK veya gerçek cihaz testi yapılmış gibi sunulmaz; her biri ayrı ve doğru biçimde raporlanır.

## 12. Şu anki başlangıç noktası ve raporlama disiplini

Stage267 ikinci altı şarkılık grubun ortalaması 6,82/10 olarak kaydedildi. Bu sonuç önceki test gruplarına göre olumlu bir işarettir; ancak testler aynı brief ve koşullarda kontrollü A/B karşılaştırması olmadığından kesin sürüm etkisi olarak sunulmaz.

Yeni aşamalarda bu sonuç başlangıç göstergesi olarak kullanılacak; her yeni testte:
- Kullanıcının öznel tercihi;
- Kör editoryal puan;
- Gerçek ses performansı;
- Teknik regresyon sonucu
birbirinden ayrı raporlanacaktır.

**Nihai kalite ilkesi:** İnsan gerçeğini bul. Onu taşıyan sahneyi seç. Her bölümde anlamı ilerlet. Doğal cümleyi koru. Şarkının kendi sesini oluştur. Yalnızca gerçekten zayıf olan kısmı düzelt. Sonucu aynı standartlarla test et.

---

**Belge notu:** Bu dosya kalite standardı ve geliştirme planıdır. Tek başına Stage268 veya sonraki aşamaların kodlandığı, test edildiği, APK üretildiği, Render'a dağıtıldığı ya da ana dala birleştirildiği anlamına gelmez.
