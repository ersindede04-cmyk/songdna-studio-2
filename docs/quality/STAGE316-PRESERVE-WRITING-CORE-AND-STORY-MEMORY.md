# MelodiDNA Stage316 — Başarılı Yazım Çekirdeğini Koruma ve Hikâye Hafızası

## Amaç
Stage270'in doğal cümle ve anlam disiplini, Stage287'nin kompakt yazım çekirdeği, Stage285'in tür bazında seçilmiş başarılı yaklaşımları ve Stage293/300 Türkçe kelime kütüphaneleri zaten mevcut üretim yolunda birleştirilmiştir. Stage316 bunların üzerine yeni bir söz yazarlığı katmanı eklemez.

## Korunan üretim sırası
1. Kullanıcı brief'i, seçilen dil ve birincil Music DNA.
2. Stage287 kompakt insanî yazım çekirdeği: doğal ifade, açık anlam, konuşma doğallığı, şarkıya özgü nakarat, anlamlı tekrar ve seçici düzeltme.
3. Stage288 tek bir birincil Music DNA yazım rehberi ve uygun olduğunda Stage293/300 kelime kütüphanesinden en fazla beş isteğe bağlı ifade.
4. Stage315 yaratıcı alan ve çok boyutlu hikâye seçimi.
5. Gemini'nin mevcut tek Lyrics isteğinde şarkı yazımı.

Stage270'in tam 13 maddelik eski protokolü tekrar eklenmez; doğrulanmış temel ilkeleri Stage287'nin daha kısa ve çakışmayan biçiminde korunur. Stage285 tür tarifleri ve kelime kütüphaneleri yeniden yazılmaz.

## Stage316'da yapılan tek işlevsel değişiklik
Stage315, son başarılı üretimlerin kategori/alan başlıklarını Gemini'ye gönderiyordu; ancak önceki hikâyelerin olay, ilişki, çatışma, karar, bakış açısı ve duygu hareketi birleşimleri görünür değildi. Stage316, son bir uygun geçmiş kayıttan bu eksenleri kısa bir anti-tekrar özeti olarak gönderir.

- Geçmiş özeti en fazla 480 karakterdir.
- Bu özet konu veya olay örgüsü talimatı değildir; Gemini'ye yalnızca son önerilmiş yaratıcı malzeme hakkında zayıf bir çeşitlilik ipucu verir. Gerçek şarkı sözlerinden çıkarılan Stage234 motif hafızası promptta önce gelir; bu öneri özeti sonra eklenir ve önceki gerçek hafızayı kesemez. Bu önerilerin tamamlanmış şarkılarda gerçekten kullanıldığı varsayılmaz; kullanılmayan bir öneri tekrar sayılmaz.
- Hiçbir nesne veya kelime yasaklanmaz.
- Geçmiş sözler yeni hafıza katmanına kopyalanmaz.
- Kullanıcının açık hikâye isteği otomatik hikâye seçiminin üzerinde kalır.
- Seçilen müzik türünün anlatım yoğunluğu ve bölüm yapısı değişmez.

## Değişmeyen ürün sınırları
- Tek mevcut /api/lyrics çağrısı.
- Styles + Lyrics çıktıları.
- Stage252 backend ve Render yapılandırması değişmez; deploy yapılmaz.
- İlk üretim puanla engellenmez.
- Otomatik tam şarkı yeniden yazımı veya ek Gemini denemesi yoktur.
- Birincil Music DNA ve kullanıcı prodüksiyon seçimleri korunur.

## Doğrulama
Stage315 hikâye motoru testleri, Stage287 kompakt prompt testleri ve Stage288 prompt sentezi testleri çalıştırılır. Bunlar entegrasyon ve prompt bütünlüğünü doğrular; gerçek Gemini şarkı kalitesinin arttığını kanıtlamaz. Kalite kabulü, aynı brief ve türde kör karşılaştırmalı gerçek üretimlerle yapılmalıdır.

## Sürüm
- Stage316
- MelodiDNA 8.5.59
- Android versionCode 159
- applicationId: com.songdna.studio
- Stage315 kaynak paketi temel alınır.
- Render: değişmedi / deploy edilmedi.
- Fiziksel cihaz kurulumu: workflow tarafından test edilmez.
