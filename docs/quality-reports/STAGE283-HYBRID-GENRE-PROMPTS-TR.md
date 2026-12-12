# MelodiDNA Stage283 — Hibrit Müzik DNA Profilleri

## Kaynak temeli
- Stage270: Melodic Trap / Emotional Trap, Modern Trap / Drill ve Emotional Trap için doğal konuşma, anlam, bölüm işlevi ve seçici editörlük yaklaşımı.
- Stage274: 8+ yaratıcı üretim standardı Turkish Pop profiline uyarlanır. Tarihsel Stage274 uygulama betiğinde yalnızca Turkish Pop'a özel bir komut bulunmadığından, bu bölüm Stage274'ün genel yaratıcı ilkelerinin profil odaklı uyarlamasıdır; doğrudan kopyalanmış eski bir Turkish Pop komutu değildir.
- Stage277–278: Organic Afro House için kısa, döngüsel, nefesli vokal motifi; anlamlı tekrar ve insan hikâyesi yaklaşımı.
- Stage282: Melodic Rap / Hip-Hop / R&B için doğal konuşma, kadans ve melodik nakarat ayrımı.

## Stage283 profil seçimi
Profil yalnızca birincil Music DNA alanına göre seçilir:
1. Organic Afro House → Stage277 + Stage278.
2. Melodic Trap / Emotional Trap / Cloud Rap → Stage270.
3. Modern Trap / Drill → Stage270 doğal konuşma ritmi; Stage282 dil ve bölüm denetimleri korunur.
4. Melodic Rap / Hip-Hop / R&B → Stage282.
5. Turkish Pop → Stage274'ün 8+ yaratıcı üretim standardının profil odaklı uyarlaması.

Diğer birincil profiller Stage282 davranışını aynen korur. İkincil stil etiketleri profil seçimini tetiklemez.

## Kapsam açıklığı
İncelenen Stage270, Stage274, Stage277–278 ve Stage282 uygulama betikleri Gemini'ye giden Lyrics yazarlık rehberini değiştiriyor; Suno Styles üretim komutunu değiştirmiyor. Bu nedenle Stage283'ün bu ilk entegrasyonu profil bazlı söz yazım rehberlerini birleştirir. Styles ve üretim DNA'sı Stage282'den aynen korunur; tarihsel Styles komutlarının ayrıca taşındığı iddia edilmez.

## Korunan ürün sınırları
- Primary Music DNA, BPM, groove, enstrümanlar, aranje, enerji, vokal rolleri, ad-lib seçimleri ve Styles değiştirilmez.
- Yalnızca mevcut Lyrics promptuna profil bazlı rehberlik eklenir.
- Tek lyrics isteği, Styles + Lyrics çıktıları, API sözleşmesi ve mevcut doğrulama akışı korunur.
- Yeni planner/API çağrısı, puan kapısı, üretim engeli, otomatik tam şarkı yeniden yazımı veya üçüncü çıktı eklenmez.
- Android applicationId `com.songdna.studio`; versionName 8.5.27; versionCode 127; Gradle 8.9.
- Stage282, Render ve varsayılan dal değiştirilmez.

## Doğrulama
Stage283 odak testleri profil seçimini, primary DNA önceliğini, ikincil etiket izolasyonunu, beş app.js aynasının eşitliğini, HTML/Gradle sürüm kimliğini ve iki lyrics üretim yolunun Stage283 helper'ını kullandığını kontrol eder.

Kod testleri gerçek şarkı kalitesini kanıtlamaz. Kalite kararı için her profil aynı brief, dil, BPM, vokal rolleri ve model ayarlarıyla üretilen bağımsız örneklerle kör değerlendirilmelidir. Ses dosyası olmadan vokal performansı, melodi ve miks değerlendirilmiş sayılmaz.
