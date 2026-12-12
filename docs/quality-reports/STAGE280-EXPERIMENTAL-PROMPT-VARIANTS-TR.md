# Stage280 — Gerçek Kodda Kullanılan Deney Komutları

Durum: Android test sürümüne uygulanmıştır; gerçek Gemini şarkı kalitesi henüz ölçülmemiştir.  
Kaynak: Stage279 verified source artifact, run `49014995094`.  
Sürüm: MelodiDNA 8.5.24 · Android versionCode 124.

## 1. Koruma ilkesi

- Stage279'un başarılı profillerdeki komutları değiştirilmez.
- Organic Afro House'un Stage278/270 birleşimi aynen korunur.
- Melodic Trap, Emotional Trap, Melodic Rap/Hip-Hop/R&B ve Turkish Pop Stage279 davranışını aynen sürdürür.
- Secondary style tag birincil Music DNA'nın yerine geçemez.
- Tek lyrics isteği, Styles + Lyrics çıktısı, mevcut doğrulama akışı ve Android package ID korunur.
- Ek API çağrısı, puan kapısı, otomatik tam şarkı yeniden yazımı veya üçüncü çıktı eklenmez.

## 2. Modern Trap / Drill için A/B/C

Yalnızca birincil Music DNA'sı Modern Trap, Drill veya Dark Trap olan üretimlerde Stage280 deney seçicisi çalışır.

### A — Stage279 kontrolü
Önceki Stage279 Modern Trap/Drill komutu olduğu gibi çağrılır. Bu varyant karşılaştırma kontrolüdür.

### B — Konuşma sesi ve kadans yöntemi
Android sürümünde varsayılan deney budur. Önce anlatıcının gerçek düşüncesi doğal konuşma cümlesi olarak kurulur; sonra cümle uzunluğu, vurgu, duraklama ve nefes üzerinden ritmik satırlara dönüştürülür. Her satırın punchline olması veya son kafiyeye zorlanması istenmez. Hook, genel bir zafer/acı/sadakat sloganı değil, anlatıcıya ve brief'e özgü kısa bir ifade olur. Stage279'un eski Modern Trap/Drill ek katmanı bu varyantta üstüne yığılmaz; ortak Stage270 kalite çekirdeğiyle değiştirilir.

### C — Baskı ve seçim yöntemi
Alternatif test varyantıdır. Brief uygunsa temel baskı/çelişki/karar, gözlem ve sonuç üzerinden geliştirilir. Bu bir zorunlu olay örgüsü değildir. Nakarat, anlatıcının neyi kaybetme veya seçme riski taşıdığını kısa ve açık biçimde taşır. Punchline ve agresif ton anlamın yerine geçmez.

## 3. Neden yalnızca Modern Trap / Drill?

Geçmişte 5.8–6.4 aralığında kaydedilmiş Modern Trap/Drill örnekleri zayıf sonuçlara işaret ediyor. Diğer bazı profillerde 7+ başarılı örnekler bulunduğundan, kanıt olmadan onlara dokunulmuyor. Afro House'ta Stage277/278 yaklaşımı da korunuyor.

## 4. Testlerin neyi kanıtladığı

Stage280 odak testleri:
- A kontrolünün Stage279 komutunu aynen çağırdığını,
- B'nin eski Modern Trap/Drill ek katmanını üst üste bindirmeden değiştirdiğini,
- C'nin ayrı bir yöntem olduğunu,
- secondary style'ın deneyi yanlışlıkla tetiklemediğini,
- diğer Music DNA profillerinin Stage279 yönlendirmesini koruduğunu,
- iki üretim yolunun aynı Stage280 seçicisini kullandığını,
- beş app.js aynası ve HTML/Gradle sürüm kimliklerinin eşleştiğini

doğrular.

Bu testler Gemini'nin daha iyi şarkı sözü yazdığını kanıtlamaz. Bunun için aynı brief, dil, BPM, vokal rolleri ve model ayarlarıyla A/B/C gerçek üretimleri ve kör editoryal puanlama gerekir.

## 5. Sürüm ve uyumluluk

- Version: 8.5.24
- Android versionCode: 124
- Application ID: `com.songdna.studio`
- Gradle: 8.9
- Build: Debug APK
