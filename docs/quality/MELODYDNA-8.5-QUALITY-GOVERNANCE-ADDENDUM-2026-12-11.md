# MelodiDNA 8.5 — Kalite Standardı Ek Kuralları
**Tarih:** 2026-12-11  
**Hedef kaynak dalı:** `stage258-causal-story-engine`  
**Belge türü:** `MELODYDNA-8.5-CURRENT-QUALITY-STANDARD.md` belgesini tamamlayan bağlayıcı ek  
**Önem:** Bu belge ana kalite standardını silmez veya geçmiş kararları geçersiz kılmaz. Aşağıdaki kurallar mevcut standarda eklenir. Çelişki görüldüğünde kullanıcı tarafından en son açıkça onaylanan karar esas alınır.

---

## 1. Kalite denetleyicilerinin korunması ve görev sınırları

MelodiDNA'nın kalite denetimi sade, anlaşılır ve görev çakışması yaratmayan bir yapıda tutulmalıdır. Yeni motor eklemek kendi başına kalite artışı sayılmaz.

### 1.1 Ana denetim alanları

1. **LYRICMIND — şarkı sözü editörlüğü**
   - Kullanıcı niyetine ve verilen hikâye gerçeklerine sadakat.
   - Hikâye ilerlemesi, karakter motivasyonları, neden-sonuç ilişkisi ve iç tutarlılık.
   - Özgünlük, tekrar, klişe ve hazır kalıp tespiti.
   - Doğal dil, dilbilgisi, kelime seçimi, sanatsal anlatım ve duygusal derinlik.
   - Kıtaların işlevi, nakaratın hikâyeye özgü ve akılda kalıcı olması.
   - Söylenebilirliği etkileyen söz kaynaklı sorunların tespiti.
   - Hikâye kalitesi ve özgünlük, ilk aşamada ayrı yeni motorlar olarak değil LYRICMIND'in açık alt ölçütleri olarak değerlendirilir.

2. **MUSIC FIT — sözlerin müzikal uyumu**
   - Seçilen ana Music DNA'nın korunması.
   - BPM/groove bağlamında hece yoğunluğu, vurgu, cümle uzunluğu ve ritmik yerleşim.
   - Vokal akışı, rap/melodik bölüm yoğunluğu, nefes alanları ve nakaratın melodik elverişliliği.
   - İkincil tarzların ana DNA'yı gölgelememesi.
   - Yalnızca Styles ve Lyrics metni mevcutsa gerçek ses, davul performansı, vokal icrası veya miks kalitesi hakkında dinlenmiş gibi kesin hüküm verilmemesi. Bu durumda sonuç, metinden çıkarılabilen beklenen müzikal uyum olarak etiketlenir.

3. **SUNO COMPATIBILITY — çıktı sözleşmesi ve teknik kullanılabilirlik**
   - Styles ve Lyrics çıktılarının ayrı ve doğru biçimde üretilmesi.
   - Suno etiketleri, bölüm işaretleri, dil ve biçim tutarlılığı.
   - Styles karakter sınırı ve teknik prompt sözleşmesi.
   - Modelin iç talimatlarının, açıklama notlarının veya denetim metninin kullanıcıya sunulan Styles/Lyrics içine sızmaması.

### 1.2 Mevcut motorların doğrulanması

Bu belge görev sözleşmesini tanımlar; kaynak kodda bir motorun gerçekten çalıştığını tek başına kanıtlamaz. Her geliştirme öncesinde gerçek çağrı noktaları, promptlar, sonuç şemaları, puan hesaplamaları ve arayüz bağlantıları incelenmelidir. Yalnızca ekranda görünen fakat üretim/denetim akışına bağlı olmayan bir kontrol aktif motor sayılmaz.

Gemini Independent Review, Cultural DNA Fit veya benzeri ek kontrollerin güncel kodda bağımsız çalışan motorlar olup olmadığı ayrıca doğrulanmalıdır. Doğrulanmadan varmış gibi raporlanmamalı; gereksizse yeni motor olarak çoğaltılmamalıdır.

### 1.3 Bağımsız puanlama

- Her denetim alanı kendi ölçütleriyle puanlanır.
- Bir alandaki yüksek puan başka alanın puanını yükseltemez.
- Genel puan, alt puanların açıkça tanımlanmış hesabından türetilir; alt puanların yerine geçmez.
- Her olumsuz bulgu mümkün olduğunca somut satır, ifade, bölüm veya teknik kural ile gerekçelendirilir.
- Puanlar gerçekçi kalibre edilir; sırf kullanıcıyı memnun etmek için şişirilmez.
- Denetim çıktısı üretim metnini kendiliğinden değiştirmez.

