# MelodiDNA — Hikâye Çeşitliliği ve Editoryal Tasarım Kütüphanesi
**v1.0 · 16 Aralık 2026 · Stage314 tabanı:** `2e2336e1409d349decab51bfb0e2b49c43d2f90f`

## Amaç
Bu kütüphane Gemini'ye hazır hikâye dikte etmez. MelodiDNA tema döngüsünü, editoryal çerçeveyi, tür/dil standartlarını ve yakın geçmişteki tekrarları önleme malzemesini sağlar; özgün hikâyeyi ve şarkıyı Gemini üretir. Ana ilke: **önce hikâyenin editoryal tasarımı, sonra söz yazımı.** Karakter, olay, amaç, çatışma, seçim, sonuç, anlatıcı ve duygusal hareket bir bütün olarak düşünülür. Nesne ve mekânlar hikâyenin ihtiyacından doğar.

## Zorunlu aşk–aşk dışı döngüsü
Otomatik üretimde kesin sıra: **AŞK → AŞK DIŞI → AŞK → AŞK DIŞI → ...**
- İki ardışık otomatik üretim aynı kategori olamaz.
- Kullanıcının verdiği hikâye/fikir korunur; döngü uğruna başka kategoriye zorlanmaz.
- Kullanıcı fikri kategorilendirilip geçmişe kaydedilir; sonraki otomatik üretim karşıt kategoriden devam eder.
- Kullanıcının açık kategori seçimi o üretim için önceliklidir; sonraki otomatik üretim karşıt kategoriye geçer.
- İlk kategori ürün kararıyla belirlenir. Durum kalıcı ve sürümlemeli saklanır; depolama hatasında güvenli fallback uygulanır.
- Aşk yalnızca ayrılık/özlem; aşk dışı yalnızca toplumsal sorun değildir.

## Araştırma dayanağı
Alberhasky & Durkee'nin 2024 PLOS ONE çalışması 12.280 şarkı sözü ve 2.823 hit şarkıyı inceleyerek şarkılarda sahne kurma, olay ilerletme ve bilişsel gerilimden oluşan anlatı yayını raporlar. Türler arasında farklılıklar görülür: rap/country sahneyi daha ayrıntılı kurabilir; pop daha hızlı olay ilerletebilir ve iç çatışmayı öne çıkarabilir. Dolayısıyla tek bir anlatı şablonu bütün türlere uygulanmamalıdır.
Türk halk şiiri araştırmaları biçim ile türü ayırır: biçim ölçü/nazım birimi/uyak gibi dış yapıyı; tür ana duygu, içerik ve anlamı etkileyen mecazları kapsar. Mâni, türkü, koşma, semai, destan gibi biçimlerin yanında güzelleme, koçaklama, taşlama, ağıt, ninni, nefes gibi türler farklı işlevler taşır. Geleneksel dil birkaç yöresel kelime eklemek değil, yaşayan söyleyiş ve kültürel bağlamdır.

### Kaynaklar
1. Alberhasky & Durkee (2024), “Songs tell a story: The Arc of narrative for music”, PLOS ONE 19(5), e0303188. https://doi.org/10.1371/journal.pone.0303188
2. Nurettin Albayrak (2009), “Türk Halk Şiirinde Biçim ve Tür Sorunu”, Motif Akademi. https://dergipark.org.tr/tr/pub/mahder/article/406937
3. T.C. Kültür ve Turizm Bakanlığı, “Sözlü Anlatımlar”. https://www.kulturportali.gov.tr/mrepo/eKitap/eb-SozluAnlatimlar/files/assets/common/downloads/publication.pdf
4. T.C. Kültür ve Turizm Bakanlığı, “Variety Within Minstrel Literature”. https://www.ktb.gov.tr/EN-117855/variety-within-minstrel-literature.html
5. Açık tam metin: https://pmc.ncbi.nlm.nih.gov/articles/PMC11098490/

## 64 ana yaratıcı hikâye alanı
Başlıklar sabit senaryo değil, farklı karakter ve olaylara açılan geniş alanlardır.

