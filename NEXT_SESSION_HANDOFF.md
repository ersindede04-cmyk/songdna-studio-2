# MelodiDNA — Oturum Devri

- Aktif Stage: Stage253
- Sürüm: 8.1.2
- Android applicationId: com.songdna.studio
- Hedef Android versionCode: 98 (Stage252 8.1.1 build run #5 versionCode 97 ile başarıyla doğrulandı)
- Depo/dal: ersindede04-cmyk/songdna-studio-2 / stage253-development
- Başlangıç tabanı: Stage252 commit 942778953a421a8a0211bc1004e1ce897a4790a8
- Stage252 kaynak ZIP: MELODYDNA_8_1_1_STAGE252_STORY_COHERENCE_PHASE2_SOURCE.zip
- Stage252 SHA-256: dc30d8d621822d0cdc7fb6fcc7e94054486858ded5133f484b696fc6f0839bc7
- Stage252 son hikâye işi: deterministik scoreCoherence(seed), 96 adaylı tutarlılık seçimi, altı bileşenli nedensel zincir; 10/10 story regression, 5/5 syntax, 5/5 runtime mirror PASS.
- Korunan sözleşmeler: 32-slot kategori/aşk döngüsü; 8 başarılı teslimat cooldown'u; kullanıcı hikâyesi önceliği; naturalCommand; yalnızca başarılı teslimatta hafıza/sayaç ilerlemesi; Stage198 Render/API/auth/tek GEMINI_API_KEY.
- Stage252 Android build: run #5 SUCCESS, versionCode 97, artifact MELODYDNA-8.1.1-STAGE252-ANDROID-DEBUG.
- Stage253 runtime değişikliği henüz yapılmadı; başlangıç kaydı ve salt-okunur kaynak audit workflow'u kuruldu.
- Stage253 kalite standardı: STAGE253_STORY_SYSTEM_RULES_TR.md.
- Stage253 ana kayıt: STAGE253_MASTER_PROGRESS.md.

## Stage253 hedefi — tek sürümde tamamlanacak
Hikâye-Lyrics sadakati ve sınırlı onarım; gerçekçilik/doğallık/edebi kalite/bayağılık-klişe denetimi; karakter ve olay örgüsü derinliği; Story DNA metadata; sabit kayıt sayısı limiti olmayan sunucu hikâye arşivi; üç modlu Story Fusion (olay örgüsü, karakter/dünya, tema/duygu); benzerlik/özgünlük analizi; 100 MB yerel önbellek; test, manifest, kaynak paketi ve Android 8.1.2 build.

## Sonraki ilk görev
1. stage253-source-audit workflow sonucunu kontrol et.
2. Stage252 kaynak ZIP'ini artifact olarak indirip çalışma alanına çıkar; checksum/CRC ve dosya envanterini yeniden doğrula.
3. Gerçek story-diversity-engine.js, Story DNA, Original Story Memory, makeLyricsPrompt, storyPlan→Lyrics çağrı zinciri, testler, render.yaml ve Gradle yapılandırmasını incele.
4. Stage252 kaydındaki açık ilk görev olan storyPlan→Lyrics sadakat testleriyle başla.
5. Önce sentetik testleri yaz, sonra küçük/geri alınabilir uygulama yap; ilgili Node.js regresyonlarını çalıştır.
6. Her tamamlanan teknik fazı ayrı commit et; ana kayıt ve bu handoff dosyasını güncelle.
7. Canlı Render/Gemini dağıtımı veya secret değişikliği yapma.

## Çalışma standardı
ERSİN Kalite ve Çalışma Standardı zorunludur. GitHub/Node.js öncelikli; Python yalnızca zorunluysa. Tamamlanan Stage252 işlerini tekrarlama. Her test PASS/FAIL/BLOCKED/NOT TESTED olarak dürüstçe kaydet. Stage198 Render ve çalışan özellikleri koru. Tek Stage253 sürümü dışına yeni Stage numarası açma.
