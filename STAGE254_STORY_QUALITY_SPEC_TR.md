# Stage254 — Story Quality Engine ve Editoryal Değerlendirme Şartnamesi

Durum: Tasarım tabanı; uygulama öncesi mevcut Stage252 kaynak sözleşmeleriyle eşleştirilecek.

## 1. Amaç

Story Quality Engine, yalnızca hikâyeye puan veren bir kontrol olmayacaktır. Her düşük puanı somut metin kanıtına bağlamalı, hatanın türünü ve etkisini açıklamalı, mümkünse sınırlı düzeltme yönergesi üretmeli ve kullanıcı hikâyesinin özünü korumalıdır.

Mevcut Stage252 coherence ve Lyrics fidelity motorları yeniden yazılmayacaktır. Yeni kalite katmanı bunların üzerine, ayrı sorumlulukla eklenecektir.

## 2. Ayrı değerlendirilecek varlıklar

A. Story Plan / Source Story:
- Fikir özgünlüğü
- Karakter ve motivasyon
- Mekân/zaman tutarlılığı
- Olay-neden-sonuç zinciri
- Çatışma ve dönüm noktası
- Karakter değişimi
- Finalin gerekçesi
- Duygusal inandırıcılık

B. Lyrics:
- Doğal Türkçe ve anlamsal açıklık
- Dilbilgisi ve sözdizimi
- Kafiye/ölçü uğruna anlam kaybı
- Bölümlerin anlatısal işlevi
- Hikâye sadakati
- Nakarat özgünlüğü ve söylenebilirlik
- Klişe, slogan/jingle ve gereksiz tekrar
- Seçilen müzik türüyle uyum

C. Story-Lyrics Relationship:
- Ana olay, karakter, çatışma, dönüm noktası, kronoloji ve final sadakati
- Anlamı koruyan metafor ve sahne uyarlamasına izin
- Kaynakta olmayan ana olay/karakter/final eklenmesini tespit
- Kullanıcının açıkça verdiği unsurları koruma

Bu üç alan tek bir ortalama puana indirgenmeyecek. Story Plan kalitesi yüksek, Lyrics kalitesi düşük olabilir; rapor bunu ayrı göstermelidir.

## 3. Önerilen kalite boyutları

Her boyut 0–10 arası puanlanır; puan tek başına yeterli değildir. Her sorun severity (critical/high/medium/low), confidence, evidence span ve repair guidance taşımalıdır.

- semantic_integrity
- turkish_naturalness
- grammar_and_syntax
- narrative_coherence
- causal_logic
- character_motivation
- character_arc
- setting_and_timeline
- emotional_authenticity
- originality
- cliche_density
- section_function
- chorus_distinctiveness
- genre_fit
- story_lyrics_fidelity

Ağırlıklar ve eşikler kaynak kodu ve üretim verisi incelendikten sonra belirlenecek; bu aşamada keyfî puan eşiği uygulamaya konulmayacak.

## 4. Kusur taksonomisi

- SEMANTIC_NONSENSE: dilbilgisel görünüp anlam taşımayan ifade.
- FORCED_RHYME: kafiye için yanlış/uygunsuz kelime seçimi.
- BROKEN_SYNTAX: Türkçede doğal olmayan veya bozuk söz dizimi.
- CONTEXTLESS_LINE: bağlamı olmayan dize.
- SETTING_JUMP: açıklanmamış mekân değişimi.
- TIMELINE_CONTRADICTION: zaman sırası çelişkisi.
- MOTIVATION_GAP: karakter eyleminin gerekçesiz kalması.
- CAUSAL_GAP: olay ve sonuç arasında açıklanmayan boşluk.
- CHARACTER_FLATTENING: karakterlerin yalnızca mesaj taşıyan figürlere dönüşmesi.
- UNGROUNDED_TURN: hazırlanmamış dönüm noktası.
- UNJUSTIFIED_ENDING: olaylardan doğmayan final.
- CLICHE_METAPHOR: bağlama katkısı olmayan aşırı tanıdık imge.
- SLOGAN_CHORUS: nakaratın hikâye yerine genel öğüt/slogan üretmesi.
- SECTION_REDUNDANCY: bölümlerin aynı mesajı yeni olay/duygu eklemeden tekrarlaması.
- GENRE_MISMATCH: anlatımın seçilen türün işlev ve estetiğine uymaması.
- FIDELITY_DRIFT: onaylı hikâyeden anlamlı sapma.