### Aşk / romantik ilişkiler (32)
1. İlk karşılaşma ve merak
2. Karşılıklı sevgi ve yakınlık
3. Tutku ve çekim
4. Kavuşma ve yeniden buluşma
5. Uzak mesafe ve zaman
6. Ayrılık ve kopuş
7. Güven ve sadakat
8. Kıskançlık ve güvensizlik
9. İmkânsız/engellenmiş aşk
10. Gizli aşk ve söylenemeyenler
11. Karşılıksız sevgi
12. Yanlış zaman ve kaçırılmış fırsat
13. Barışma ve affetme
14. İlişkide dönüşüm ve olgunlaşma
15. Birlikte büyümek ve ortak hayat
16. Evlilik ve bağlılık
17. Aşk ve özgürlük dengesi
18. Aile/çevre etkisi
19. Kuşaklar arası aşk hikâyeleri
20. Yas ve kayıp sonrası sevgi
21. İkinci bahar ve geç yaşta aşk
22. Dijital çağda yakınlık
23. Güç dengesi ve eşitsizlik
24. Fedakârlık ve bedel
25. Aşk üçgeni ve rekabet
26. Yeniden başlayan ilişki
27. Aşkın bitişinden sonra kimlik
28. Birlikteyken yalnız hissetmek
29. İlişkiyi değiştiren küçük dönüm anları
30. Aşk ve ahlaki seçim
31. Kültürler/yaşam tarzları arasında aşk
32. Aşkın neşesi, oyunu ve hafifliği

### Aşk dışı insan deneyimleri (32)
1. Aile bağı ve kuşaklar
2. Dostluk ve yoldaşlık
3. Kayıp ve yas
4. Göç ve yer değiştirme
5. Aidiyet ve kökler
6. Kendini bulma ve kimlik
7. Özgürlük ve bağımsızlık
8. Adalet ve haksızlık
9. Toplumsal dayanışma
10. Yoksulluk ve ekonomik baskı
11. Emek ve görünmeyen katkı
12. Hayal ve hedef peşinde gitmek
13. Başarı ve bedeli
14. Başarısızlık ve yeniden ayağa kalkma
15. Vicdan ve ahlaki ikilem
16. Pişmanlık ve telafi
17. Cesaret ve korkuyla yüzleşme
18. Zaman ve yaş alma
19. Çocukluk ve hafıza
20. Ebeveynlik ve bakım sorumluluğu
21. Kardeşlik ve aile içi kırılma
22. İnanç, anlam ve manevi arayış
23. Doğa ve insanın yeri
24. Toplumsal değişim ve kuşak çatışması
25. Teknoloji ve dijital yalnızlık
26. Savaş, kriz ve belirsizlik (insan odağında, şiddeti yüceltmeden)
27. Barış ve uzlaşma
28. Liderlik ve sorumluluk
29. Rekabet ve hırs
30. Sanat, üretim ve yaratıcı mücadele
31. Toplumsal hafıza ve ortak geçmiş
32. Mizah, hayatın absürtlüğü ve küçük zaferler

## Çok eksenli hikâye tasarımı
Konu başlığı tek başına çeşitlilik sağlamaz. Her üretimde uygun kombinasyonla şu eksenler değiştirilir:
- **Dramatik motor:** kararın sonucu, sır, karşılaşma, kaçan fırsat, kayıp/kazanım, yolculuk/dönüş, yüzleşme, dayanışma, yanlış anlaşılma, tutulan/bozulan vaat, sınır koyma, düzen değişikliği.
- **Karakter/ilişki:** tek anlatıcı, iki kişi, aile, dost, kuşak, topluluk, rakip, tanık, otorite; eşit veya değişen güç dengesi.
- **Bakış açısı:** birinci kişi, ikinci kişiye sesleniş, üçüncü kişi, iç ses, karşılıklı sesler, çoğul anlatıcı, geçmişteki kendine sesleniş, tanık.
- **Zaman:** doğrusal, ortadan başlama, sondan geriye dönüş, şimdi/hatıra geçişi, tek dönüm anı, kısa sahne montajı.
- **Duygusal hareket:** neşe, gerilim, umut, öfke, kırılganlık, gurur, şefkat, merak, özgürleşme, buruk mizah; duygu şarkı içinde dönüşebilir.
- **Sonuç:** çözülme, açık uç, kabulleniş, yeniden başlama, bedel ödeme, uzlaşma, ayrışma, gerçeği öğrenme, yeni sorumluluk, umudu seçme.

