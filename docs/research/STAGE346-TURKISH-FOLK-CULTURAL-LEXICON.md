# Stage346 — Türk Halk Müziği Kültürel Söz Varlığı Araştırması

## Amaç
Türk Halk Müziği ana türü seçildiğinde tek bir genel halk dili yerine, kullanıcının seçtiği kültürel anlatım profiline göre ilgili söz varlığı adaylarını sunmak. Bu çalışma mevcut 16 kütüphane / 402 kayıtlı Stage343 temelini silmez veya değiştirmez; yedi ayrı, bağlama duyarlı Türk Halk Müziği profili ekler.

## Eklenen profiller
- Karacaoğlan: sade ve samimi halk şiiri, Yörük-Türkmen sözlü kültürü, doğa/sevda/yol/gurbet söz varlığı.
- Alevi-Bektaşi deyiş/nefes: ikrar, erkân, rızalık, talip, musahip, zakir, cem, meydan, deyiş, nefes, semah, düvazimam, gülbenk, mersiye, miraçlama gibi terimler.
- Şah Hatayi / Hatayi mahlaslı sözlü gelenek: Hakk, Hakk-Muhammed-Ali, niyaz, Hû, gerçeklerin demi, erenler, pir, mürşit, dergâh, sır, nur ve devriye gibi kavramlar.
- Pir Sultan Abdal geleneği: hak, adalet, zulme karşı duruş, vicdan, halkın sesi, turna motifi, taşlama ve direnç anlatımı.
- Âşık Mahzuni Şerif geleneği: halkın gündelik dili, emek, geçim, adalet, yoksulluk, köy-kent dönüşümü ve toplumsal eleştiri söz varlığı.
- Modern türkü: bugünün konuşma diliyle halk anlatımı arasındaki köprü; arkaik kelime zorunluluğu yok.
- Yöresel ağız: bölgesi doğrulanmamış kelimeyi belirli bir yöreye mal etmeyen, kaynak doğrulamalı başlangıç kümesi.

## Kayıt sayısı
- Önceki Stage343/345 temelindeki 402 kayıt korunur.
- Bu aşamada yedi profil dosyasına toplam 100 yeni kayıt eklenir.
- Yeni toplam: 23 JSON koleksiyonu, 502 kayıt.

## Veri ilkeleri
1. Bu kayıtlardaki ifadeler şarkı sözü alıntısı değildir; özgün söz varlığı ve editoryal kullanım adaylarıdır.
2. Bir kelimenin ozan tarafından icat edildiği veya yalnızca ona özgü olduğu iddia edilmez. Şairin şiirlerinde tespit edilmiş deyim, genel dildeki deyim ve editoryal olarak türetilmiş ifade ayrı tutulur.
3. Ağız kelimeleri için il/ilçe atfı ancak kaynak açıkça destekliyorsa yapılır. "Gari", "uşak", "bre" gibi biçimlerde kullanım ve anlam bölgeden bölgeye değişebileceğinden yanlış genelleme yapılmaz.
4. Alevi-Bektaşi ritüel/inanç terimleri yalnızca kullanıcı bu kültürel profili açıkça seçtiğinde veya isteğinde açıkça belirttiğinde kullanılır. Genel Türk Halk Müziği seçimi bu terimleri otomatik olarak etkinleştirmez.
5. Şah Hatayi, Pir Sultan Abdal, Karacaoğlan veya Âşık Mahzuni Şerif'in ayırt edici üslubunu taklit etmek ya da eserlerinden söz kopyalamak hedeflenmez. Tarihsel/kültürel dil özellikleri tanımlanır; yeni ve özgün söz üretilir.
6. Profil sözlükleri isteğe bağlı ipuçlarıdır; kelimeler zorunlu olarak şarkıya serpiştirilmez. Hikâye, karakter, dönem, yöre, tema ve melodik akışla uyum aranır.
7. Yedi profil dosyası selector.js üzerinden mevcut retrieveLexicalPacket API'sine bağlanır. Beş kayıtlık varsayılan prompt paketi ve mevcut Stage288 entegrasyonu korunur. Yeni denetim motoru veya Gemini çağrısı eklenmez.

