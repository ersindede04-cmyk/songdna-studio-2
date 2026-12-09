# Stage251 — Arayüz Çalışma Kuyruğu

Güncelleme: 2026-12-09
Depo: `ersindede04-cmyk/songdna-studio-2`
Dal: `stage251-localization-audit`

## Mevcut kanıtlı durum

- `STAGE251_UI_SIMPLIFICATION_SPEC.md` içindeki 2026-12-09 kayıtlarına göre Müzik Kimliği / Styles alanı üç görev sekmesine, Hikâye / Creative Ideas alanı üç görev sekmesine ayrıldı.
- Mevcut DOM kontrolleri klonlanmadan taşındı; kontrol kimlikleri, değerler ve olay dinleyicileri korunacak şekilde uygulandığı raporlandı.
- Şarkı fikri girişleri tek görünür alanda birleştirildi; iç `c.userStoryRequest` prompt sözleşmesi korundu.
- Tablet CSS 760–1179 px aralığı için düzenlendi. Headless Chromium görünüm kontrolleri 800×1100, 900×1200, 1024×1366 ve 1024×768 boyutlarında yatay taşma olmadan geçti.
- Bu kayıtlar kaynak şartnamesindeki önceki uygulama raporlarıdır; bu yeni kuyruk çalışmasında yeniden çalıştırılmış testler değildir.
- Fiziksel tablet, Android WebView, gerçek dokunmatik döndürme, ekran okuyucu ve 8.1.0 APK doğrulaması hâlâ açık.
- Library'de belirtilen güncel UI kaynak arşivi: `MELODYDNA_8_1_0_STAGE251_UI_SIMPLIFICATION_TABS_SOURCE.zip` (9,584,332 bayt; SHA-256 `a1c94ebd0e201f87387add1a47083a45581e125297556a28c1bdb5a17b850a1b`). Bu oturumda arşiv açılmadı veya hash yeniden hesaplanmadı.

## Önceliklendirilmiş iş kuyruğu

### UI-01 — Kaynak tabanı ve mevcut uygulamanın doğrulanması
- UI kaynak ZIP'ini güvenli şekilde aç; SHA-256, ZIP CRC, yol güvenliği ve kaynak manifestini doğrula.
- İçindeki master progress, QA, manifest ve changelog'u GitHub kayıtlarıyla karşılaştır.
- Root, www, Android assets root ve Android assets/www kaynak kopyalarını karşılaştır.
- Hedefli kontroller: tek şarkı fikri alanı, sekmeler, hamburger yinelenen bağlantıları, seçili değerlerin korunması ve Stage198 Render pinleri.
- Kabul: kaynak tabanı ve test komutları belgelenmeden yeni runtime düzenlemesi yapılmaz.

### UI-02 — Tablet ve dar ekran davranışının doğrulanması
- 7–8 inç dikey, 10–11 inç dikey ve 10–11 inç yatay tablet sınıfları.
- 760–979 px dar tablet, 980–1179 px yatay tablet ve telefon/tablet/masaüstü breakpoint geçişleri.
- Uzun Almanca ve diğer genişleyen çevirilerde sekme, etiket, select ve buton taşmaları.
- Portre/yatay dönüşte textarea, select, checkbox, slider, katalog seçimi ve açık sekme durumunun korunması.
- Üretim eyleminin safe-area ve açık klavye ile örtüşmemesi.
- Headless viewport PASS sonucu fiziksel tablet/WebView PASS yerine yazılmaz.

### UI-03 — Sekme erişilebilirliği ve form sürekliliği
- Tablist/tab/tabpanel ilişkileri; aria-selected, aria-controls ve tabindex.
- ArrowLeft/ArrowRight/Home/End klavye gezinmesi ve görünür odak.
- Sekme değiştirip geri dönmede bütün form değerleri ve katalog seçimleri korunmalı.
- Dar ekranda sekme şeridi yatay kaydırılabilir ve dokunma hedefleri yeterli olmalı.
- Ekran okuyucu sırası ve gizli panellerin erişilebilirlik ağacındaki durumu denetlenmeli.

### UI-04 — 14 dil ekran seviyesi yerelleştirme denetimi
- Sekme başlıkları, yardımcı metinler, placeholder'lar, aria-label/title, hata/durum metinleri ve mobil kısa etiketler.
- Eksik anahtar, yanlış fallback, kaynak dilde sızıntı, anlam kayması ve metin taşması.
- DNA, Music DNA, Vocal DNA ve Intro DNA yazımları korunmalı.
- UI sözlüğü ile Ad-lib metadata çevirileri ayrı envanterler olarak raporlanmalı.

### UI-05 — Uzun form ve bilgi mimarisi incelemesi
- Şarkı fikri, Müzik Kimliği, Düzenleme/Vokal ve Gelişmiş Ayarlar grupları gerçek DOM kontrol envanteriyle eşleştirilmeli.
- Aynı işi yapan yinelenen alanlar sekmelere dağıtılarak gizlenmemeli; önce tekilleştirilmeli.
- Mevcut Geleneksel Üretim, Vokal DNA ve Intro DNA sekmeleri tekrar eden yeni sekmelerle çoğaltılmamalı.
- Sık kullanılan ayarlar ilk görünümde kalmalı; seyrek ayarlar gerektiğinde tek seviyeli gelişmiş gruplara alınmalı.
- Kullanılmayan veya yalnızca görünüşte yinelenen kontrol, event listener ve prompt parametresi kanıt olmadan silinmemeli.

### UI-06 — Görsel tutarlılık ve son regresyon
- Mobil/tablet/masaüstü boşluk, tipografi, buton ve kontrol yoğunluğu.
- 14 dilde uzun metin ve dar ekran regresyonu.
- Styles/Lyrics çıktı sözleşmesi, üretim prompt parametreleri ve katalog ID'leri.
- Stage198 Render backend, API/auth sözleşmesi ve tek GEMINI_API_KEY düzeni değişmeden kalmalı.
- APK/CI yalnızca 8.1.0 / versionCode 96 kaynak ve build tanımı doğrulandıktan sonra çalıştırılmalı.

## Çalışma kuralları

1. Küçük ve geri alınabilir UI kararlarında onay bekleme; mevcut davranış veya prompt sözleşmesini değiştiren kararları kanıtla.
2. Her kaynak değişikliğinden sonra ilgili testleri çalıştır.
3. Çalıştırılmayan fiziksel cihaz, WebView, ekran okuyucu, APK veya canlı servis testini PASS olarak raporlama.
4. Her tamamlanan fazı ayrı GitHub commit'i olarak kaydet; master progress, QA, manifest, changelog ve handoff dosyalarını eşitle.
5. Stage198 Render entegrasyonunu ve çalışan özellikleri koru.
6. Bu kuyruk bir planlama kaydıdır; runtime kodu değiştirmez ve UI fazı tamamlanmış sayılmaz.
