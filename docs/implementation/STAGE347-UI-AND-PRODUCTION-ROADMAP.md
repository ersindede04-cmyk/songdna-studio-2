# Stage347 — Arayüz ve Prodüksiyon Geliştirme Planı

## Amaç
MelodiDNA'nın mevcut üretim davranışını ve kalite kazanımlarını koruyarak mobil arayüzü sadeleştirmek, gelişmiş prodüksiyon seçeneklerini birbirinden bağımsız hale getirmek ve kontrollü yeni prodüksiyon modları eklemek.

## Uygulama sırası

### P0 — Arayüz bilgi mimarisi
1. Ana üretim/istek alanı ekranda görünür kalır.
2. Gelişmiş ayarlar üç sekmeye ayrılır: Müzik, Vokal, Şarkı Yapısı.
3. Mevcut artı/eksi açılır-kapanır panel davranışı korunur.
4. Sekmeler arasında geçişte girilmiş değerler ve seçimler korunur.
5. Hamburger menü, tema, dil ve mevcut ekran akışları korunur.
6. Telefon ve tablet yerleşimleri ayrı ayrı doğrulanır; dikey kaydırma azaltılır.

**Güvenlik sınırı:** Bu aşama yalnızca görünüm ve kontrol yerleşimini değiştirir. Üretim API parametreleri, adları, varsayılanları, Gemini çağrı sırası, motor sorumlulukları ve mevcut prompt oluşturma akışı değiştirilmez.

### P1 — Bağımsız prodüksiyon kontrolleri
- Dinamik Tür Prodüksiyonu: isteğe bağlı üçüncü mod; ana tür kimliğini korur, yalnızca seçilen ana türle uyumlu alt profilleri dönüşümlü kullanır. Aynı alt profilin arka arkaya tekrarı önlenir.
- Ad-lib: bağımsız aç/kapat, yoğunluk, yerleşim ve çeşitlilik.
- Vokal: bağımsız karakter, yoğunluk, yerleşim ve işleniş/doğallık kontrolleri.
- Şarkı yapısı: bölüm seçimi ve geçiş tercihleri isteğe bağlıdır; her şarkıya intro, bridge veya outro zorunlu eklenmez.
- Süre rehberi: tür, BPM, vokal yoğunluğu ve enstrümantal boşluklardan hedef süre aralığı önerilir. Süre garantisi verilmez; boş tekrarlarla şişirme yapılmaz.

### P1 — Kültürel söz varlığı entegrasyonu
Stage346 kültürel profilleri ayrı ve açık seçimle çağrılır. Alevi-Bektaşi ritüel terimleri, seçilmemiş genel halk müziği üretimine sızmaz. Hiçbir ozanın sözleri kopyalanmaz veya birebir üslup taklidi yapılmaz.

### P1 — Şarkı sözü kalite denetimi
Yeni denetim motoru eklenmez. Mevcut motorların görev dağılımı korunur. Gelişim bölümü yeni olay/sonuç üretmeli; nakarat ana çatışmayı taşımalı; uzun dizeler vokal akışından geçirilmeli; başlık, nakarat ve final tematik bütünlük göstermeli. Denetleyici önerileri mevcut hikâye, çatışma, bakış açısı ve duygu niyetinden kopmamalı.

## Zorunlu geriye dönük uyumluluk
- Mevcut üretim modu ve varsayılan davranışlar korunur.
- Yeni kontroller varsayılan olarak mevcut kullanıcı davranışını değiştirmez.
- Mevcut API parametre isimleri değiştirilmez; gerekiyorsa yeni alanlar opsiyonel ve geriye uyumlu eklenir.
- Gemini çağrı sırası ve sayısı artırılmaz; yeni bir kalite denetim katmanı oluşturulmaz.
- Web ve Android WebView varlıkları eşitlenir.
- Dil, tema, tablet ve telefon akışları regresyon testine alınır.

## Doğrulama kapıları
1. Gerçek ve güncel uygulama kaynak paketinin doğrulanması.
2. UI değişikliklerinin web ve Android kopyalarına aynı şekilde uygulanması.
3. JavaScript sözdizimi, kaynak senkronizasyonu ve mevcut testler.
4. Sekme geçişi/değer koruma ve dar ekran kontrolleri.
5. Her ana müzik türünde en az bir üretim regresyonu.
6. API isteklerinin önce/sonra karşılaştırması.
7. Tüm kontroller yeşil olmadan APK yayımlanmaz.

## Kaynak engeli / mevcut durum
Stage346 inceleme dalında UI'nin asıl kaynak dosyaları (ör. `www/index.html`, `www/app.js`) bulunmuyor; dalda yalnızca kültürel sözlük çalışma zamanı kopyaları ve Android Gradle kabuğu mevcut. Depoda görünen Stage254 kaynak ZIP'i, Stage345/346 için doğrulanmış güncel uygulama kaynağı değildir. Bu nedenle UI'ye körlemesine patch uygulanmayacak. Güncel, tam Stage345/346 kaynak paketi veya onun doğru GitHub referansı temin edildiğinde P0 doğrudan uygulamaya alınacaktır.

## Sıralama kararı
Önce P0 arayüz bilgi mimarisi; sonra bağımsız ad-lib/vokal/şarkı yapısı kontrolleri; ardından dinamik tür prodüksiyonu ve süre rehberi; paralel olarak Stage346 kültürel söz varlığı CI doğrulaması. Son aşamada tam regresyon ve APK.
