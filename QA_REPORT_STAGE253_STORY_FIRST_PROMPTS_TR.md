# Stage253 — Story-first prompt quality update

Date: 2026-12-10  
Branch: `stage253-parallel-backend`  
Latest verified quality source commit: `bcb58cc661002b67ef2326b987c3a6a93a6239ac`

## Scope

The first backend quality pass prioritizes story construction and human-sounding lyrics. It does not change the Android client, the old `songdna-ai-api` service, API authentication, endpoint paths, request shape, or successful response field names.

## Implemented

- Added `backend-stage253/quality-prompts.js` as a separate, testable quality-instruction module.
- Connected the module to the existing `/api/story-plan`, `/api/lyrics`, and `/api/lyrics-audit` task paths.
- Story planning now explicitly requires a protagonist, goal/need, inciting event, meaningful conflict, consequential turning point, and earned ending in a causal chain.
- Story planning is instructed to maintain narrator, character, relationship, setting, time, and event-order consistency; avoid generic/recycled plot skeletons; and preserve requested theme and language.
- Lyrics generation is instructed to preserve the approved/user story, advance the narrative by section, use idiomatic target-language phrasing, avoid forced rhyme and filler, and fit syllable density/stress/phrasing to supplied BPM and primary Music DNA. It now also avoids rhyming-prose, formulaic couplets, mechanically symmetrical lines and unnecessary song sections; it encourages a recognizable human point of view, credible motivation, emotional subtext and musical compression.
- Children-song, advertising-jingle, slogan-hook and mechanical-repetition patterns are explicitly disallowed unless the user asks for that style.
- Lyrics audit remains an audit-only task; its instruction respects the exact scope/schema supplied by the caller, scores each requested dimension independently, requires evidence, evaluates Music Fit only from supplied musical facts, and does not require rhyme. It supports separate review of story fidelity, originality, natural language, singability, DNA fit, cliché and jingle/children-song risk. Lyrics output preserves the client's exact title-plus-lyrics format.
- Story-plan response validation now rejects unsupported `themeType` values rather than returning a malformed plan.
- Existing endpoint and response contracts remain unchanged.

## Verification

- GitHub Actions run: `48620750256`
- Commit: `30e4fd918bc5bec8e25e86c627b05bd1e20e7f0c`
- Node.js: 22.23.5
- `npm run check`: PASS
- `npm test`: 14/14 PASS, 0 FAIL
- Tests use a local Gemini mock. They do not validate real model output.

Related static client-flow inspection: `STAGE252_APK_STORY_PIPELINE_STATIC_AUDIT_TR.md`. The APK confirms the client currently uses its local 32-slot story planner and calls `/api/lyrics` plus `/api/lyrics-audit`; it does not call `/api/story-plan`.

## Not tested / not changed

- Real Gemini generation using the new prompts: NOT TESTED.
- Deployment of this updated commit to Render: NOT PERFORMED. The existing parallel Render service remains on its previously deployed baseline; auto-deploy is disabled.
- Stage252 Android client integration with `/api/story-plan`: NOT VERIFIED. The complete Stage252 client source archive still needs recovery/inspection before claiming end-to-end wiring.
- Actual lyrics story-fidelity audit/repair orchestration in the new backend: NOT IMPLEMENTED in this pass.
- APK, physical Android device, WebView, and 14-language UI: NOT TESTED / OUT OF SCOPE.

## Next priority

1. Recover and inspect the exact Stage252 client source to trace the story-plan and lyrics request chain without guessing.
2. Build a bounded story-plan acceptance/diversification step that respects the existing 32-slot cycle, 8-success cooldown, user-story priority, and success-only memory writes.
3. Add post-generation story-fidelity checks against the approved plan, with one limited repair for clear high-confidence deviations. A low general quality score must never delete or block the first valid lyric output.
4. Add deterministic regression cases for causal coherence, narrator/character continuity, chronology, ending fidelity, duplicate motifs, and failed-delivery memory/cycle invariants.
5. Only after source-level and mock verification, schedule a separately approved live Gemini/Render validation. Keep the old backend and rollback route untouched.


## İkinci kalite iyileştirmesi — süreklilik ve yapısal özgünlük

- Lyrics talimatına `approvedStoryPlan`, `lyricsAnchor`, Story DNA ve Original Story Memory girdilerini bağlayıcı bir süreklilik kanonu olarak ele alma kuralı eklendi. Karakter kimliği/ilişkisi, bilgi sınırı, kronoloji, neden-sonuç, eşya sahipliği, vaatler ve final durumu bölümler arasında korunmalı; promptta verilmeyen geçmiş kesin bilgi gibi uydurulmamalı.
- Özgünlük denetimi kelime/mekân değişimine indirgenmedi. Karakter rolü, merkezî ikilem, dönüm noktası mekanizması ve final işlevinin önceki hikâyelerle yapısal benzerliği dikkate alınmalı.
- Duygusal eğri bölüm işlevlerine dağıtılmalı; her bölüm aynı yoğunlukta yazılmamalı. Bölümler yeni bilgi, bakış veya anlam katmalı.
- Lyrics audit talimatı, çağıranın şeması izin verdiğinde karakter/ilişki/anlatıcı bilgisi, kronoloji, neden-sonuç, dönüm noktası ve final tutarlılığını somut satır kanıtıyla denetleyecek şekilde genişletildi.
- Music Fit talimatı, melodi sağlanmadığında kesin nota-hece hizalaması iddiasını açıkça yasaklıyor; doğal vurgu ve nefes grupları mekanik eşit hece sayısına tercih ediliyor.
- Türkçe canlı değerlendirme rubriğine iki bağımsız eksen eklendi: karakter/zaman tutarlılığı ve yapısal özgünlük.
- Araştırma notuna ACL 2026 ConStory-Bench, 2025 Echoes in AI/Sui Generis ve Interspeech 2025 çok seviyeli hece kontrolü bulguları eklendi.

