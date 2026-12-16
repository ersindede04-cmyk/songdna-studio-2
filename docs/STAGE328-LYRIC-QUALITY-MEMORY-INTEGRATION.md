# Stage328 — Şarkı Sözü Kalitesi ve Aktif Anlamsal Bellek

## Tespit edilen eksikler

- Stage327 gerçek şarkı sözlerinden kısa kanıt parçaları saklıyordu; ancak Stage327 kaynak paketindeki `index.html` motoru yüklemiyor, `app.js` de `guidance()` ve `remember()` fonksiyonlarını çağırmıyordu. Bu nedenle özellik üretim akışında etkin değildi.
- Son testlerde farklı başlık ve nesneler altında aynı sorumluluk paylaşımı / kontrolü bırakma çatışmasının tekrarlandığı görüldü.
- Türkçe üretimlerde bozuk kelime birliktelikleri, yarım ifadeler ve kafiye uğruna bozulan cümleler hâlâ çıkabiliyordu.
- Bazı nakaratlar tek bir güçlü fikir yerine açıklama ve soru dizilerine dönüşüyordu.
- İkinci kıta bazen ilk kıtadaki şikâyeti yeniden anlatıyor, olayın durumunu değiştirmiyordu.

## Stage328 çözümleri

1. Stage302/327 bellek modülü `app.js` öncesinde yüklenir.
2. Otomatik üretim isteği kurulurken mevcut bellekten son başarılı şarkıların gerçek söz parçaları ve hikâye örüntüleri alınır; mevcut `storyDiversityGuidance` alanına eklenir.
3. Başarılı otomatik üretimden sonra gerçek sözler, mevcut `melodydna_stage302_story_concepts_v1` anahtarına kaydedilir. Eski kayıtlar korunur. Kullanıcının kendi hikâye isteği otomatik konsept belleğine yazılmaz.
4. Bellek talimatı yalnızca nesne/başlık tekrarını değil; karakter rolleri, baskı, karar dizisi, sonuç ve duygusal çözüm tekrarını da hedefler. Sorumluluk paylaşımı / kontrolü bırakma gibi yakın dönem çatışmaları başka bir insan deneyimiyle değiştirmeyi ister.
5. Tek mevcut prompt sahibinin dil, hikâye ilerlemesi, nakarat ve son kontrol bölümleri sıkılaştırılır. Yeni Gemini çağrısı, yeni prompt katmanı, otomatik tam şarkı yeniden yazımı veya düşük puan engeli eklenmez.
6. Android sürümü 8.5.71 / versionCode 171 olarak ilerletilir; beş WebView kopyası eşitlenir.

## Sınırlar

- Bellek yalnızca başarılı otomatik üretimlerden beslenir.
- Bellek cihazın mevcut yerel depolamasındadır; uygulama verisi silinirse veya başka cihaza geçilirse geçmiş taşınmaz.
- Bellek semantik bir embedding servisi değildir; gerçek söz örnekleri ve mevcut hikâye alanlarıyla Gemini'ye rehberlik eder.
- Kod testlerinin geçmesi, gerçek Gemini çıktılarında kalite artışını tek başına kanıtlamaz. Bunun için aynı Music DNA ve dil koşullarında karşılaştırmalı canlı üretim gerekir.
- Backend ve Render yapılandırması değiştirilmez; dağıtım yapılmaz.