### 1.4 Üretim ve düzenleme davranışı

- Düşük kalite puanı şarkı üretimini engellemez, başarılı çıktıyı silmez ve otomatik tam şarkı yeniden yazımını başlatmaz.
- Kullanıcıya sunulan kalite ekranının en altındaki **“Seçili bölümü Gemini ile tekrar yaz”** arayüz alanı kaldırılacaktır.
- Bu arayüz alanının kaldırılması LYRICMIND, MUSIC FIT veya SUNO COMPATIBILITY denetimlerinin kaldırılması anlamına gelmez.
- Kullanıcıya puanlar, somut bulgular ve iyileştirme gerekçeleri gösterilmeye devam edilir.
- Bu kararla yeni bir Gemini çağrısı veya ek üretim aşaması eklenmez. Mevcut tek lyrics üretim çağrısı ve iki çıktı (Styles + Lyrics) sözleşmesi korunur.
- Kod incelemesi, bu arayüzün arkasında başka yerde kullanılan bir düzenleme işlevi olduğunu gösterirse, kullanıcı onayı olmadan bu işlevin backend/API davranışı değiştirilmez; yalnızca istenen görünür bölüm kaldırılır.

## 2. Hakkında ekranı ve sürüm doğruluğu

Hakkında ekranındaki sürüm bilgisi her yeni sürümde doğru olmalı; eski sabit metinler veya elle güncellenmeyi bekleyen kopyalar kullanılmamalıdır.

### 2.1 Tek kaynak ilkesi

- Android uygulama sürümü, Gradle yapılandırmasındaki gerçek `versionName` ve `versionCode` değerlerinden alınır.
- Hakkında ekranı bu değerleri tek kaynaktan görüntüler; ayrı bir sabit sürüm metni tutulmaz.
- Stage numarası build metadata veya kontrollü sürüm tanımından alınır. Kaynakta tanımlı değilse uydurulmaz.
- Uygulama sürümü ile backend sürümü birbirinden ayrı gösterilir.
- Backend sürümü yalnızca bağlı backend'in gerçek health/version yanıtından alınır. Yanıt yoksa “bilinmiyor” veya uygun nötr durum gösterilir; uygulama sürümünden türetilmez.
- Uygulama adı MelodiDNA olarak korunur. İngilizce arayüzde belirlenen ürün yazımı MelodyDNA olabilir; paket kimliği ve uygulama kimliği izinsiz değiştirilmez.

### 2.2 Zorunlu sürüm kontrolleri

Her Stage/Release adayı için otomatik kontrol:
1. Gradle `versionName` beklenen uygulama sürümüyle eşleşmeli.
2. Gradle `versionCode` beklenen kodla eşleşmeli ve önceki yayımlanmış kodla çakışmamalı.
3. Hakkında ekranı sabit eski sürüm metni içermemeli; gerçek sürüm kaynağını kullanmalı.
4. Stage bilgisi varsa build ile eşleşmeli.
5. Backend sürümü ayrı kaynaktan gelmeli; yanlışlıkla Android sürümü olarak gösterilmemeli.
6. Üretilen APK'nın paket kimliği ve sürüm metadatası doğrulanmalı.
7. Uyuşmazlık varsa release kabul edilmemeli ve raporda açıkça belirtilmeli.

## 3. Kalıcı GitHub geliştirme hafızası

GitHub deposu yalnızca kod deposu değil, MelodiDNA'nın karar ve kalite geçmişinin kalıcı kaynağı olarak kullanılmalıdır. Sohbet oturumunun kesilmesi, bağlam kaybı veya yeni bir çalışma oturumu önceki kararları ortadan kaldırmamalıdır.

Her anlamlı geliştirme için:
- Kullanıcı tarafından onaylanan gereksinimler ve değişiklik gerekçesi belgelenir.
- Etkilenen dosyalar, mimari kararlar ve korunması gereken davranışlar kaydedilir.
- Test adları, komutları, sonuçları ve başarısızlıklar raporlanır.
- Stage, uygulama sürümü, versionCode, branch ve commit SHA kaydedilir.
- APK üretildiyse artifact adı, indirme/sona erme bilgisi ve doğrulanmış SHA-256 kaydedilir.
- Render/backend sürümü ve uyumluluk durumu, gerçekten doğrulanmışsa kaydedilir.
- Geri dönüş için son bilinen çalışan commit/ref ve geri alma adımları belirtilir.
- Otomatik test, kaynak incelemesi, APK derlemesi ve gerçek cihaz testi birbirinden ayrı raporlanır. Cihazda denenmeyen bir APK “gerçek cihazda test edildi” olarak sunulamaz.

