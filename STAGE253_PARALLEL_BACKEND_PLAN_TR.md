# Stage253 — Paralel Backend Yenileme Planı

Tarih: 2026-12-10
Dal: `stage253-parallel-backend`
Temel: `stage252-development`
Durum: **İzole geliştirme dalı açıldı; kaynak envanteri ve mimari hazırlık sürüyor. Kod/Render geçişi henüz yapılmadı.**

## Amaç

Stage252 uygulamasını temel alarak yeni, bağımsız bir MelodiDNA backend servisi hazırlamak. Mevcut `songdna-ai-api` Render servisi ve Stage198 dağıtımı yeni servis doğrulanana kadar çalışır durumda kalacak.

## Kesin koruma sınırları

- Eski `songdna-ai-api` servisini silme, durdurma veya yapılandırmasını değiştirme.
- Yeni servisi ayrı Render hizmeti olarak tasarla; mevcut servisin adresini ve environment değerlerini değiştirme.
- `GEMINI_API_KEY` ve `APP_ACCESS_TOKEN` değerlerini kaynak koda, testlere veya loglara koyma.
- Android applicationId `com.songdna.studio` ve Stage252 istemci API sözleşmesini koru.
- Mevcut endpoint'ler: `/health`, `/api/lyrics`, `/api/style`, `/api/command`, `/api/lyrics-audit`, `/api/story-plan`.
- Canlı Gemini çağrısı, Render servisi oluşturma ve deploy için ayrı açık onay al.

## Doğrulanmış ilk bulgular

- GitHub `backend/server.js` blob SHA: `44d2f4a50019962019f80b3e24eebfd32a5db8f5`.
- Bu dosyadaki model allowlist `gemini-3.1-flash-lite`, `gemini-3.6-flash`, `gemini-3.8-flash` kimlikleriyle sınırlı.
- Kullanıcının Render'da gözle doğruladığı `GEMINI_MODELS` listesinde `gemini-3.5-flash-lite,gemini-3.5-flash,gemini-3.1-flash-lite` bulunuyor. Mevcut kod ilk iki kimliği sessizce filtreliyor.
- Bu bulgu gerçek canlı deploy'un aynı dosya olduğunu henüz kanıtlamaz; Render deploy commit/build/start ayrıntıları ayrıca doğrulanmalıdır.
- Repo kökünde Stage252 manifestleri ve raporları var; ancak bu dalın kökünde Stage252 tam kaynak ZIP'i görünmüyor. Uygulama kaynak ağacı doğrulanmadan tahmini istemci değişikliği yapılmayacak.

## Yeni servis tasarım hedefleri

1. Ayrı `backend-stage253/` kaynak dizini; mevcut `backend/` dosyalarına dokunulmayacak.
2. Node.js LTS uyumlu, küçük bağımlılık yüzeyi ve açık health/version bilgisi.
3. Desteklenen Gemini Developer API metin modelleri için doğrulanmış allowlist; bilinmeyen model kimlikleri sessizce kaybolmayacak, güvenli başlangıç uyarısı/konfigürasyon hatası verecek.
4. Model sırası ortam değişkeninden okunacak; tekrarlar kaldırılacak ve desteklenmeyen değerler açıkça raporlanacak.
5. Geçici 429/500/502/503/504, ağ hatası ve timeout için sınırlı fallback; 400/401/403 gibi kalıcı istek/kimlik hatalarında gereksiz model dolaşımı yapılmayacak.
6. Her model denemesi için model adı, HTTP durum sınıfı ve süre gibi anahtar/prompt içermeyen tanılama kaydı.
7. Tek `GEMINI_API_KEY`, mevcut `APP_ACCESS_TOKEN` kimlik doğrulaması, hız sınırı, istek boyutu ve aynı endpoint/response sözleşmesi.
8. Gerçek ağ çağrısı yapmayan mock tabanlı testler: model sırası, 429→yedek, 503→yedek, timeout→yedek, 400/403'te durma, tüm modeller tükenince doğru hata, health/auth ve endpoint sözleşmesi.
9. İstemci yönlendirmesi ayrı değişiklik ve ayrı test aşaması olacak; yeni servise geçiş ancak paralel servis doğrulandıktan sonra.