### Yeni kaynak kodu ve test durumu

- Prompt commit: `48d3558b03054ca88539704d21e8fc68e8c2f8fd`.
- Regresyon test commit: `a6a81484cbd662acedeaddb4bbab706af35b216e`.
- GitHub Actions run `48622589596` (run 37): bu rapor güncellenirken `in_progress`; PASS/FAIL sonucu henüz alınmadı.
- Bu testler yerel Gemini mock'u kullanır; canlı Gemini kalitesini kanıtlamaz.
- Güncel prompt değişiklikleri henüz Render'a dağıtılmadı. Önce CI sonucu doğrulanacak; sonra paralel servise dağıtım ve canlı değerlendirme yapılacak. Eski `songdna-ai-api` ve istemci trafik yönlendirmesi değiştirilmedi.

### CI düzeltme ve son test

- İlk run 37 (`48622589596`) sözdizimi kontrolünde STORY_PLAN dizisine eklenen iki cümle arasındaki virgül eksikliği nedeniyle başarısız oldu; bu hatayı gizlemeden kayda alındı ve düzeltildi.
- Düzeltme commit'i `b2ccba90e0503c41e4046b7945258ff6c84433fc` için run 39 (`48622766827`) SUCCESS: `npm run check` PASS; `npm test` 14/14 PASS, 0 FAIL.
- İlave regresyon assertion'ları commit `5712e82ad463ecb8067cd8411137ccdc5bd4918b` ile eklendi. Bu commit için run 40 (`48622828130`) bu kayıt anında devam ediyor; sonucu alınmadan son test PASS sayılmayacak.

- Ek run 40 (`48622828130`): syntax PASS; test 13/14. Tek başarısızlık, test assertion'ındaki büyük/küçük harf uyuşmazlığıydı; promptta cümle ortasındaki `treat` küçük harfle başlıyor. Üretim prompt kodu doğru; assertion commit `f9e550ac1cd69e530ebb96f587a6d4b61a4c6acb` ile düzeltildi. Sonraki Actions run'ı bekleniyor; tam CI yeşil olmadan yeni deploy yapılmayacak.

### Son doğrulama ve Render dağıtım durumu

- Düzeltilmiş assertion commit'i `f9e550ac1cd69e530ebb96f587a6d4b61a4c6acb` için GitHub Actions run 41 (`48622983906`) SUCCESS: `npm run check` PASS; `npm test` PASS. Önceki run 40'ın tek başarısızlığı büyük/küçük harf duyarlı test ifadesiydi; üretim kodu değişikliği gerektirmedi.
- Yeni prompt sürümünü paralel Render servisine dağıtmak için deploy `dep-dcdfdrfb9u1s73b97osg` başlatıldı; deploy commit'i `e5df3cd59f6ff28b52018f406c5a16a43efa7bcb`. Bu QA kaydı hazırlanırken durum `build_in_progress`; canlı çalışma ve endpoint doğrulaması henüz yapılmış sayılmaz.
- Eski `songdna-ai-api`, mevcut istemci trafik yönlendirmesi ve Android APK değiştirilmedi.


## Stage253 API deploy + Stage254 APK build — 2026-12-10

- Stage253 prompt/continuity code CI run 41 (`48622983906`) PASS; 14/14 tests.
- Parallel Render deploy `dep-dcdfdrfb9u1s73b97osg` LIVE at commit `e5df3cd59f6ff28b52018f406c5a16a43efa7bcb`. Startup logs confirm live URL and port 10000. External `/health` HTTP request and real Gemini calls were not verifiable from this environment; do not label them PASS.
- APK workflow first run `48627371329` stopped at source ZIP path check only; no Gradle build attempted. Corrected filename in workflow commit `82379080deccf029394f24110c36b520563af4d6`.
- Final Stage254 build run `48627546335` SUCCESS. Source SHA-256 `496b303547c617f32b284cc93a3f25328cb4e91384f10b3662a419be240c6954`; Gradle 8.9; package `com.songdna.studio`; versionName `8.1.1`; versionCode `98`.
- Artifact ID `16446675360`, name `MELODYDNA-8.1.1-STAGE254-ANDROID-DEBUG`. APK SHA-256 `d753391615dba3a678784d8ee2fa57c2494b448fd61041c82dbd72b675ae4981`.
- APK build and package identity checks PASS; physical device test and real Gemini benchmark remain pending. App should be configured to use `https://melodidna-parallel-api.onrender.com` with the user's existing APP_ACCESS_TOKEN. No secret was included in APK.
- Old `songdna-ai-api` and Stage198 integration untouched.
