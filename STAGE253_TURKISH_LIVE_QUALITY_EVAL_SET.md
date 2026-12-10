# Stage253 — Canlı şarkı kalitesi değerlendirme seti (Türkçe)

Durum: Hazır; henüz canlı Gemini üzerinde çalıştırılmadı.  
Amaç: Aynı istemleri mevcut çalışan backend ve kalite promptu adayı üzerinde karşılaştırarak gerçek söz kalitesini ölçmek.  
Kural: İlk geçerli Lyrics çıktısı korunur. Düşük kalite puanı üretimi engellemez veya çıktıyı silmez.

## Uygulama protokolü

- Her vakayı ayrı üretim olarak çalıştır; önceki vaka metnini sonraki isteme ekleme.
- Styles ve Lyrics çıktısını birlikte sakla. Üretim modeli, model fallback bilgisi ve istemdeki Music DNA/BPM de kaydedilsin.
- Aynı vaka iki backend sürümünde karşılaştırılacaksa istem, model sırası ve uygulama ayarları aynı tutulmalı.
- Değerlendirici, puan vermeden önce şarkı sözlerini bir kez yüksek sesle okumalı; mümkünse seçilen BPM/groove ile mırıldanarak söylenebilirliği kontrol etmeli.
- Her boyut 1–10 arasında bağımsız puanlanır. Bir boyuttaki yüksek puan başka boyutu yükseltemez.
- Eksik BPM/aranje verisi varsa Music Fit hakkında tahmin yürütülmez; veri yetersizliği not edilir.
- İlk çıktıdan sonra tam şarkı otomatik yeniden yazılmaz. Sorunlu satırlar işaretlenir; kullanıcı seçimiyle sınırlı düzeltme yapılır.

## Test vakaları

### Q01 — İlişkide iki taraflı karar
**İstem:** Türkçe, modern pop, 96 BPM, orta enerji, kadın ana vokal. İki kişi uzun süredir birlikte; biri başka şehirde iş fırsatı bulmuştur. Şarkı, bir tarafın diğerini suçladığı basit ayrılık hikâyesi olmasın. İki karakterin de haklı ve eksik yanları bulunsun. Bir konuşma veya küçük davranış, kararın yönünü değiştirsin. Final barışma zorunluluğu taşımasın; yaşananlardan doğal biçimde doğsun.

**Kontrol:** İki karakterin motivasyonu anlaşılır mı? Olay ve karar arasında neden-sonuç var mı? Duygular klişe cümlelerle mi, davranışlarla mı anlatılıyor? Final kolaycı mı?

### Q02 — Başarı ve vicdan çatışması
**İstem:** Türkçe, alternatif rock, 112 BPM, güçlü ama kontrollü enerji, erkek ana vokal. Bir müzisyen, grubun önemli bir sahneye çıkması için kendi yerine daha genç birinin seçildiğini öğrenir. İlk tepkisi öfke ve gurur kırılmasıdır; süreç içinde kendi payını ve genç müzisyenin emeğini görür. Hikâye basit bir “kıskandı ama sonra mutlu oldu” öğüdüne dönüşmesin. Karakterin değişimi somut bir seçimle gösterilsin.

**Kontrol:** Kıskançlık ve kabulleniş inandırıcı mı? Genç karakter yalnızca araç mı, yoksa kendi kişiliği var mı? Sonuç olaylardan doğuyor mu? Nakarat slogan gibi mi?

### Q03 — Sorumluluk ve güven
**İstem:** Türkçe, arabesk/fantezi, 82 BPM, duygusal yoğunluk yüksek ama abartısız, erkek ana vokal. Anlatıcı, yakın bir arkadaşının kendisine emanet ettiği önemli bir işi zamanında yapmamıştır ve bunu saklamıştır. Şarkı itiraf anına, arkadaşın tepkisine ve anlatıcının sonuçlarla yüzleşmesine odaklansın. Romantik ilişki ekleme. Yapay ağıt, sürekli kader/karanlık/gözyaşı klişesi ve zoraki kafiye kullanma.

**Kontrol:** İtirafın nedeni ve bedeli açık mı? Arkadaşın tepkisi gerçekçi mi? Anlatıcı sorumluluk alıyor mu? Arabesk DNA korunurken pop/trap unsurları kendiliğinden eklenmiş mi?

