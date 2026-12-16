# Stage330 — Kalite İstikrarı, Gerileme Teşhisi ve Kontrollü İyileştirme

**Temel:** Stage329 / 8.5.72 / versionCode 172  
**Dal:** `stage330-quality-stability-audit`  
**Kapsam:** Önceki kalite kazanımlarını korumak; gerileme nedenini kanıtla bulmak; yalnızca sorumlu noktaya küçük yama uygulamak.  
**İlk değişiklik:** Yalnızca denetim ve test planı. Üretim kodu, Gemini promptu, API, backend ve Render değiştirilmez.

## 1. Doğrulanmış mevcut durum

- Stage329 PR #72, Stage328 tabanından oluşturulmuş ve son Android Debug build'i başarılı tamamlanmıştır.
- Son başarılı workflow: [49859040785](https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/49859040785).
- Paket kimliği: Stage329 / 8.5.72 / versionCode 172.
- Stage325–328 geliştirmeleri aynı kaynak zincirinde bulunur: doğal ifade kuralı, hikâye nedenselliği, çapraz şarkı anlamsal hafızası ve bu hafızanın gerçek otomatik üretim akışına bağlanması.
- Stage329 yalnızca Organic Rap birincil tür yönlendirmesini düzeltir; yeni Gemini çağrısı veya kalite katmanı eklemez.
- Stage329'un önceki başarısız CI denemesinde 65 testten 64'ü geçmiş, tek hata eski Stage320 testinin HTML sürüm bilgisini hâlâ Stage328 / 8.5.72 biçiminde beklemesinden kaynaklanmıştır. Bu bir şarkı kalitesi veya uygulama çalışma zamanı hatası değildir; sürüm kimliği beklentisi eski kalmıştır. Sonraki Stage329 workflow'unda regresyon ve APK derlemesi başarılıdır.

## 2. Kalite kanıtlarının doğru okunması

### Tarihsel Stage324 canlı test grubu

Altı gerçek üretimin editoryal ortalaması 6,23/10'dur. Bu kayıt, Stage324'ün tek başına kalite sıçraması yarattığını kanıtlamaz; başlangıç karşılaştırma tabanıdır.

### Son kullanıcı test oturumundaki editoryal değerlendirmeler

| Şarkı | Değerlendirme | Not |
|---|---:|---|
| Kendi Koşulumuz | 7,3 | Doğal akış güçlü; hikâye nedeni daha açık olabilir |
| Denge Tahtası (revize) | 7,0 | Hikâye korunuyor; bazı yapay cümleler sürüyor |
| KONSENSUS | 6,5 | Tür enerjisi iyi; sloganlaşma ve soyut kavram tekrarı var |
| KIRIK DÖKÜK | 6,8 | Karakter ilişkisi ve çatışma var; doğal ifade zayıf |
| KIRIK DÖKÜK (revize) | 6,9 | Bazı satırlar kısalmış; dilde sınırlı ilerleme |

Bu puanlar aynı konuşmadaki bağımsız editoryal değerlendirmelerdir; otomatik Gemini puanı değildir ve belirli bir APK sürümüne kesin olarak bağlanamaz. Bu nedenle kalite yükselişi olumlu sinyal olarak izlenir, nedensel kanıt olarak sunulmaz.

## 3. Kök neden haritası

| Alan | Kanıtlanan / görülen belirti | Teşhis yaklaşımı |
|---|---|---|
| Doğal ifade | Gramer olarak mümkün ama Türkçede doğal duyulmayan tamlamalar; yarım veya dolambaçlı cümleler | Stage325 kuralının gerçek promptta tek kez ve doğru bağlamda bulunduğunu doğrula; canlı örnekleri satır düzeyinde incele |
| Nedensel hikâye | Çatışma var ama tetikleyici olay veya karakterin motivasyonu belirsiz kalabiliyor | Stage326 talimatını ve Stage302/315 hikâye girdisini takip et; olayın sözlere taşınıp taşınmadığını kontrol et |
| Hikâye tekrarı | Farklı dekor altında aynı yük/hesaplaşma/ayrılık/yardımlaşma çizgisi tekrarlanabiliyor | Stage327/328 hafızasının otomatik üretimde gerçekten okunduğunu ve başarılı üretimden sonra yazıldığını doğrula |
| Nakarat | Açıklama, art arda soru veya genel slogan; kısa ve ayırt edici ana kanca eksik | Tek kanca talimatının mevcut tek Lyrics prompt sahibinde olduğunu doğrula; gerçek nakaratı ölç |
| Tür kimliği | Bazı türler komşu türün yazım kalıbına kayabilir | Stage329 Organic Rap düzeltmesi dâhil birincil tür yönlendirmesini komşu türlerle regresyon test et |
| Prompt karmaşası | Eski ve yeni talimatlar aynı anda etkili olabilir | Aktif çağrı yolunu ve gerçek birleştirilmiş promptu incele; tarihsel kodu aktif sanma |
| CI / sürüm zinciri | Eski testler yeni sürüm etiketini beklemeye devam edebilir | Davranış testleriyle release identity testlerini ayır; sürüm yükseltmesinde yalnızca kimlik sabitlerini güncelle |

