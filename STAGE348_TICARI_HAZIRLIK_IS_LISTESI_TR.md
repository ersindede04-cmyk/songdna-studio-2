# MelodiDNA 8.5.87 / Stage348 — Ticari Hazırlık İş Listesi

## Referans ve değişmezler
- Referans: Stage347 / 8.5.86 / Android versionCode 186.
- Kaynak: checksum doğrulamalı Stage347 Android Debug APK + tam kaynak ZIP.
- Yeni hedef: Stage348 / 8.5.87 / Android versionCode 187.
- Application ID: com.songdna.studio.
- Stage347'nin üç sekmeli çalışma alanı, Dinamik Tür Prodüksiyonu, ad-lib anahtarı, süre/yapı tercihleri ve Stage346 kültürel söz varlığı korunur.
- Yeni denetim motoru eklenmez; Gemini çağrı sırası ve mevcut uzman motorların puan sahipliği değiştirilmez.
- Ana Music DNA seçimi ve kullanıcının açık tercihleri korunur.
- Bu sürümde amaç ticari hazırlık ve doğrulanabilir kalite kapılarıdır; test edilmemiş iyileşme iddiası yazılmaz.

## Sıralı iş listesi

### A. Referans bütünlüğü
- [x] Stage347 PR, commit, build kimliği ve artifact kaydını doğrula.
- [x] APK + kaynak ZIP artifact'ını indir.
- [x] SHA-256 ve ZIP CRC bütünlüğünü doğrula.
- [x] Gerçek APK paket kimliği, versionName ve versionCode bilgisini referans al.
- [x] Stage347 PR'nin Debug APK olduğunu ve canlı Gemini/cihaz kabul testlerinin ayrı kaldığını kaydet.

### B. Kaynak ve mimari denetimi
- [x] Stage347 kaynak ZIP'ini aç ve proje kökünü doğrula.
- [x] Son kalite mimarisi testlerini çalıştır: Stage335–Stage341, Stage345, Stage347.
- [x] Eski sürüm numaralarına sabitlenmiş tarihsel testlerin güncel sürüm kabul testi olmadığını ayır.
- [x] Tüm Android/Web runtime kopyalarının byte eşitliğini yerel test ve CI kapısına ekle.
- [x] API anahtarı/token sızıntısı için statik tarama kapısı ekle ve yerelde çalıştır.
- [x] Kritik üretim/audit motorlarının varlığını ve çağrı sözleşmelerini seçili regresyon testleriyle doğrula.

### C. Şarkı sözü kalite kabulü
- [x] Story-led şarkılar ile groove/refrain-led Afro House, dans ve geleneksel formlar arasındaki çelişkili prompt kurallarını gider.
- [x] Anlatı odaklı şarkılarda nedensel gelişimi korurken non-narrative ve groove-led biçimlerde zorunlu olay örgüsü dayatmasını kaldır.
- [x] Mevcut Stage159/160 standartlarını ve Stage307 prompt sırasını koruyarak tür-duyarlı form yönetimi ekle; yeni motor veya Gemini çağrısı ekleme.
- [x] Android/WebView kopyalarında app.js ve Stage307 prompt composer dosyalarını eşitle.
- [ ] 30 üretimlik sabit kabul matrisi uygula: Afro House, Melodic Trap, Modern Trap/Drill, Emotional Trap/Melodic Rap, Boom Bap, Turkish Pop, Türk Halk Müziği ve diğer temsilî türler.
- [ ] Aşk ve aşk dışı temaları; farklı anlatıcı, çatışma, karar ve sonuç tiplerini kapsa.
- [ ] Her üretimi ayrı ayrı değerlendir: doğal dil, anlatı nedenselliği, özgünlük, hook/nakarat, tür uyumu, ölçü/akıcılık ve bütünlük.
- [ ] Puanları motorlar arasında birleştirme; bağımsız puanları koru.
- [ ] En düşük boyutu ayrıca raporla; ortalama puanla kusuru gizleme.
- [ ] Nesne/dekor yasağı uygulama; nesnenin anlatıda işlevi olup olmadığını değerlendir.
- [ ] 30 örneğin ham Lyrics + Styles çıktısını ve bağımsız değerlendirmelerini rapora ekle.
- [ ] Canlı Gemini değerlendirmesi yapılmadan 8/10 veya kalite artışı iddiası verme.

