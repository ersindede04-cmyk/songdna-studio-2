# Stage252 Kullanıcı Testi — Kaynak Paketi

Tarih: 2026-12-09
Sürüm kimliği: 8.1.0 / versionCode 96
Geliştirme hattı: Stage252

## Amaç
Bu paket, Stage252 Faz 1 ve Faz 2 kaynak değişikliklerini ve doğrulama kayıtlarını tek arşivde saklar. Ad-lib metadata çevirilerinin ve mevcut arayüz/üretim akışının kullanıcı tarafında kontrol edilmesi için hazırlanmıştır.

## Test senaryoları
1. Uygulamanın açılması ve ana ekranın yüklenmesi.
2. “Şarkı fikrini anlat” alanı ile görev sekmelerinin görünmesi.
3. Ad-lib ekranında Placement, Delivery ve Caution alanlarının açılması.
4. Türkçe arayüzde örnek ifadelerin doğru alanda görünmesi: “Melodik cevap”, “Nakarat girişleri”, “Kıta arası veya perküsyon boşluğu”, “İki eşit kısa hece; groove ile kilitlenir”, “Söylenebilir, melodik ve kısa”, “Kullanıcı seçimi; ölçülü kullan”.
5. Arayüz dili değiştirildiğinde Ad-lib alanlarının seçilen dilde görüntülenmesi.
6. Dil değişiminden sonra metinlerin karışmaması, boş kalmaması veya kesilmemesi.
7. Ad-lib seçimlerinin şarkı üretim akışına aktarılması ve mevcut akışı bozmaması.
8. Telefon/tablet ekranında taşma, üst üste binme, yatay kayma veya erişilemeyen kontrol bulunup bulunmadığının kontrolü.

## Hata kaydı
Her bulguda cihaz modeli, Android sürümü/tarayıcı, arayüz dili, ekran ve adımlar, beklenen/gerçekleşen davranış, ekran görüntüsü ve tekrar sıklığı kaydedilmeli.

## Test sınırları
- Bu arşiv kaynak kodudur, APK değildir.
- Bu teslim öncesinde APK kurulumu, fiziksel telefon/tablet, Android WebView veya gerçek kullanıcı oturumu testi yapılmadı.
- Canlı Render/Gemini çağrısı veya üretim testi yapılmadı.
- Otomatik regresyon testlerinin PASS olması gerçek cihaz/kullanıcı doğrulamasının yerine geçmez.

## Çalışma sırası
Ad-lib metadata çevirisi Faz 2 sonunda durduruldu. Kullanıcı testleri ve arayüz/akış geri bildirimleri önceliklidir. Yeni çeviri eklenmeyecek. Bulgular geldikten sonra kritik arayüz ve işlev sorunları düzeltilecek; çeviriye daha sonra 69/470 kapsamından devam edilecek ve tamamlanan ifadeler tekrar çevrilmeyecek.
