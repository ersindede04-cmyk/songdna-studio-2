# MelodiDNA 8.5.17 — Stage273 Doğal Dil ve Nakarat Onarımı

**Sürüm:** 8.5.17  
**Stage:** 273  
**Android versionCode:** 117  
**Temel:** Stage270 yaratıcı yazarlık + Stage272 kanıta dayalı kalite katmanı  
**Durum:** Uygulama/CI doğrulaması bekliyor; 8.0+ editoryal kalite henüz kanıtlanmış değildir.

## Neden bu sürüm?

Stage272 altı şarkılık kullanıcı değerlendirmesinde 7.18/10 aldı. Doğal Türkçe 6.67, nakarat/özgünlük 6.67 seviyesindeydi. Modern Trap/Drill 6.4 ile en zayıf tür oldu. Organic Afro House 7.0 ile Stage270'in 7.4 seviyesinin altında kaldı. Buna karşılık Emotional Trap 7.5, Melodic Rap/Hip-Hop 7.5 ve Turkish Pop 7.3 sonuçları korunması gereken güçlü alanlar.

Bu nedenle Stage273 yeni bir büyük sistem kurmak yerine mevcut Stage272 protokolünü hedefli biçimde yeniler.

## İş akışı

1. Stage270'in duygu, karakter, yaratıcı ayrıntı, güçlü dizeler ve tür kimliği korunur.
2. Anlam ve doğal kullanım, kafiye ve süslemeden önce kontrol edilir.
3. Anlamı bozuk veya yapay Türkçe/diğer dil ifadeleri en küçük kapsamda onarılır.
4. Rap/Drill'de genel sloganlar yerine brief'e dayalı karakter, seçim, etkileşim ve sonuç aranır; rastgele dekor/meslek/olay eklenmez.
5. Organic Afro House'ta hipnotik döngü, kısa ritmik ifade ve çağrı-cevap korunur; zoraki hikâye yazılmaz.
6. Anlatısal şarkıda Verse 2 yeni ve nedensel bir gelişme getirir; anlatı dışı formlarda enerji/bakış açısı ilerlemesi yeterlidir.
7. Nakarat şarkıya özgü, ilk dinleyişte anlaşılır ve doğal bir merkez düşünceye bağlanır.
8. Vokal akışı birincil Music DNA, BPM, vurgu, nefes ve rol ile uyumlu kalır.
9. Tek seçici editoryal geçiş yapılır; güçlü satırlar korunur.

## Değişmeyecek sınırlar

- Tek mevcut `/api/lyrics` isteği, mevcut validation/retry/audit akışı.
- Styles + Lyrics; üçüncü çıktı yok.
- Yeni planner/API veya fazladan üretim çağrısı yok.
- Puan kapısı, üretim engelleme veya otomatik tam şarkı rewrite yok.
- Kullanıcı brief'i, dil, anlatıcı, karakter, olay, ana Music DNA, BPM ve vokal rolleri korunur.
- Android applicationId `com.songdna.studio` sabit.
- Render'a dağıtım ve default branch'e merge yok.

## Teknik kabul

- Stage270, Stage271 ve Stage272 uyumluluk testleri sıralı çalışır.
- Stage273 odak testi iki üretim yolunu, tek endpoint'i, beş runtime aynasını ve Android kimliğini kontrol eder.
- Gradle 8.9 ile temiz Debug APK, package/version ve SHA256 doğrulanır.
- Tarihsel test başarısızlıkları saklanmadan raporlanır.

## Editoryal kabul

Aynı altı kategori ve aynı altı puan ölçütü yeniden kullanılır. Özellikle doğal dil, nakarat/özgünlük ve Modern Trap/Drill sonuçları takip edilir. Hedef 8.0+ genel ortalamadır; ancak yalnızca kullanıcı tarafından değerlendirilen yeni sözlerle doğrulanır. CI başarısı şarkı kalitesinin kanıtı sayılmaz. Ses dosyası dinlenmeden gerçek vokal/melodi/prodüksiyon başarısı iddia edilmez.