Klişe tespiti tek kelime veya ifade eşleşmesine dayanmayacak. Bağlam, işlev, sıklık ve özgün katkı birlikte değerlendirilmelidir.

## 5. Dört örnekten türetilen test vakaları

1. Son Şansın Gölgesi — dramatik çatışma ve karakter dönüşümü güçlü; dönüşüm gerekçesi, klişe dil ve başlık/olay bağı kontrol edilir.
2. Sahne Arkası Güveni — dayanışma fikri güçlü; mutfak/saha/sahne mekân çelişkisi, açıklanmayan yabancının motivasyonu, somut eylem eksikliği ve anlamsız dizeler yakalanır.
3. Kompartıman — küçük tesadüften yakınlaşma ve sembolik kapanış güçlü; ilk tanışma/önceden tanışıklık belirsizliği, grup yolculuğunun bağlamı ve doğal olmayan romantik kalıplar yakalanır.
4. Eski Eldivenler — kuşak çatışması ve tecrübe aktarımı güçlü; kalecinin geri dönüş motivasyonu, gençlerin çatışması, anlamsız dizeler, doğal olmayan diyalog ve slogan nakarat kontrol edilir.

Bu örnekler sınırlı kalibrasyon vakalarıdır. Puanları modelin eğitim hedefi gibi ezberletilmemeli; kusur açıklamaları test beklentisi olarak kullanılmalıdır.

## 6. Düzeltme ilkeleri

- Önce sorunu teşhis et; sonra düzeltme öner.
- Bir dizeyi düzeltirken çevresindeki anlam, karakter sesi, olay sırası ve müzikal bölüm işlevini koru.
- Kafiye uğruna yeni anlamsız ifade üretme.
- Kullanıcının verdiği hikâyeyi otomatik hikâyeye dönüştürme.
- En fazla bir sınırlı editoryal onarım turu; sonra tekrar kalite denetimi.
- Onarım sonrası sorun sürüyorsa kaliteyi başarılı diye işaretleme; teslimat davranışı mevcut Stage252 hata/başarı sözleşmesine göre yürüsün.
- Kullanıcıya gösterilen eleştiri kanıtlı ve kısa olmalı; yalnızca puan düşürmek için öznel tercih kullanma.

## 7. Kabul testleri

- Anlamsız veya dilbilgisi bozuk dizeler tespit edilir.
- Doğal ve mecazlı anlatım, yalnızca kelime eşleşmesi yok diye yanlış pozitif almaz.
- Mekân/zaman atlaması, açıklanmışsa reddedilmez; açıklanmamışsa işaretlenir.
- Karakter motivasyonu ve olay sonucu kanıtla eşleştirilir.
- Nakaratın hikâyeye özgü olup olmadığı genel sloganlardan ayrılır.
- Bölüm tekrarları, bilinçli nakarat tekrarından ayrılır.
- Genre fit, kullanıcı tarafından seçilen türle değerlendirilir; sistem kendi tür tercihini dayatmaz.
- Story Plan, Lyrics ve sadakat puanları ayrı raporlanır.
- Tek onarım sınırı korunur.
- Kullanıcı hikâyesi, 32-slot döngü, 8 başarılı üretim cooldown'u, başarılı teslimat sonrası bellek yazımı ve Stage198 Render sözleşmesi regresyona uğramaz.

## 8. Uygulama ön koşulu

Bu şartname Stage252 son kaynak arşivi ve mevcut runtime aynaları açılıp doğrulandıktan sonra uygulanacaktır. Kod yolu, modül yükleme sırası, istemci/Android aynaları ve test komutları görülmeden yeni modül entegrasyonu yapılmayacaktır.