## Araştırma kaynakları
- TDV İslâm Ansiklopedisi, "Karacaoğlan": https://islamansiklopedisi.org.tr/karacaoglan
- Sıtkı Soylu, "Karacaoğlan Şiirlerinin Etkinlik ve Kalıcılığının Sırları", Çukurova Üniversitesi Türkoloji: https://turkoloji.cu.edu.tr/CUKUROVA/sempozyum/semp_2/soylu.pdf
- Sıtkı Soylu, "Karacaoğlan Sözlüğü ve Metin Bozuklukları Üzerine Düşünceler": https://turkoloji.cu.edu.tr/CUKUROVA/sempozyum/semp_1/muzbeg.pdf
- Uğur Özgür (2022), "Karacaoğlan’ın Şiirlerinde Deyimlerin Varlığı", ANKARAD 3(6), DOI:10.53838/ankarad.1220475: https://dergipark.org.tr/tr/pub/ankarad/article/1220475\n- Sıtkı Soylu, "Karacaoğlan Sözlüğü ve Metin Bozuklukları Üzerine Düşünceler": https://turkoloji.cu.edu.tr/CUKUROVA/sempozyum/semp_1/muzbeg.pdf
- TEİS, "Hatâyî, Şâh İsmail": https://teis.yesevi.edu.tr/madde-detay/sah-ismail-hatayi
- Ahmet Keskin (2017), "Hakk-Muhammed-Ali Dedim: Şah Hatâyî Şiirinde Estetik Bir Dinamik Olarak Niyaz ve Kaynakları": https://abked.de/tr/article/view/32\n- Eva Csaki (2024), "Şah İsmail Hatayi Şiirlerine Dair": https://abked.de/tr/article/view/482
- Zeynep Oktay & Ulaş Özdemir, "Deyiş in Transmission: Alevi Poetry and Music as Religious Tradition", New Perspectives on Turkey 74, DOI:10.1017/npt.2025.10045: https://www.cambridge.org/core/journals/new-perspectives-on-turkey/article/deyis-in-transmission-alevi-poetry-and-music-as-religious-tradition/14730842ED81123720424B283E51421D
- T.C. Kültür ve Turizm Bakanlığı, "Alevi-Bektaşi Ritüeli Semah": https://yakegm.ktb.gov.tr/TR-345113/alevi-bektasi-ritueli-semah.html\n- TDV İslâm Ansiklopedisi, "Pîr Sultan Abdal": https://islamansiklopedisi.org.tr/pir-sultan-abdal\n- Ayşegül Utku Günaydın, "Pir Sultan Abdal Şiirlerinde Anlatıcının Konumu": https://isamveri.org/pdfsbv/D02414/2008_79/2008_79_GUNAYDINA.pdf\n- Salahaddin Bekki, "1980 Sonrası Âşık Şiirinde Siyasi Söylemler": https://dergipark.org.tr/tr/pub/littera/article/205875\n- Fatma Pınar Kuzu (2018), "Pir Sultan Abdal’ın Şiirlerinde Turna Motifi": https://dergipark.org.tr/tr/pub/tkhcbva/article/1157280
- TDV İslâm Ansiklopedisi, "Bektaşî Mûsikisi": https://islamansiklopedisi.org.tr/bektasi-musikisi
- Ahmet Keskin, "Hakk-Muhammed-Ali Dedim: Şah Hatâyî Şiirinde Estetik Bir Dinamik Olarak Niyaz ve Kaynakları": https://abked.de/en/article/download/32/22
- DergiPark, "Âşık Mahzunî Şerif ve Geçiş Dönemleri": https://dergipark.org.tr/tr/pub/mahder/article/1414069\n- "İşlevsel Halkbilimi Kuramına Göre Âşık Mahzuni Şerif’in Şiirlerinde Tespit Edilen Yeni İşlevler": https://dergipark.org.tr/en/download/issue-full-file/31319#page=194
- "İşlevsel Halkbilimi Kuramına Göre Âşık Mahzuni Şerif’in Şiirlerinde Tespit Edilen Yeni İşlevler": https://dergipark.org.tr/en/download/issue-full-file/31319
- TDK, Türkiye Türkçesi Ağız Araştırmaları Veri Tabanı: https://agiz.tdk.gov.tr/
- TDK Ağız Çalıştayı Bildirileri (2024), "Yeni Derleme Sözlüğü Üzerine": https://tdk.gov.tr/wp-content/uploads/2024/10/Agiz-Calistayi-Bildirileri-3.10.2024-TDK.pdf
- T.C. Kültür ve Turizm Bakanlığı, Türk Halk Edebiyatı yayını: https://ekitap.ktb.gov.tr/

## Bilimsel ve kültürel sınırlamalar
- Karacaoğlan'a atfedilen şiirlerin bir kısmında aidiyet/varyant tartışmaları bulunduğu için tek bir şiir metni kesin kaynak kabul edilmez.
- Hatayi mahlasıyla dolaşan şiirlerin tümü tarihsel Şah İsmail'e kesin biçimde atfedilemez; sözlü gelenek içinde mahlas ve metin varyantları oluşmuştur.
- Alevi toplulukları ve sürekleri homojen değildir. Terimler ve ritüel uygulamalar yöre/topluluk bağlamıyla birlikte ele alınmalıdır.
- Âşık Mahzuni Şerif profili onun eserlerinden kopya içermez; araştırmalarda tarif edilen geniş toplumsal tema alanlarından hareketle özgün söz varlığı sunar.
- TDK ağız veritabanı araştırma kataloğu başlangıç noktasıdır; bu aşamadaki bölgesel kayıtlar kapsamlı bir ağız atlası veya eksiksiz yerel sözlük iddiası taşımaz.

## Bu aşamanın dışında kalan işler
Saz seçimi, çalgı icra tekniği, usul/ritim, melodik tavır ve vokal icra için ayrı bir **müzikal kültür profili** katmanı sonraki geliştirme aşamasında hazırlanmalıdır. Bu sözlük genişlemesi, henüz bu müzikal profilleri üretim promptuna bağlamış sayılmaz.
