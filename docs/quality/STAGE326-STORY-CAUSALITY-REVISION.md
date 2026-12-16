# Stage326 — Hikâye Nedenselliği ve Doğal Anlatım

**Sürüm:** 8.5.69 · Stage326 · versionCode 169  
**Temel:** Stage325 doğal ifade kuralı korunur.

## Değişiklik

Yeni motor veya yeni prompt katmanı eklenmedi. Mevcut Stage307 tek sahipli Lyrics prompt'unda dört bölüm netleştirildi:

- **2. STORY CAUSE:** Karakterlerin ilişkisi, isteği, engel, somut olay/seçim, risk ve sonuç aynı nedensel çizgide kurulmalı. Dinleyici olayın nedenini ve etkisini sözlerden takip edebilmeli.
- **5. FORM AND HOOK:** Nakarat tek, özgün ve söylenebilir düşünce taşımalı; olay özeti veya art arda sorulara dönüşmemeli.
- **6. STORY PROGRESSION:** İlk kıta durumu kurmalı; ikinci kıta yeni bilgi, eylem veya sonuç getirmeli. Bridge yalnızca yeni bir bakış, bedel veya karar taşıyorsa kullanılmalı. Sonuç otomatik olarak barışma, kendini kurtarma veya yeni başlangıç olmamalı.
- **8. FINAL CHECK:** İlişki, olay, değişim, bakış açısı ve neden-sonuç anlaşılır mı diye kontrol edilmeli.

Stage325'in mevcut doğal dil denetimi aynen korunur: yapay kelime birlikteliği, anlamsız metafor veya kafiye uğruna bozulmuş cümle düzeltilir; şiirsellik yasaklanmaz.

## Kapsam sınırı

- Yeni Gemini çağrısı: **0**
- Yeni prompt katmanı: **yok**
- Yeni teslim kapısı veya otomatik tam şarkı yeniden yazımı: **yok**
- Backend / Render / dağıtım değişikliği: **yok**
- Styles üretimi ve birincil Music DNA: korunur.

## Doğrulama

Stage320–326 prompt, hikâye, Styles, audit ve ayna kontrolleri yerel olarak **51/51 geçti**. Bu testler entegrasyonu doğrular; gerçek şarkı kalitesindeki artış ancak yeni canlı Gemini üretimleriyle ölçülebilir.
