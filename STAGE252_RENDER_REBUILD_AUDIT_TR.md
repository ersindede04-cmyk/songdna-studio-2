# Stage252 — Render / Gemini üretim sorunu ilk teknik denetimi

Tarih: 2026-12-10  
Durum: **Kaynak ve yerel backend denetimi tamamlandı; canlı Render teşhisi bekliyor.**  
Repo/dal: `ersindede04-cmyk/songdna-studio-2` / `stage252-development`

## Kapsam ve koruma

- Stage252, Stage198 Render backend'ini değiştirmedi; bu nedenle Stage252 yeni istemci/runtime referansıdır, Stage198 ise korunacak backend/API referansıdır.
- Canlı Render servisi, Gemini API anahtarı, APP_ACCESS_TOKEN, build/start ayarları veya deploy değiştirilmedi.
- Gizli değerler okunmadı, istenmedi veya rapora yazılmadı.
- Stage252 için yeni backend uydurulmadı; önceki doğrulanmış Stage198 dağıtım zinciri esas alındı.

## Kaynak bütünlüğü

### Stage198 arşivi

- Library dosyası: `SONGDNA_SMART_STUDIO_7_6_8_STAGE198_KAYNAK-STABLE.zip`
- Boyut: 3,688,787 bayt.
- SHA-256: `d2f89c90a0b9c81842e5605a4df8f4c31e5101e186bb9453a12f00a7ae142bee`.
- ZIP CRC: PASS.

### Stage249 son kaynak arşivi

- Library dosyası: `MELODYDNA_8_0_8_STAGE249_FINAL_SOURCE.zip`
- Boyut: 8,764,858 bayt.
- SHA-256: `c9d50097a5ec480e5dbb9c880a53a424bae456ba39c13a3314c931e9b7784680`.
- ZIP CRC: PASS.
- Stage249 içindeki Stage198 arşivi ile Library'deki Stage198 orijinalinin aynı bayt uzunluğunda olduğu doğrulandı.
- Aşağıdaki dosyalar Stage249 paketi ile orijinal Stage198 arşivinde byte-for-byte aynı:
  - `backend/server.js`
  - `backend/package.json`
  - `render.yaml`
  - kök `server.js`
  - `backend/DEPLOY_TR.md`

### Stage198 dağıtım sözleşmesi

- Render Root Directory: boş / repository root.
- Build: Stage198 ZIP'ini `render-stage198-source` içine açıp içindeki Stage197-uyumlu backend dizininde `npm install --omit=dev`.
- Start: aynı dizinde `npm start`.
- Health: `/health`.
- Node: `22.16.0`.
- Tek Gemini anahtarı: `GEMINI_API_KEY`.
- Uygulama erişimi: `APP_ACCESS_TOKEN`.
- API: `/api/lyrics`, `/api/style`, `/api/command`, `/api/lyrics-audit`, `/api/story-plan`.

## Yerel testler

Gerçek dış servis çağrısı yapılmadan, Stage198 backend yerel ve izole ortamda çalıştırıldı.

- `npm run check` / Node syntax: PASS.
- `GET /health`: PASS; Stage198 kimliği, endpoint yetenekleri ve model allowlist bilgisi döndü.
- Token olmadan `POST /api/lyrics`: HTTP 401; beklenen kimlik doğrulama koruması çalıştı.
- Geçerli yerel token + prompt, Gemini anahtarı tanımlı değil: HTTP 503 / `MAIN_GEMINI_KEY_MISSING`; beklenen teşhis yanıtı alındı.
- Yalnızca sentetik, gerçek olmayan bir anahtar değeriyle health: providers.gemini true ve yapılandırılmış model listesi doğru yansıtıldı. Bu, anahtarın Google tarafından kabul edildiğini göstermez.
- Gerçek Gemini isteği: NOT TESTED.
- Canlı Render health/log/deploy: NOT TESTED.

## Render ekranından gözlem

Kullanıcının 2026-12-10 tarihli ekran görüntüsünde:

- Servis: `songdna-ai-api`.
- Durum: Live.
- Repo: `ersindede04-cmyk/songdna-studio-2`.
- Dal: `main`.
- Gösterilen commit kısaltması: `94f0ff0`.
- Auto-Deploy: disabled; servis belirli bir commit üzerinden dağıtılmış.
- Build/Start komutları, Environment değişken adları/değerlerinin varlığı ve deploy logları ekran görüntüsünde görünmüyor.

Bu bilgiler tek başına API'nin sağlıklı olduğunu veya Gemini çağrısının çalıştığını kanıtlamaz.

## Önemli depo tutarsızlığı — doğrulanması gerekiyor

GitHub `main` dalında yapılan salt-okunur dosya incelemesinde:

- Kök dizindeki Stage198 kaynak ZIP'i mevcut.
- `backend/server.js` ve `backend/package.json` ise doğrudan dal ağacında eski 5.2.0 içeriği döndürüyor.
- Kök `render.yaml` dosyası `main` dalında bulunamadı.

Bu durum, Stage198 dağıtımının ZIP tabanlı özel Build/Start komutlarına bağlı olabileceğiyle uyumludur; ancak Render panelindeki gerçek komutlar ve dağıtılmış commit içeriği görülmeden kesinleştirilemez. Auto-Deploy kapalı olduğu için GitHub'daki güncel dosyaların canlı servise geçtiği varsayılmayacaktır.

## Sonraki adımlar — öncelik sırası

1. Render bağlantısı etkinleştirildikten sonra `songdna-ai-api` servisinin deploy commit'i, Build/Start komutları, Root Directory, deploy logları, runtime logları ve ortam değişkenlerinin yalnızca ad/varlık durumunu salt-okunur incele.
2. `/health` çıktısını ve loglarda ilk üretim denemesine ait HTTP/upstream hata kodunu al. API anahtarının kendisini asla görüntüleme veya loglama.
3. Hata sınıfını ayır: eksik/yanlış APP_ACCESS_TOKEN (401), eksik Gemini key (503), Google key/project/API erişimi (403), model bulunamaması (404), kota/rate limit (429), upstream/timeout (5xx/504), yanlış Build/Start/ZIP yolu veya eski commit.
4. Stage252 istemci API sözleşmesi ile Stage198 endpoint/response/auth sözleşmesini kaynak üzerinde karşılaştır.
5. Yalnızca kök neden kanıtlandıktan sonra Stage252 tabanlı, Stage198 ile geriye uyumlu backend düzeltmesi hazırla. Önce yerel test; sonra kullanıcı açıkça izin verirse canlı test ve deploy.
6. Eski servisi/sürümü silme; doğrulanmış rollback yolu korunmalı.

## Sonuç

Şu aşamada Stage198 backend kodunda bariz bir sözdizimi veya yerel auth/health hatası görülmedi. Model listesi kaynakta tanımlı ve yerel health yanıtında doğru görünüyor. Sorunun anahtardan kaynaklandığı henüz kanıtlanmadı. Kesin teşhis için Render'ın gerçek deploy/runtime logları ve Build/Start ayarları gereklidir.