## Aşamalar ve kapılar

- P0 — Stage252 kaynak arşivini/gerçek kaynak ağacını bul, SHA-256 + ZIP CRC + manifest + güvenli yol denetimi yap.
- P1 — Stage198 ve Stage252 istemci API sözleşmelerini karşılaştır; endpoint ve response uyumluluk matrisi çıkar.
- P2 — Yeni backend'i `backend-stage253/` altında yaz; legacy dosyaları değiştirme.
- P3 — Mock tabanlı otomatik testler, syntax ve yerel smoke testlerini çalıştır.
- P4 — Ayrı Render servisi oluşturma ve secret'ları güvenli tanımlama: kullanıcıdan ayrıca açık onay bekle.
- P5 — Yeni serviste gerçek Gemini smoke testleri ve kontrollü test trafiği: kullanıcıdan ayrıca açık onay bekle.
- P6 — Yeni servise istemci geçişi, eski servise rollback yolu korunarak: kullanıcıdan ayrıca açık onay bekle.
- P7 — Eski servisi kapatma/silme: ancak uzun süreli başarılı doğrulama ve açık kullanıcı onayıyla.

## İlk teknik görev

Stage252'nin gerçek kaynak ZIP'ini veya doğrulanmış kaynak ağacını edin. Kaynak eksikliği giderilmeden backend/istemci davranışını varsayarak yeniden yazma.


## 2026-12-10 — P0 kısmi tamamlandı: Stage198 sözleşmesi doğrulandı

- Stage198 ZIP Library'den salt-okunur alındı: 3,688,787 bayt, SHA-256 `d2f89c90a0b9c81842e5605a4df8f4c31e5101e186bb9453a12f00a7ae142bee`, 947 girdi, ZIP CRC PASS.
- Manifestte Stage198 / 7.6.8, Node 22.x, `/health`, tek `GEMINI_API_KEY`, `APP_ACCESS_TOKEN` ve beş üretim endpoint'i doğrulandı.
- Endpoint istek/yanıt alanları, auth, rate limit, payload sınırları, hata sınıfları ve fallback davranışı `STAGE253_STAGE198_API_CONTRACT_INVENTORY_TR.md` dosyasına kaydedildi.
- Önemli: Stage198 arşivinin kendisinde de 3.5 Flash ve 3.5 Flash-Lite allowlist'te yok; kullanıcının mevcut model listesi iki model kaybediyor. Bu yeni backend'de düzeltilmesi gereken doğrulanmış kusur.
- Stage252 ana kaydı kaynak ZIP için `MELODYDNA_8_1_0_STAGE252_PHASE1_SOURCE.zip` ve SHA-256 `3f4243d1cd6e19e7691d9c75c413138a2042544f476aa19b2b25ae176e28d546` bildiriyor; ancak bu oturumda arşiv Library listelemesinde ve GitHub dosya aramasında bulunamadı. Gerçek Stage252 istemci kaynak ağacı görülmeden API sözleşmesi karşılaştırması tamamlandı denmeyecek.
- Yeni backend kodu ve otomatik testler henüz oluşturulmadı. Eski `backend/` dizini ve Render servisi değiştirilmedi.

### Güncel sonraki görev
Stage252 kaynak ZIP'ini veya eşdeğer doğrulanmış kaynak ağacını edin; SHA/CRC/manifest kontrolü yap; Stage252 istemci çağrı noktalarını Stage198 sözleşmesiyle karşılaştır. Sonra `backend-stage253/` uygulamasını yaz ve mock testlerini ekle. İkinci Render servisi ve gerçek Gemini testi ayrıca açık onay bekler.


## 2026-12-10 — P2 ilk uygulama ve P3 mock doğrulama