### Q04 — Sessiz dayanışma
**İstem:** Türkçe, organik Afro House, 105 BPM, ritmik ve hipnotik groove, kadın ana vokal. Bir gece vardiyasında çalışan iki yabancı, iş yerinde yaşanan küçük ama ciddi bir aksaklıkta birbirine yardım eder. Şarkı büyük kahramanlık veya çocukça iyilik sloganı anlatmasın. Yardımın bedeli, tereddüt ve sonrasında değişen bakış açısı somut ayrıntılarla hissedilsin. Nakarat ritmik ve akılda kalıcı olsun ama reklam jingle'ı gibi tekrarlanmasın.

**Kontrol:** Hikâye küçük ölçekli ama etkili mi? Nakarat sloganlaşmış mı? 105 BPM'de satırlar rahat söyleniyor mu? Vokal cümleleri ve hece yoğunluğu groove'a oturuyor mu?

### Q05 — Geçmişle hesaplaşma
**İstem:** Türkçe, Türk Sanat Müziği etkili klasik düzen, ağır-orta tempo, kadın ana vokal. Anlatıcı yıllar önce verdiği bir sözü tutamamıştır; şimdi aynı kişiyle yeniden karşılaşır. Şarkı geçmişi uzun uzun açıklamasın; bir eşya, söz veya davranış üzerinden eski olayın ağırlığı anlaşılsın. Eski dil taklidi veya yapay Osmanlıca kullanma; doğal, zarif ve dönemin müzikal tavrına uygun Türkçe kullan.

**Kontrol:** Dönem hissi klişe eski kelimelerle mi kurulmuş, yoksa ifade ve müzikal tavırla mı? Anlatıcı bakışı tutarlı mı? Duygu ölçülü mü? Geleneksel DNA modern pop/trap'e kaymış mı?

## Bağımsız puanlama

| Boyut | 1–4 | 5–7 | 8–10 |
|---|---|---|---|
| Hikâye nedenselliği | Kopuk olaylar, açıklanamayan davranış | Ana çizgi anlaşılır, bazı geçişler zayıf | Her olay ve değişim birbirini doğal biçimde doğurur |
| Hikâye sadakati | İstem/karakter/sonuç değiştirilmiş | Ana fikir korunmuş, ayrıntı sapmaları var | Karakter, ilişki, olay sırası ve istenen final korunmuş |
| Özgünlük | Hazır kalıp ve klişe ağırlıklı | Bazı özgün ayrıntılar var | Ayırt edici bakış, sahne ve duygusal çelişki |
| Doğal dil | Yapay söz dizimi, zorlama uyak | Genel olarak doğal, birkaç pürüz | Hedef dilde doğal, yaşayan ve rahat söylenen ifade |
| İnsan sesi | Slogan, öğüt, aşırı simetri | Yer yer kişilik hissi | Tanınabilir anlatıcı, alt metin, ölçülü kusur ve duygu |
| Söylenebilirlik | Nefes/hece/vurgu sorunları | Bazı satırlar sıkışıyor | Satır uzunluğu, vurgu ve nefes doğal |
| Music Fit | Ana DNA ile çelişki | Genel tür uyumu, müzikal yerleşim belirsiz | BPM, groove, vokal akışı ve ana DNA birlikte uyumlu |
| Karakter/zaman tutarlılığı | Kimlik, ilişki, bilgi veya kronoloji çelişkisi | Ana tutarlılık korunmuş, küçük kopukluklar var | Her bölüm aynı karakter ve olay kanonuna bağlı |
| Yapısal özgünlük | Önceki hikâyeyle aynı rol-ikilem-dönüm-final iskeleti | Bazı işlevler farklı, ana kalıp tanıdık | Farklı dramatik mekanizma ve karakter seçimi; yalnızca dekor değişmemiş |

## Kabul / düzeltme kararı

- Her puan somut satır veya bölüm kanıtıyla desteklenmeli.
- 8 ve üzeri puan, yalnızca ilgili boyutun ölçütleri gerçekten karşılandığında verilir; genel beğeni bütün puanlara yansıtılmaz.
- 9–10 puan istisnai olmalı; güçlü yanların yanında belirgin kusur varsa puan düşürülür.
- Bir boyut zayıfsa yalnızca o boyuta ait sorunlu satırlar/alanlar işaretlenir.
- Tam şarkı yeniden yazımı varsayılan çözüm değildir.
- Çocuk şarkısı/jingle riski ayrı bir gözlem olarak kaydedilir; ritmik veya akılda kalıcı olmak tek başına jingle kusuru sayılmaz.

## Bu setin sınırı

Bu belge bir test planıdır; henüz Gemini çıktısı üretmediği için hiçbir vaka PASS sayılmaz. Canlı karşılaştırma, kullanıcı onayıyla paralel Render servisinde yapılacak. Eski `songdna-ai-api` servisi ve mevcut istemci trafiği değiştirilmez.
