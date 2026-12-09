# MelodiDNA Stage253 — Ana Geliştirme Kaydı

Güncelleme: 2026-12-10
Durum: **Başlatıldı — Stage252 tabanı doğrulandı; runtime değişiklikleri henüz başlamadı.**
Sürüm: **8.1.2**
Depo: ersindede04-cmyk/songdna-studio-2
Dal: stage253-development
Başlangıç commit'i: 942778953a421a8a0211bc1004e1ce897a4790a8 (Stage252 / 8.1.1)

## 1. Tek sürüm kararı
Kullanıcı kararı: Bütün hikâye kalite, DNA kütüphanesi, Story Fusion ve depolama geliştirmeleri tek Stage253 / 8.1.2 sürümünde tamamlanacaktır. Stage254/255 açılmayacak. Teknik işler ayrı fazlara ve commit'lere bölünebilir; bunlar yeni Stage değildir.

## 2. Doğrulanmış başlangıç tabanı
- Stage252 dalı: stage252-development; dal başı 942778953a421a8a0211bc1004e1ce897a4790a8.
- Stage252 kaynak paketi: MELODYDNA_8_1_1_STAGE252_STORY_COHERENCE_PHASE2_SOURCE.zip
- SHA-256: dc30d8d621822d0cdc7fb6fcc7e94054486858ded5133f484b696fc6f0839bc7
- Manifest: 10,172,141 bayt, 1,522 ZIP girdisi, ZIP CRC PASS.
- Stage252 Faz 2: scoreCoherence(seed), 96 adaylı tutarlılık seçimi ve altı bileşenli nedensel zincir.
- Korunan döngü: 32 slot / 16 kategori, her kategoriden sonra aşk hikâyesi.
- Korunan cooldown: bileşen başına 8 başarılı teslimat.
- generate() tek başına kalıcı hafıza/sayaç ilerletmez; yalnızca başarılı teslimattan sonra remember() ilerler.
- Kullanıcı hikâyesi önceliği ve tek kanonik naturalCommand alanı korunur.
- Stage252 Android APK workflow run #5 SUCCESS; 8.1.1 / versionCode 97 / applicationId com.songdna.studio. Stage253 hedefi 8.1.2 / versionCode 98.
- Stage198 Render backend, API/auth sözleşmesi, Render yapılandırması ve tek GEMINI_API_KEY değişmez koruma alanıdır.

## 3. Kaynak inceleme notu
Stage252 kaynak ZIP'i GitHub main dalında bulunur; runtime dosyaları ZIP arşivi içindedir. Stage253 runtime yaması yapılmadan önce arşiv checksum/CRC ile çıkarılmalı, gerçek dosya envanteri ve aktif runtime aynaları incelenmelidir. stage253-source-audit workflow'u bu salt-okunur inceleme için kuruldu.
Stage252 backend kaynağında story-blend girdi/yanıt normalizasyonu ve prompt dalı bulundu. Bu, kalıcı hikâye kütüphanesi veya üç modlu Story Fusion Engine'in tamamlandığı anlamına gelmez. Mevcut istemci bağlantısı ve çağrı zinciri arşiv incelemesinde doğrulanacaktır. Var olan özellikler yeniden yazılmayacak.

## 4. Stage253 hedef kapsamı

### A. Hikâye-Lyrics sadakati
- Onaylı hikâye planını Lyrics çıktısıyla ana olay, karakter/ilişki, olay sırası, çatışma, dönüm noktası ve final bakımından karşılaştır.
- Metafor, ironi, lehçe, sanatsal anlatım ve bilinçli tekrarı yanlışlıkla çelişki sayma.
- Yalnızca anlamı bozan sapmalara sınırlı onarım uygula; sınırsız yeniden üretim döngüsü kurma.
- Kullanıcı hikâyesi, özel isimler, açık ifadeler ve olay sırası korunur.

### B. Editoryal hikâye kalite motoru
- Gerçekçilik ve yaşanabilirlik; doğal, deyimsel ve akıcı dil.
- Aşırı bayağılık, ucuz romantizm, jingle/slogan/çocuk şarkısı hissinden kaçınma.
- Klişe/jenerik AI ifadeleri, zoraki metafor, kafiye uğruna anlamsızlık ve yapay dramatik sıçramaları azaltma.
- Karakter motivasyonu, ilişki tutarlılığı, neden-sonuç, zaman/bakış açısı ve inandırıcı karakter değişimi.
- Her bölümün anlatıyı ilerletmesi; Verse 2'nin Verse 1'i tekrarlamaması; nakaratın hikâyeye özgü hook taşıması.
- Stage159/160 doğallık standardı ve Stage252 kalite kuralları korunur. Basitlik çocukça/bayağı anlatım değildir.

### C. Story DNA metadata ve kütüphane
Başarılı ve teslim edilmiş hikâyelerden aranabilir metadata çıkar: kimlik/zaman/dil/tema/tür; karakter/roller/ilişkiler/motivasyonlar; mekân/başlatıcı olay/çatışma/dönüm noktası/final; bakış açısı/zaman çizgisi/duygusal akış/anlatı biçimi; imgeler/motifler/kalite puanları/benzerlik parmak izi/kaynak soyu.
- Hikâye sayısına sabit üst sınır koyma. Fiziksel sunucu kapasitesi ve işletim bütçesi izlenir.
- Başarılı arşiv kayıtları önbellek temizliği nedeniyle silinemez.
- Kullanıcının özel hikâyesi açık izin olmadan ortak/kalıcı arşive eklenmez.
- Kullanıcı verileri arasında erişim karışması engellenir.

