# Stage253 — Stage198 API sözleşmesi envanteri

Tarih: 2026-12-10
Dal: `stage253-parallel-backend`
Kaynak arşiv: `SONGDNA_SMART_STUDIO_7_6_8_STAGE198_KAYNAK-STABLE.zip`

## Kaynak doğrulaması

- Arşiv Library'den salt-okunur olarak alındı.
- Boyut: 3,688,787 bayt.
- SHA-256: `d2f89c90a0b9c81842e5605a4df8f4c31e5101e186bb9453a12f00a7ae142bee`.
- ZIP girdisi: 947; CRC: PASS.
- Manifest: Stage198 / uygulama 7.6.8; Node 22.x; health `/health`.
- Render build/start referansı: manifestteki Stage198 ZIP açma ve iç backend dizininde npm install/start komutları.
- Bu inceleme yerel arşiv içeriğiyle sınırlıdır; canlı Render ayarları veya servisi değiştirilmedi.

## Taşınması gereken HTTP sözleşmesi

### Genel
- Health: `GET /health`; auth gerektirmez.
- Üretim uçları: yalnızca `POST`.
- Kimlik doğrulama başlığı: `X-App-Token`; değer `APP_ACCESS_TOKEN` ile sabit-zamanlı karşılaştırılır.
- Gövde: JSON nesnesi; zorunlu `prompt` string'i; boş olamaz, 150.000 karakter üst sınırı.
- İsteğe bağlı `model` alanı; yalnızca yapılandırılmış model havuzundan seçilebilir.
- CORS: `ALLOWED_ORIGIN`; OPTIONS preflight desteklenir.
- İstek gövdesi transport sınırı: 1.000.000 karakter; IP başına 60 saniyede 12 geçerli istek.
- Gemini anahtarı: tek `GEMINI_API_KEY`; uygulama tokenı: `APP_ACCESS_TOKEN`. İkinci Gemini anahtarı yok.

### Endpoint / başarılı yanıt
| Endpoint | Başarılı JSON alanı |
|---|---|
| `POST /api/lyrics` | `{ provider, model, fallbackUsed, usage, lyrics }` |
| `POST /api/style` | `{ provider, model, fallbackUsed, usage, style }` |
| `POST /api/command` | `{ provider, model, fallbackUsed, usage, command }` |
| `POST /api/lyrics-audit` | `{ provider, model, fallbackUsed, usage, audit }` |
| `POST /api/story-plan` | `{ provider, model, fallbackUsed, usage, storyPlan }` |

- `usage` Gemini yanıtının usage metadata'sından input/output/total token sayılarını taşır.
- `storyPlan` JSON nesnesi olarak doğrulanır; similarityScore 0–100 aralığında integer, diversityVerdict `accept | diversify | reject`; metin alanları doğrulanır.
- `/api/command` model çıktısı JSON nesnesi olarak normalize edilir ve yalnızca desteklenen alanlar döndürülür.

### Hata sözleşmesi
- 400: hatalı JSON veya prompt doğrulama.
- 401: eksik/geçersiz `X-App-Token`.
- 413: gövde sınırı aşımı.
- 429: IP rate limit veya Gemini kota/rate-limit.
- 502: upstream/JSON/schema hataları.
- 503: eksik Gemini anahtarı, Gemini kimlik/erişim hatası veya geçici erişilemezlik.
- 504: Gemini zaman aşımı.
- Hata gövdesi: `{ error, code? }`; story-plan doğrulama hatasında ayrıca `fields` bulunabilir.

## Yeni backend için önemli kök neden

Stage198 arşivindeki backend de şu allowlist'i içeriyor:
- `gemini-3.1-flash-lite`
- `gemini-3.6-flash`
- `gemini-3.8-flash`

`GEMINI_MODELS` değerleri `ALLOWED_FLASH_MODELS.has(x)` ile filtreleniyor. Bu nedenle kullanıcının Render'da gözlemlediği `gemini-3.5-flash-lite,gemini-3.5-flash,gemini-3.1-flash-lite` ayarında ilk iki model sessizce eleniyor; yalnızca 3.1 modeli kalıyor.

Fallback döngüsü model sırasını koruyor ve 429/503 veya `retryable` işaretli hatalarda sonraki modele geçiyor. Diğer kalıcı HTTP hatalarında döngü duruyor. Her model için 24 saniye üst sınırı, toplamda 78 saniye bütçe var. Bu davranış testlerle yeniden ele alınmalı; yeni sistemde 429, 500/502/503/504, ağ hatası ve timeout için kontrollü fallback; 400/401/403/404 için gereksiz model dolaşımını önleyen açık sınıflandırma hedefleniyor.

## Stage252 karşılaştırma durumu

- Stage252 ana ilerleme kaydı, kaynak arşiv adını `MELODYDNA_8_1_0_STAGE252_PHASE1_SOURCE.zip` ve SHA-256 `3f4243d1cd6e19e7691d9c75c413138a2042544f476aa19b2b25ae176e28d546` olarak bildiriyor.
- Bu oturumda söz konusu arşiv Library dosya listesinde veya GitHub dosya aramasında bulunamadı. Stage252 dalında görülen `backend/server.js` Stage198/Stage252 istemci ağacının yerine geçecek bir istemci sözleşmesi kanıtı değildir.
- Bu nedenle Stage252 istemci çağrı noktaları ve response tüketimi henüz karşılaştırılmış sayılmaz. Arşiv erişilince `postGemini` çağrıları, auth header, request body, timeout/abort ve her response alanının kullanımı doğrulanacak.
- Yeni backend kodu henüz yazılmadı; mevcut `backend/` dosyaları değiştirilmedi.

## Sonuç / sonraki adım

Stage198 sözleşmesi ve arşiv bütünlüğü doğrulandı. Bir sonraki kapı Stage252 kaynak ZIP'ini edinmek ve gerçek istemci sözleşmesini çıkarmaktır. Bu olmadan endpoint payload/response ayrıntıları tahmin edilerek yeni backend'e sabitlenmeyecek. Eski Render servisine, secrets veya canlı deploy'a müdahale yoktur.