- Yeni bağımsız servis `backend-stage253/` altında oluşturuldu; mevcut `backend/` dizinine dokunulmadı.
- Node.js 22.x, sıfır runtime bağımlılığı, ayrı Render blueprint taslağı ve health endpoint'i eklendi.
- Stage198 HTTP endpoint adları ve başarı yanıtı alanları korundu: lyrics/style/command/audit/storyPlan; kimlik doğrulama `X-App-Token`, tek `GEMINI_API_KEY`.
- Model allowlist'i açıkça yapılandırılan üç kimlikle sınırlandı: `gemini-3.5-flash-lite`, `gemini-3.5-flash`, `gemini-3.1-flash-lite`. Desteklenmeyen model kimliği sessizce filtrelenmek yerine servis başlangıcını durdurur.
- 429, 404, 408, 500, 502, 503, 504, ağ hatası ve timeout için kontrollü model fallback'i; kalıcı 400/401/403 için durma davranışı eklendi.
- Loglar model adı, görev, HTTP durum sınıfı, süre ve hata koduyla sınırlı; prompt ve API anahtarı loglanmıyor.
- GitHub Actions CI workflow eklendi. İlk iki denemede test dosyalarının başındaki fazladan tek tırnak nedeniyle testler RED verdi; dosyalar düzeltildi. Bu başarısız denemeler gizlenmedi, nihai doğrulama ayrı commit'te çalıştırıldı.
- İlk başarılı CI run: `48596425966`, commit `9291a316b9bd96796ccc29c2708e8cc5bbedbbd8`; `node --check` PASS ve mock testleri 5/5 PASS.
- Ağ hatasında fallback davranışı ayrıca düzeltildi ve yeni mock senaryosu eklendi. Son doğrulama run'ı `48596640524`, head commit `6d723f6faeb592e12a36c458d4378639c029a5cb`; bu kayıt yazılırken sonuç bekleniyor.
- Stage252 tam kaynak ZIP'i hâlâ elde değil. Dolayısıyla Stage252 gerçek istemci çağrı noktaları, timeout/abort davranışı ve response tüketimi karşılaştırılmadı; tam istemci uyumluluğu henüz doğrulanmış değildir.
- Yeni Render servisi oluşturulmadı; secret eklenmedi; gerçek Gemini isteği, deploy, uygulama trafiği yönlendirmesi veya eski Render üzerinde değişiklik yapılmadı.

### Kalan kapılar
1. Son CI run sonucunu al ve gerekiyorsa düzelt.
2. Stage252 kaynak ZIP'ini geri edin; istemci API sözleşmesini gerçek kaynakta doğrula.
3. Story-plan ve Lyrics response schema'sını Stage252 istemci beklentileriyle karşılaştır.
4. Ayrı Render servisi için kullanıcıdan açık onay al; onay gelmeden provisioning/deploy yok.


## 2026-12-10 — P3 mock doğrulama kapısı tamamlandı

- Son CI run: **48596874755** — SUCCESS.
- Doğrulanan commit: `400ffcdcae9da78583a46a92447e05ca16cd1284`.
- Node.js: 22.23.5.
- `npm run check`: PASS.
- `npm test`: 6/6 PASS, 0 FAIL.
- Testler: health/model sırası, hatalı app token 401, 429 sonrası fallback, ağ hatası sonrası fallback, kalıcı 400'de fallback'i durdurma. Testte Gemini HTTP yanıtları yerel mock ile sağlandı; Google'a gerçek istek gönderilmedi.
- Önceki RED test denemeleri düzeltme geçmişinde korunuyor; son başarılı run gerçek son commit'i doğruluyor.
- Sonraki engel: Stage252 gerçek istemci kaynak arşivi henüz bulunmadı. Bu nedenle API uyumluluk karşılaştırması ve Render provisioning öncesi kabul kapısı açık kalıyor.
- Render hizmeti oluşturulmadı; secret eklenmedi; canlı Gemini/Render çağrısı veya trafik yönlendirmesi yapılmadı.