## 4. Değişmez mimari sınırları

- Yeni Gemini/API çağrısı yok.
- Yeni hikâye motoru, ikinci editoryal motor, validator, retry loop veya kalite kapısı yok.
- Düşük editoryal puan ilk üretimi engellemez.
- Otomatik tam şarkı yeniden yazımı yok.
- Yeni özellik veya ek prompt katmanı yok.
- Tek mevcut Lyrics prompt sahibi korunur; kısa ve doğrudan düzeltmeler yalnızca mevcut ilgili talimatın içinde yapılır.
- Stage270 doğal yazarlık ilkeleri, Stage291/302 hikâye mimarisi, Stage303 anlamsal çeşitlilik, Stage325 doğal ifade, Stage326 nedensellik, Stage327/328 aktif hafıza ve Stage329 tür kimliği korunur.
- Birincil Music DNA, ana şarkı dili, Styles üretimi ve mevcut çıktı sözleşmesi değişmez.
- Backend, API sözleşmesi, Render dağıtımı ve Android uygulama kimliği değiştirilmez.

## 5. Kontrollü test protokolü

### A. Sabit koşullar

Karşılaştırılan üretimlerde aynı birincil Music DNA, ana dil, BPM, vokal yönü, kullanıcı hikâye talebi ve form kullanılır. Yalnızca test edilen tek değişken değiştirilebilir. Farklı türlerden alınan puanlar aynı test gibi karşılaştırılmaz.

### B. Test grubu

En az sekiz üretim:
- Organic Afro House: 1
- Emotional Trap / Melodic Rap: 2 farklı insan hikâyesi
- Modern Trap / Drill: 1
- Boom Bap / Soul Hip-Hop: 1
- Organic Rap: 1
- Turkish Pop: 1
- Melodic Rap / Hip-Hop / R&B: 1

### C. Kör editoryal puanlama

Her şarkı aynı yedi ölçütte bağımsız puanlanır:
1. Doğal Türkçe
2. Hikâye ve anlatı bütünlüğü
3. Özgünlük
4. Anlam bütünlüğü
5. Nakarat gücü
6. Tür uyumu
7. Editoryal kalite

Ayrıca giriş, gelişme, çatışma, sonuç ve karakter değişimi niteliksel olarak incelenir. Bu alt başlıklar yeni üretim motoru veya ek puanlama kapısı değildir.

### D. Değişiklik kabul koşulu

Bir yama ancak:
- hedeflenen kusuru gerçek örneklerde azaltıyorsa,
- diğer altı kalite boyutunda anlamlı gerileme oluşturmuyorsa,
- önceki başarılı testleri koruyorsa,
- prompt sahipliğini ve mevcut Gemini çağrı sayısını değiştirmiyorsa
kabul edilir.

Tek bir yüksek puanlı örnek yeterli sayılmaz. Aynı yöndeki sonuç farklı hikâyelerde ve ilgili türlerde tekrarlanmalıdır.

## 6. Yama uygulama sırası