### D. Teknik kararlılık ve güvenlik
- [ ] API yapılandırma koruması, token izolasyonu ve başarısız istek davranışını regresyon testleriyle doğrula.
- [ ] Gemini model fallback ve üretim/audit hata yollarını canlı backend üzerinde doğrula.
- [ ] Her ana Music DNA türünde üretim, düzenleme, yeniden denetim ve geçmişe kaydetme akışını test et.
- [ ] Kayıtlı şarkı, geçmiş, yedekleme/geri yükleme ve sürüm yükseltme uyumluluğunu doğrula.
- [ ] Android WebView runtime kopyalarını ve asset yükleme yollarını karşılaştır.
- [ ] Erişilebilirlik, ekran taşması, tablet/telefon ve çevrimdışı hata mesajlarını kontrol et.

### E. Ticari hazırlık
- [ ] Bir şarkı üretiminin gerçek Gemini token/girdi/çıktı maliyetini ölç.
- [ ] Audit + düzeltme dahil tam iş akışı maliyetini hesapla.
- [ ] Backend eşzamanlılık, timeout, retry, rate-limit ve log maskelemesini doğrula.
- [ ] Gizlilik politikası, kullanım koşulları, telif/çıktı şartları ve destek kanallarını gözden geçir.
- [ ] Ücretsiz/ücretli kullanım sınırları ve ödeme akışı belirlenmeden ücretli lansman yapma.
- [ ] Google Play imzalı release/AAB ve mağaza gerekliliklerini ayrı kabul kapısı olarak tamamla.

### F. Stage348 sürümleme ve APK
- [x] Stage348 / 8.5.87 / versionCode 187 kimliğini tüm manifestlere, Gradle ve UI kopyalarına uygula.
- [x] Kaynak/asset eşitliği, release kimliği, statik güvenlik ve kalite mimarisi testlerini yerelde çalıştır.
- [x] Android Debug APK üret ve AAPT ile paket/versiyon kimliğini doğrula (GitHub Actions run #22 başarılı).
- [x] APK + tam kaynak ZIP + SHA-256 + build raporunu tek artifact olarak yayımla; iki dosyanın SHA-256 doğrulaması ve kaynak ZIP CRC testi başarılı.
- [ ] Build başarısızsa APK'yı başarılı diye sunma; hatayı düzeltip yeniden çalıştır.
- [ ] Son kullanıcı cihazında kurulum ve gerçek üretim kabulü tamamlanmadan Production Ready etiketi verme.

## Şu ana kadarki test sonucu
- Stage335–Stage341, Stage345, Stage347 ve Stage348 odaklı yerel regresyon: 65 PASS, 0 FAIL, 1 SKIP. Stage348'e özel 9/9 test başarılı (4 release-integrity + 5 genre-aware form).
- Tüm tarihsel test dosyalarını tek seferde çalıştırma denemesi eski sürüm kimliklerine sabitlenmiş kontroller nedeniyle başarısız oldu; bu testler Stage348 kabul paketi olarak kullanılmayacak. Başarısız testler sessizce silinmeyecek; tarihsel/aktif sınıflandırması raporlanacak.
- Stage347 CI kendi kapsamındaki kontrolleri başarılı bildirmiştir. Stage348 GitHub Actions run #22 (50185619672) başarılı: referans kurtarma, kalite regresyonu, güvenlik taraması, Android Debug APK derlemesi, AAPT paket/versiyon doğrulaması ve artifact yüklemesi tamamlandı.
- Canlı Gemini kalite matrisi, gerçek cihaz kurulumu, üretim maliyeti ve imzalı mağaza paketi henüz doğrulanmış değildir.
- Stage348 kod yaması: story-led nedensel anlatı korunur; groove/refrain-led ve non-narrative formlara pop hikâye yapısı zorlanmaz. Ek Gemini isteği: 0; denetim motoru değişikliği: yok; backend değişikliği: yok.\n- APK SHA-256: `b55598ce6feb762a1a80819a2f8ea075e00b238bfed6b2b692c38866f47b8d30`.\n- Kaynak ZIP SHA-256: `fa3af2da129b41d960695422452189618884312bd9bcb3f7f74221e832e994cf`.

## Kabul kararı
Stage348 Debug APK yalnızca derleme ve otomatik test kapıları geçerse oluşturulur. Ticari lansman kararı; canlı kalite matrisi, fiziksel cihaz, maliyet, güvenlik ve dağıtım kapıları tamamlandıktan sonra ayrı verilir.
