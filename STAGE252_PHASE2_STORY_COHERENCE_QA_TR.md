# Stage252 / 8.1.1 — Hikâye-Üretim Faz 2 QA

Tarih: 2026-12-10

## Amaç
Otomatik hikâye seed'inde karakter, mekân, başlatıcı olay, çatışma, dönüm noktası ve final bileşenlerinin anlamsal/nedensel uyumunu artırmak. Mevcut döngü ve başarılı üretim hafızası sözleşmesi değişmeden korunur.

## Uygulanan değişiklikler
- `story-diversity-engine.js` içine deterministik `scoreCoherence(seed)` eklendi. Rol, mekân, olay, çatışma, dönüm noktası ve final için alan odaklı anlamsal etiketler kullanır.
- Altı ilişki puanı ağırlıklı biçimde birleştirilir: rol-mekân, rol-olay, mekân-olay, olay-çatışma, çatışma-dönüm noktası, dönüm noktası-final.
- Otomatik seed üretimi, cooldown dışındaki bileşenlerle 96 aday değerlendirir ve en yüksek tutarlılık puanlı adayı seçer. Son imza tekrarına karşı mevcut imza kontrolü korunur.
- Seed'e `coherenceScore` eklenir.
- Story brief'e rolün mekâna uygunluğu, olayın doğal tetiklenmesi, çatışmanın olaydan doğması, dönüm noktasının çatışmayı değiştirmesi ve finalin dönüm noktasından çıkması şartı eklendi.
- Root, www, Android assets, Android assets/www ve Android assets-runtime/www kopyaları byte-byte eşitlendi.
- Yeni sentetik test, tutarlı spor hikâyesi ile kasıtlı uyumsuz seed'i karşılaştırır; zayıf kombinasyonun puanını anlamlı ölçüde düşük doğrular.

## Korunan sözleşmeler
- 32 slotluk 16 kategori → her kategorinin ardından 1 aşk hikâyesi döngüsü.
- Her bileşen için 8 başarılı üretim cooldown'u.
- `generate()` yalnızca seed seçer; sayaç veya hikâye geçmişi yazmaz. İlerleme yalnızca başarılı teslimat sonrası `remember()` ile olur.
- Kullanıcı tarafından verilen hikâye önceliği ve `naturalCommand` akışı değiştirilmedi.
- Stage198 Render backend, API/auth, Render yapılandırması, APP_ACCESS_TOKEN, tek GEMINI_API_KEY ve Android applicationId değiştirilmedi.

## Test sonuçları
| Test | Sonuç |
|---|---|
| Stage252 sentetik hikâye tutarlılığı | PASS |
| Stage768 adaptif hikâye çeşitliliği | PASS |
| Stage197 bileşen cooldown / 32-slot | PASS |
| Stage190 hikâye çeşitliliği | PASS |
| Stage178 sahne çeşitliliği | PASS |
| Stage179 söz-hikâye hizalaması | PASS |
| Stage198 planner sözleşmesi / legacy migration | PASS |
| Stage234 özgün hikâye hafızası | PASS |
| Stage237 hikâye mimarisi | PASS |
| Stage233 naturalCommand / Lyrics sözleşmesi | PASS |
| Toplam hedefli regresyon | **10/10 PASS** |
| JavaScript syntax | **5/5 PASS** |
| Aktif runtime mirror bütünlüğü | **5/5 PASS** |

## Sınırlar
- APK, fiziksel Android cihaz, gerçek WebView ve canlı Render/Gemini testleri NOT TESTED.
- Gradle versionName 8.1.0 / versionCode 96; Android release build hâlâ BLOCKED_PENDING_VERSION_CODE_VERIFICATION.
- Puanlayıcı anlamsal sezgisel etiketlerle çalışır; gerçek LLM üretim kalitesi veya kullanıcı kabul testi yerine geçmez.

## Kaynak paketi
- `MELODYDNA_8_1_1_STAGE252_STORY_COHERENCE_PHASE2_SOURCE.zip`
- Boyut: 10,172,141 bayt
- ZIP girdisi: 1,522
- CRC: PASS
- SHA-256: `dc30d8d621822d0cdc7fb6fcc7e94054486858ded5133f484b696fc6f0839bc7`
- Paket: SOURCE_ONLY