### D. Story Fusion Engine — üç mod
1. Olay örgüsü harmanlama: uyumlu olay/çatışma/dönüm noktası öğelerinden yeni kurgu.
2. Karakter ve dünya harmanlama: karakter özellikleri, ilişkiler ve mekânlardan yeni karakter/dünya.
3. Tema ve duygu harmanlama: tematik/duygusal unsurlardan yeni anlatı.
- Uygun olduğunda 2–4 kaynak hikâyenin yalnızca seçilmiş yapısal unsurlarını kullan.
- Kaynak metinleri yapıştırma veya cümleleri kopyalama; yeni bağlantılar ve anlatı oluştur.
- Anlam uyumu ve nedensellik çeşitlilikten önce gelir.
- Kaynak kombinasyonlarını ve yeni hikâyeyi benzerlik kontrolünden geçir.
- Her yeni hikâye bağımsız kalite/özgünlük denetimine girer.
- Kullanıcının açık hikâyesi/karakterleri/sonu izinsiz değiştirilmez.

### E. Depolama ve önbellek
- Ana kütüphane sunucu tarafında kalıcı depolamada tutulur; hikâye sayısına sabit limit konmaz.
- Telefon/istemci için başlangıç yerel önbellek bütçesi 100 MB.
- LRU/erişim sıklığı temizliği yalnızca yeniden indirilebilir önbelleği kaldırır; ana arşiv kayıtlarını silmez.
- Arşiv, indeks, önbellek, geçici üretim ve yedekler ayrı yönetilir.
- Depolama sağlayıcısı ve Render kalıcı disk imkânı mevcut yapılandırma incelendikten sonra belirlenir. Canlı dağıtım veya secret değişikliği bu kaynak geliştirme onayına dahil değildir.
- Depolama kotası, sağlık durumu, başarısız yazma, yedekleme ve geri yükleme testleri bulunur.

### F. Kalite puanlama ve test
- Gerçekçilik, doğal dil, olay örgüsü, özgünlük, karakter gelişimi, edebi kalite, klişe/bayağılık ve müzikal uygunluk ayrı eksenlerde ölçülür.
- Heuristik puanlama tek başına LLM editoryal değerlendirmesinin veya kullanıcı kabul testinin yerine geçmez.
- Eşik altı hikâye arşivlenmez; sınırlı düzeltme sonrası tekrar değerlendirilir.
- Kullanıcı hikâyesi önceliği, başarılı/başarısız teslimat sayaçları, 32-slot döngü, 8-success cooldown, Stage198 ve runtime aynaları korunur.

## 5. Değişmez koruma koşulları
Stage198 Render/API/auth/APP_ACCESS_TOKEN, tek GEMINI_API_KEY, Android applicationId, 32-slot kategori/aşk döngüsü, 8-success cooldown, kullanıcı hikâyesi önceliği, naturalCommand, başarılı teslimat dışında hafıza/sayaç ilerlememesi, Story DNA/Story Diversity/Original Story Memory mevcut davranışları, Music DNA katalog kimlikleri, 28 şarkı dili profili, 14 arayüz dili, Styles/Lyrics sözleşmesi ve aktif runtime aynaları korunur. Python varsayılan araç değildir; Node.js/GitHub Actions önceliklidir. Canlı Render dağıtımı ve canlı Gemini çağrısı ayrıca onay olmadan yapılmaz.

## 6. Uygulama sırası — tek Stage253 içinde
1. Kaynak ZIP'i çıkar; aktif kaynak, çağrı zinciri ve test envanterini doğrula.
2. Önce storyPlan→Lyrics sadakat regresyonlarını yaz; sonra sınırlı onarım uygula.
3. Editoryal kalite kurallarını gerçek üretim prompt/akışına bağla; gerçekçilik/doğallık/klişe testleri ekle.
4. Story DNA metadata şemasını ve başarılı hikâye kayıt akışını kur.
5. Sunucu kalıcı arşiv adaptörü, kullanıcı kapsamı/gizliliği, indeks ve yedekleme sözleşmesini uygula.
6. 100 MB istemci önbelleğini arşivden bağımsız kur.
7. Üç modlu Story Fusion Engine'i mevcut story-blend altyapısıyla bütünleştir; benzerlik ve kalite kapıları ekle.
8. Uçtan uca, regresyon, syntax, mirror, depolama, hata/rollback ve build doğrulamalarını tamamla.
9. Tek Stage253 / 8.1.2 kaynak paketi, manifest, QA ve Android APK çıktısını hazırla.

Her teknik faz ayrı commit olur. Fazlar Stage numarası değildir.

## 7. Başlangıç durumu
- Stage253 dalı ve başlangıç kaydı oluşturuldu; runtime kodu henüz değiştirilmedi.
- Stage253 testleri henüz çalıştırılmadı.
- Kaynak ZIP SHA/CRC bilgisi Stage252 manifestinde kayıtlı; Stage253 audit workflow tekrar doğrulayacak.
- Android hedefi 8.1.2 / versionCode 98; build henüz yapılmadı.
- Fiziksel cihaz, WebView ve canlı Render/Gemini testleri yapılmadı.
- Kalıcı sunucu depolama sağlayıcısı mevcut Render yapılandırması incelendikten sonra netleştirilecek.

## 8. Sonraki ilk görev
stage253-source-audit workflow sonucunu kontrol et; Stage252 kaynak arşivini artifact olarak alıp çalışma alanına çıkar; checksum/CRC ve dosya envanterini yeniden doğrula. Gerçek story-diversity-engine.js, Story DNA, Original Story Memory, makeLyricsPrompt, storyPlan/Lyrics aktarım zinciri, testler, render.yaml ve Gradle yapılandırmasını incele. Ardından storyPlan→Lyrics sadakat testleriyle Stage253 runtime geliştirmesine başla.