## Nesne ve mekân politikası
Önceki testlerde aşırı tekrar eden kahve fincanı, çay bardağı, mutfak/masa, eski ceket, fiş/mektup, eski ev ve gece odası otomatik motif olarak seçilmez; yasak da değildir. Önce insan, olay ve çatışma tasarlanır. Nesne/mekân yalnızca hikâyede işlevi veya duygusal anlamı varsa kullanılır. Rastgele dekor ekleyerek çeşitlilik sağlanmaz; her hikâyede nesne bulunması gerekmez.

## Dil ve söz yazarlığı standardı
**Modern türler:** Güncel ve yaşayan Türkçe. Rap/trap doğal, ritmik ve doğrudan; pop akıcı ve melodik; duygusal türler incelikli ama anlaşılır. Zorlama kafiye, anlam dışı/mekanik kelime, yapay devrik cümle ve doldurma dize yok. Ritim/kafiye anlamı bozamaz. Her dize söylenince de doğal duyulmalı.
**Geleneksel türler:** Halk ağzında gerçekten yaşayan kelimeler ve deyişler; geleneksel söyleyiş, sözlü kültür ve bağlam. Yöresel ağız ancak tür/yöre gerektiriyorsa; uydurma ağız ve folklor taklidi yok. Eski kelime sırf eski görünsün diye kullanılmaz. Güzelleme, ağıt, koçaklama, taşlama, destan, deyiş, nefes gibi işlevler karıştırılmaz. Modern pop/rap kalıpları geleneksel anlatıya taşınmaz.

## Gemini prompt ilkesi
Gemini'ye tek, açık, tekrarsız yaratıcı görev verilir. MelodiDNA; tema kategorisi/alanı, kullanıcı fikri, ana tür/dil, geleneksel veya modern dil standardı, kısa editoryal ölçütler ve yakın geçmişte tekrar edilmemesi gereken kombinasyonları sağlar. Gemini kullanıcı fikrini korur; fikir yoksa aynı lyrics-generation çağrısında hikâyeyi kendisi kurar, karakter/olay/çatışma/bakış açısı/atmosfer/sonuç tutarlılığını sağlar ve sözleri türe göre yazar.
**Yok:** ikinci Gemini çağrısı, ayrı hikâye endpoint'i, yerel tam hikâye motoru, yinelenen talimatlar, yeni puan kapısı, otomatik tam şarkı rewrite. Stage285 doğallığı ve yedi tür reçetesi korunur. Çıktı Suno Styles + Lyrics.

## Üretim geçmişi ve tekrar önleme
Son 30 üretim için küçük metadata: sıra ve kategori, yaratıcı alan, dramatik motor/çatışma, karakter/ilişki, bakış açısı, anlatı düzeni, atmosfer/duygusal hareket, sonuç, başlık ve kısa özet/fingerprint, gerekiyorsa motif. Tam şarkı sözleri tekrar tekrar Gemini'ye gönderilmez. Şema sürümlenir, bozuk kayıt normalize edilir. Kategori sırası deterministiktir; alanlar karıştırılmış deste mantığıyla dolaşır ve yakın geçmişteki benzer kombinasyonlar cooldown alır. Kullanıcı fikri önceliklidir ama geçmişe kaydedilir. Depolama yoksa uygulama çökmemeli ve yanlış sıra garantisi vermemelidir.

## Kalite denetimi
Korunan yedi ölçüt: (1) hikâye özgünlüğü, (2) doğal Türkçe, (3) anlatı tutarlılığı, (4) duygusal derinlik, (5) nakarat akılda kalıcılığı, (6) tür uyumu, (7) yapı/geçişler. Puanlar dürüst ve ölçülü; düşük puan ilk üretimi engellemez. Denetim teşhis ve kullanıcı kontrollü bölüm iyileştirmesi sağlar; otomatik tam şarkı yazmaz. Yalnızca kelime/nesne değişmişse yeni hikâye sayılmaz; amaç, neden, çatışma, karar ve sonuç farklı olmalıdır.