### 3.1 Kaynak ve dal güvenliği

- Yeni geliştirme başlamadan önce aktif branch, son commit ve kaynak tabanı doğrulanır.
- Eski veya geride kalmış `main` dalı, sırf varsayılan dal olduğu için otomatik olarak kaynak kabul edilmez.
- Önceki Stage'in çalışan özellikleri korunur; yeni değişiklikler mümkün olduğunca ayrı ve izlenebilir commit'lerle yapılır.
- Kullanıcı onayı olmadan Render üretim backend'i, Android applicationId/package ID veya uyumluluk sözleşmesi değiştirilmez.
- Bir sohbet oturumundan sonra devam ederken önce bu kalite standardı, ilgili Stage karar belgeleri ve son commit kayıtları okunur.

## 4. Geliştirme önceliği ve kabul disiplini

Öncelik sırası:
1. Mevcut çalışan mimariyi ve kalite denetleyicilerinin gerçek kod bağlantılarını doğrulamak.
2. LYRICMIND'in hikâye ilerlemesi, nedensellik, özgünlük, doğallık ve sanatsal kalite değerlendirmesini güçlendirmek.
3. MUSIC FIT'in müzikal uyum ölçütlerini gerçekçi ve bağımsız kalibre etmek.
4. SUNO COMPATIBILITY ve iki çıktı sözleşmesini korumak.
5. İstenen gereksiz kalite ekranı alanını kaldırmak; denetim sonuçlarını korumak.
6. Hakkında ekranı ve sürüm metadatasını tek kaynaktan yönetmek ve otomatik doğrulamak.
7. Farklı tema, dil ve Music DNA örnekleriyle canlı kullanıcı değerlendirmesi yapmak.
8. Android derleme, APK metadata ve SHA-256 doğrulamasını tamamlamak.

Bir aşama tamamlandı sayılmadan önce ilgili kod değişikliği, test kanıtı ve belge güncellemesi bulunmalıdır. Sadece yol haritası veya belge yazılması, uygulama özelliğinin tamamlandığı anlamına gelmez.

## 5. Stage teslim kontrol listesi

- [ ] Doğru branch ve başlangıç commit'i doğrulandı.
- [ ] Önceki kalite standardı ve kullanıcı kararları korundu.
- [ ] LYRICMIND, MUSIC FIT ve SUNO COMPATIBILITY gerçek kod akışları incelendi.
- [ ] Bağımsız puanlama ve kanıta dayalı gerekçeler test edildi.
- [ ] Düşük puanın üretimi engellemediği doğrulandı.
- [ ] İstenmeyen “Seçili bölümü Gemini ile tekrar yaz” arayüz alanı kaldırıldı; diğer kalite denetimleri korundu.
- [ ] Tek üretim çağrısı ve Styles + Lyrics iki çıktı sözleşmesi korundu.
- [ ] Hakkında ekranındaki sürüm, versionCode ve Stage bilgileri gerçek build metadatasıyla eşleşti.
- [ ] Backend sürümü uygulama sürümünden ayrı ve doğrulanmış kaynaktan gösterildi.
- [ ] Geriye dönük testler ve ilgili kalite testleri çalıştırıldı.
- [ ] Gradle/Android build sonucu kaydedildi.
- [ ] APK paket kimliği, sürümü ve SHA-256 doğrulandı.
- [ ] Gerçek cihaz testi yapılmadıysa bu açıkça belirtildi.
- [ ] Commit, test raporu ve geri dönüş referansı GitHub'a kaydedildi.

---

**Bu ek, MelodiDNA 8.5 ana kalite standardının kalıcı ve bağlayıcı tamamlayıcısıdır.** Yeni Stage'lerde bu kurallar gözden geçirilmeden kalite standardı tamamlanmış sayılmaz.


## 6. Render backend — single source of truth

- Render Stage252 is the sole approved and protected backend reference for MelodiDNA.
- All future backend development, fixes, deployments, compatibility checks and release validation must use Stage252 as their starting point.
- Preserve Stage252's verified API contract, runtime behavior and production configuration unless the user explicitly approves a scoped backend change.
- Do not restore, preserve, target, package, deploy, or add new dependencies/configuration for superseded backend generations.
- Every backend update must include Stage252-based regression checks and a verified deployment result before it is described as complete.
- Android app version/stage numbers do not change the Render backend reference. App and backend release identities remain separate.
