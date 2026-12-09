# MelodiDNA Stage252 — Kullanıcı Test Paketi

Tarih: 2026-12-09 | Sürüm kimliği: 8.1.0 | Android versionCode: 96
applicationId: `com.songdna.studio`

## Amaç ve sınırlar
Bu paket mevcut Stage252 kaynak durumunun kullanıcı tarafında sınanması içindir. Ad-lib metadata çevirileri Faz 2 sonunda geçici olarak durduruldu; bu pakette yeni çeviri veya yeni arayüz değişikliği yapılmadı. Bu ZIP bir APK değildir. APK üretimi, fiziksel Android cihaz, WebView/tablet ve canlı Render/Gemini uçtan uca testleri henüz doğrulanmadı. Test edilmemiş bir akışa PASS vermeyin.

## Test senaryoları
Her satırı PASS / FAIL / BLOCKED / NOT TESTED olarak işaretleyin.

| ID | Alan | İşlem | Beklenen sonuç |
|---|---|---|---|
| U01 | Açılış | Uygulamayı açın | Ana ekran hatasız yüklenir |
| U02 | Dil | Arayüz dilini değiştirin | Görünür metinler seçilen dile güncellenir |
| U03 | Şarkı fikri | “Şarkı fikrini anlat” alanına metin girin/düzenleyin | Metin girilir ve kaybolmaz |
| U04 | Çalışma sekmeleri | Altı görev sekmesini sırayla açın | Her sekme doğru içeriği gösterir |
| U05 | Music DNA | Seçenekleri değiştirin | Seçimler tutarlı güncellenir |
| U06 | Vocal DNA | Vokal seçeneklerini değiştirin | Seçimler doğru görüntülenir |
| U07 | Intro DNA | Intro seçeneklerini değiştirin | Seçimler doğru görüntülenir |
| U08 | Ad-lib | Placement/delivery/caution alanlarını inceleyin | Seçimler ve açıklamalar uyumludur |
| U09 | Styles/Lyrics | Her iki alanı kullanın | Alanlar birbirinin verisini ezmez |
| U10 | Üretim | Test girdisiyle üretimi başlatın | Başarı veya anlaşılır hata gösterilir; sonsuz yükleme olmaz |
| U11 | Backend hatası | Test ortamında bağlantı yokken deneyin | Uygulama çökmez; anlaşılır hata gösterilir |
| U12 | Yeniden açma | Yenileyin/uygulamayı yeniden açın | Arayüz kilitlenmez, durum tutarlıdır |
| U13 | Telefon | Dar ekranda temel alanları inceleyin | Taşma/yatay kayma olmaz |
| U14 | Tablet | Tablet/yatay görünümü inceleyin | Paneller üst üste binmez |
| U15 | Erişilebilirlik | Ekran okuyucu/klavye odağıyla gezin | Kontrol adları ve odak sırası anlaşılır |

## Test kayıt formu
- Testçi:
- Tarih/saat:
- Cihaz/model:
- İşletim sistemi:
- Tarayıcı / Android System WebView:
- Build veya commit:
- Ağ koşulu:

| Test ID | Sonuç | Gerçekleşen sonuç / hata | Ekran görüntüsü veya kayıt |
|---|---|---|---|
| U01 |  |  |  |
| U02 |  |  |  |
| U03 |  |  |  |
| U04 |  |  |  |
| U05 |  |  |  |
| U06 |  |  |  |
| U07 |  |  |  |
| U08 |  |  |  |
| U09 |  |  |  |
| U10 |  |  |  |
| U11 |  |  |  |
| U12 |  |  |  |
| U13 |  |  |  |
| U14 |  |  |  |
| U15 |  |  |  |

FAIL bildiriminde test ID, tekrar üretme adımları, beklenen/gerçekleşen sonuç, cihaz/OS/build ve gizli anahtar içermeyen hata mesajı eklenmelidir.

## Sonraki çalışma sırası
1. Kullanıcı test sonuçlarını topla; FAIL/BLOCKED maddelerini tekrar üret.
2. Doğrulanmış sorunları kaynakta düzelt ve hedefli regresyon ekle.
3. Ardından 14 arayüz dilinde ekran/bileşen seviyesi denetime geç.
4. Bu test ve arayüz çalışması sonrasında Ad-lib metadata çevirilerine 69/470 noktasından devam et; 401 ifade açık.