## Uygulama ve test planı
1. Stage314 tabanı korunur; main'e dokunulmaz.
2. Stage302 gerçek kaynak kodu incelenir; işe yarayan çeşitlilik mantığı alınır, eski sabit hikâye motoru aynen geri getirilmez.
3. Bu kütüphane proje kaynağına eklenir.
4. Tema sırasını saklayan seçici ve 64 kompakt kategori kaydı uygulanır; son 30 kayıt anlamsal benzerlik karşılaştırmasında, son 8 kategori özeti Gemini bağlamında kullanılır. 32 aşk ve 32 aşk dışı alan kendi kategorisinde tamamı dolaşılmadan tekrar edilmez.
5. Gemini promptu tek, sade yaratıcı briefe çevrilir.
6. Kullanıcı hikâyesi/kategori override test edilir.
7. Otomatik testler: Aşk/Aşk dışı/Aşk/Aşk dışı, 64 alan havuzu, cooldown, bozuk storage, metadata sınırı, tek `/api/lyrics` çağrısı.
8. Modern/geleneksel dil kuralları ayrı test edilir; runtime mirror/build/package testleri tamamlanır.
9. Yeni APK oluşturulur; en az dört ardışık gerçek üretim yedi ölçütle değerlendirilir. Otomatik test, yaratıcı kalite kanıtı değildir.

## Kabul ölçütleri
Tema sırası hatasız; kullanıcı fikri korunmuş; aşk ve aşk dışı havuzları kendi içinde zengin; hikâye farkı nesne değişiminden ibaret değil; geleneksel/modern Türkçe ayrı; prompt tekrarsız; tek üretim çağrısı; Stage285 doğallığı ve yedi tür reçetesi korunmuş; gerçek kalite gerçek Gemini çıktısıyla ölçülmüş olmalıdır.

**Durum:** Araştırma/tasarım tabanı. Bu belge tek başına kodun uygulandığı veya APK üretildiği anlamına gelmez.

## 13. Stage315 uygulama ayrıntıları

- Aşk ve aşk dışı havuzları ayrı 32'şer alandan oluşur. Otomatik üretim ilk kez başlıyorsa aşk kategorisinden başlar; her başarılı teslimden sonra karşıt kategoriye geçer.
- Seçilen kategori kaydı yalnızca şarkı sözü başarıyla üretildikten sonra kalıcılaştırılır. Boş/başarısız üretim sırayı ilerletmez.
- Her kategorideki 32 alan, son 64 kompakt üretim kaydı içinde kullanılmış alanlar üzerinden takip edilir; aynı kategori alanları 32'lik havuz tamamlanmadan tekrarlanmaz. Çok eksenli benzerlik puanı son 30 kayıtla hesaplanır.
- Gemini'ye son sekiz üretimin yalnızca kısa kategori/alan özeti verilir; tam eski sözler tekrar prompta yığılmaz.
- Aşk alanlarında ilişki ekseni romantik bağla uyumludur; aşk dışı alanlarda romantik partner seçilmez. Böylece seçilen kategori ile karakter ilişkisi çelişmez.
- Kullanıcının kendi hikâyesi otoritedir; otomatik tema/olay seçimi bu fikri değiştirmez. Kullanıcı fikri kategorilendirilip kaydedilir ve sonraki otomatik üretim karşıt kategoriden sürer.
- Stage302/303'ün eski `songdna_story_diversity_v2` sayacından son kategori bilgisi taşınır; yeni sürüm eski sırayı sıfırlamadan devam etmeye çalışır.
- Yeni seçici bir hikâye yazarı değildir. Gemini'ye tema ve yaratıcı eksenlerden oluşan kısa malzeme verir; gerçek karakterleri, olayları, diyalogları ve şarkı anlatısını Gemini kurar.
- Tek `/api/lyrics` üretim çağrısı korunur; ayrı hikâye planlayıcı veya ikinci Gemini çağrısı eklenmez.

**Uygulama durumu (16 Aralık 2026):** Stage315 seçici motoru, uygulama entegrasyon yaması, prompt sadeleştirmesi ve 14 odaklı otomatik test yeni geliştirme dalında hazırlandı. Yerel kaynak tabanında 14/14 Stage315 testi geçti. Android APK build'i henüz tamamlanmadı; GitHub Actions doğrulaması ve gerçek Gemini şarkı çıktılarının editoryal değerlendirmesi ayrıca yapılmalıdır. Main dalı ve Render dağıtımı değiştirilmedi.
