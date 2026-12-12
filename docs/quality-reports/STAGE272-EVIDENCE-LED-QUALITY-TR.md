# MelodiDNA 8.5.16 — Stage272 Kanıta Dayalı Kalite İyileştirmesi

**Hedef:** Android 8.5.16 / versionCode 116  
**Temel:** Stage270 doğal şarkı yazarlığı + Stage271 dil/nakarat bulguları  
**Geliştirme ilkesi:** Stage270'in güçlü üretim davranışını koru; Stage271'in tekrarlayan kusurlarını daha az ve daha öncelikli müdahaleyle düzelt.

## Gerekçe ve test kanıtı

Altı farklı kategoriyle yapılan kullanıcı söz testlerinde:
- Stage270 genel ortalaması: **7.25/10**.
- Stage271 genel ortalaması: **7.03/10**.
- Stage271 ölçüt ortalamaları: hikâye/tutarlılık 7.30; doğal Türkçe 6.63; karakter/yaşanmışlık 7.20; duygusal etki 7.25; nakarat/özgünlük 6.60; söylenebilirlik/müzik uyumu 7.25.
- Tür bazlı en belirgin düşüş Emotional Trap'te (-1.1); en belirgin artış Melodic Rap/Hip-Hop'ta (+0.7). Bunlar benzer kategori eşleştirmeleridir; kontrollü aynı söz/aynı brief deneyleri değildir.

Bu veriler 8+ kaliteyi garanti etmez. Stage272'nin hedefi, testlerde zayıf çıkan dil ve nakarat alanlarını iyileştirirken Stage270'in daha iyi puan alan yaratıcı/müzikal özelliklerini kaybetmemektir.

## Stage272 teknik değişikliği

Stage271'in ayrı refinement protokolü, daha fazla talimat eklemek yerine kompakt ve kanıta dayalı bir protokolle **değiştirildi**. Stage270 temel katmanı korunur. Yeni refinement şu sırayı uygular:

1. **İyi çalışanı koru:** güçlü satırları, tür kimliğini, duygusal etkiyi, karakteri ve ritmik niyeti gereksiz yere düzleştirme.
2. **Önce anlam:** konuşan kişi, eylem, gönderimler ve bağlam izlenir; sade anlamı belirsiz/çelişkili satır yeniden kurulur.
3. **Doğal dil:** yalnızca dilbilgisi değil, doğal kelime birliktelikleri, kullanım, çekim, söz dizimi ve register denetlenir.
4. **Hikâye ve bölüm işlevi:** anlatısal Verse 2 yeni gelişme getirir; döngüsel/dans/vinyet formlarına zorunlu olay örgüsü dayatılmaz.
5. **Şarkıya özgü nakarat:** tek doğal ve hatırlanabilir ana ifade; genel slogan ve açıklama fazlalığı azaltılır.
6. **Tür uyumlu söylenebilirlik:** birincil Music DNA, BPM, vurgu, nefes ve vokal rolü korunur; sabit hece kalıbı dayatılmaz.
7. **En küçük etkili onarım:** öncelik anlam kopukluğu → doğal olmayan dil → tekrar/jeneriklik → nakarat → söylenebilirliktir. Yalnızca gerekli en küçük bölüm düzeltilir.

## Korunan ürün ve mimari sınırlar

- Stage270 katmanı korunur.
- Mevcut tek /api/lyrics üretim isteği ve validation/retry/audit akışı korunur.
- Yeni planner/API isteği yoktur.
- Puan kapısı yoktur; düşük puanlı üretim engellenmez.
- Otomatik tam şarkı yeniden yazımı yoktur.
- Styles + Lyrics dışında üçüncü çıktı yoktur.
- Birincil Music DNA, BPM/groove, anlatıcı, karakterler, olaylar, dil ve vokal rolleri kullanıcı brief'ine bağlı kalır.
- Android applicationId com.songdna.studio korunur.
- Render'a deploy ve default branch'e merge yapılmaz.

## Test ve kabul

- Stage270/Stage271 temel ve uyumluluk kontrolleri, Stage272 uygulamasından önce çalıştırılır.
- Stage272 odak testi her iki üretim yolunda yeni protokolün kullanıldığını, Stage270'in korunduğunu, endpoint ve runtime aynalarının değişmediğini kontrol eder.
- Gradle 8.9 ile temiz Debug APK derlenir; paket adı, sürüm ve SHA256 doğrulanır.
- Tarihsel test paketi başarısız legacy testleri gizlemeden raporlar.
- CI başarısı teknik bütünlük kanıtıdır; 8.0+ şarkı kalitesi kanıtı değildir.

## Editoryal doğrulama planı

Yeni APK ile aynı altı kategori (Organic Afro House, Melodic Trap, Modern Trap/Drill, Emotional Trap, Melodic Rap/Hip-Hop, Turkish Pop) yeniden test edilir. Mümkün olduğunca Stage270/271'deki brief, konu, tempo ve vokal koşulları eşleştirilir. Her şarkı altı aynı ölçütle puanlanır. Aynı sözün yalnızca Styles değişmiş kopyası bağımsız test sayılmaz. Metin puanı ile ses dinleme değerlendirmesi ayrı tutulur.

**Kabul hedefi:** genel ortalama 8.0+ ve hiçbir türde Stage270'in başarılı seviyesini bozacak kontrolsüz gerileme olmaması. Bu hedef kullanıcı testleriyle doğrulanana kadar Stage272'nin elde edilmiş başarısı olarak sunulmaz.