1. **Aktif yol doğrulaması:** Gerçek Gemini isteğinin hangi prompt birleştiricisinden geçtiğini, hikâye girdisini ve hafıza rehberliğini doğrula.
2. **Başarı koruma:** Stage329 tabanındaki mevcut davranış testlerini ve Android paket kimliğini sabitle.
3. **Canlı benchmark:** Aynı koşullarda test üretimlerini kaydet; metin, tür ve editoryal puanları birlikte sakla.
4. **Kök neden seçimi:** En çok tekrarlanan kusurun prompt, hikâye girdisi, hafıza entegrasyonu veya tür yönlendirmesinden hangisine ait olduğunu kanıtla.
5. **Tek hedefli yama:** Yalnızca o sorumlu noktayı değiştir; diğer talimatları yeniden yazma.
6. **Regresyon:** Önceki testler, ilgili tür komşuları, beş çalışma kopyası, sürüm kimliği ve APK derlemesini doğrula.
7. **Canlı doğrulama:** Aynı koşullu yeni üretimlerle editoryal artışı ölç. Teknik test başarısını şarkı kalitesi artışı olarak raporlama.

## 7. İlk uygulama kararı

Bu Stage330 başlangıç commit'i yalnızca denetim planını kaydeder. İlk gerçek üretim yaması, aktif Gemini promptunun ve Stage327/328 hafıza akışının çalışma anındaki çıktısı doğrulandıktan sonra hazırlanacaktır. Mevcut kanıtlar doğal ifade ve olayın sözlere taşınması alanlarını ilk canlı inceleme önceliği yapar; henüz tek bir kök neden kanıtlanmış gibi davranılmaz.

**Başarı tanımı:** Yalnızca ortalama puanın yükselmesi değil; doğal dil, hikâye, özgünlük, nakarat ve tür uyumunun farklı üretimlerde tutarlı kalması ve önceki güçlü örneklerin geriye gitmemesidir.


## 8. Stage330 active-runtime audit

The exact Stage329 source ZIP was downloaded from the successful Stage329 workflow artifact, checksum-verified, and inspected rather than relying only on repository helper tests.

Verified runtime order and ownership:
- `index.html` loads `stage302-human-story-engine.js` before `app.js`, then loads `stage287-compact-human-songwriting.js` and `stage288-complete-prompt-synthesis.js`.
- Stage287 becomes the active global `makeLyricsPrompt` after `app.js` loads, and delegates editorial writing to Stage288. The existing lyrics request then passes that prompt through the Stage287-owned envelope, without a second selection snapshot.
- The actual prompt assembled from this runtime path was 4,996 characters in a representative Turkish Emotional Trap context. The natural-language, story-cause, hook, story-progression and final-check sections each appeared exactly once.
- The actual prompt included Stage325 phrase-level Turkish naturalness guidance, Stage326 causal story progression and the supplied story-memory guidance.
- Stage328 semantic memory is read into the existing `storyDiversityGuidance` field and saved only after a successful automatic lyric result. This is local device memory, not a server-side semantic index.

A separate risk is now marked for controlled testing: Stage315 selects some optional story axes independently. In a representative generated seed, a serious moral-choice premise was paired with the optional emotional register “Oyunbazlık ve mizah”. Stage315 labels these hints optional, but Stage288 should be checked to ensure Gemini treats narrative mode and emotional register as subordinate to the actual premise and believable character behaviour. This is a risk signal, not yet a confirmed cause of the recent lyric defects; no patch is applied until matched live outputs confirm it.

## 9. Stage330 regression guard

A new test file, `tests/test-stage330-quality-stability.js`, verifies the packaged HTML order, the actual Stage287-to-Stage288 prompt path, one-owner naturalness/story/hook sections, primary genre routing, user-story priority, real lyric evidence flowing through Stage327 memory, and the app's successful-generation memory wiring.

The Stage330 CI workflow downloads and verifies the exact Stage329 source artifact, then runs the existing Stage320–329 suite plus the new active-path test. It does not modify runtime code, make a Gemini request, or build a new APK. This keeps the current release stable while adding a guard against testing a helper prompt that is not the packaged active prompt.


### Stage330 CI result

The Stage330 workflow recovered the exact Stage329 source artifact, verified its SHA-256, and ran the complete Stage320–330 regression set: **73 tests passed, 0 failed**. This confirms prompt-path wiring, memory flow, existing regression coverage and release-source integrity. It does not claim a live Gemini lyric-quality improvement; that remains the next controlled validation step.

Workflow: https://github.com/ersindede04-cmyk/songdna-studio-2/actions/runs/49892530116
