# MelodiDNA — Mevcut Kalite Baz Çizgisi ve Geliştirme Açıkları
Tarih: 2026-12-12
Temel kaynak dalı: stage275-evidence-led-lyric-craft
Yeni çalışma dalı: stage276-quality-baseline-and-lyric-fit
Uygulama kimliği: com.songdna.studio

## 1. Amaç ve ölçüm disiplini
Bu belge Stage270–275 döneminde eldeki gerçek şarkı değerlendirmelerini ve teknik doğrulama kayıtlarını tek yerde toplar. Farklı brief ve örnek kümelerinden gelen ortalamalar kontrollü sürüm karşılaştırması değildir. Tek bir örnekten tür geneli sonucu çıkarılmaz. Kod testleri, gerçek şarkı kalitesinin kanıtı değildir. Ses dosyası dinlenmeden vokal performansı veya miks kalitesi puanlanmaz.

## 2. Sürüm bazında mevcut şarkı puanları
| Sürüm | Puan | Örnek kapsamı | Yorum |
|---|---:|---|---|
| Stage270 | 7.25/10 | Altı şarkılık değerlendirme | Önceki geliştirme baz çizgisi |
| Stage271 | 7.03/10 | Altı şarkılık değerlendirme | Stage270 ile aynı kontrollü eşleştirilmiş set olduğu doğrulanmadı |
| Stage272 | 7.18/10 | Altı şarkılık değerlendirme | Stage271 ile doğrudan kalite farkı iddiası kurulamaz |
| Stage273 | Puan yok | Ayrı, güvenilir şarkı puanlama seti bulunmuyor | Kod/odak testleri, lyric rating değildir |
| Stage274 | 7.04/10 | Kullanıcının sunduğu yedi farklı şarkı; toplam 49.3/7 | Tanımlayıcı editoryal değerlendirme, kontrollü sürüm testi değil |
| Stage275 | Puan yok | Gerçek şarkı değerlendirmesi henüz yapılmadı | Odaklı teknik testler ve Debug APK başarılı; kalite artışı kanıtlanmış değil |

Stage270, Stage271, Stage272 ve Stage274 örnek kümeleri aynı brieflerle üretilmiş eşleştirilmiş kör test değildir. Bu nedenle puanlar yalnızca kendi örnek gruplarının tanımlayıcı ortalamalarıdır.

## 3. Stage272 bağımsız kalite boyutları
Altı şarkılık değerlendirme ortalamaları:
| Boyut | Ortalama |
|---|---:|
| Hikâye | 7.48 |
| Söylenebilirlik / müzik uyumu | 7.47 |
| Duygusal inandırıcılık | 7.33 |
| Karakter / yaşanmış ayrıntı | 7.30 |
| Doğal Türkçe | 6.67 |
| Nakarat / özgünlük | 6.67 |

En düşük iki boyut doğal Türkçe ve nakarat/özgünlüktür. Bu iki alan birinci geliştirme önceliğidir. Ortalamalar birbirini telafi etmek için kullanılmamalıdır.

## 4. Stage274 yedi şarkılık değerlendirme
| Şarkı | Müzik alanı | Puan | Başlıca gözlem |
|---|---|---:|---|
| Sessiz Miras | Organic Afro House | 6.5 | Uzun dizeler, belirsiz ifadeler, genel nakarat, tekrarın zayıf anlam gelişimi |
| İlk Kahve (tanımlayıcı ad) | Melodic Trap / Emotional Trap | 7.2 | Türkçe doğallığı, POV ve nesne sahipliği devamlılığı |
| Dostluk (tanımlayıcı ad) | Modern Trap / Drill | 6.2 | Yapay kelime birliktelikleri, slogan dili, özgün olay/karakter eksikliği |
| Sessiz Adımlar | Emotional Trap / Melodic Rap / Cloud Rap | 7.7 | Bazı klişe imgeler, belirsiz duygusal geçişler |
| Ustalık (tanımlayıcı ad) | Melodic Rap / Hip-Hop / R&B | 6.4 | Karakterin mesleğe indirgenmesi, soyut sloganlar, doğal olmayan Türkçe |
| Yeniden Keşfetmek (tanımlayıcı ad) | Boom Bap / Soul Hip-Hop | 7.5 | Bazı belirsiz satırlar ve anlatım tekrarları |
| Zirvenin Gölgesi | Turkish Pop / Slow 4/4 / Turkish Folk Groove | 7.8 | Soyut imgeler, uzun satırlar, köprüde referans belirsizliği |

Toplam: 49.3/7 = 7.042857..., raporlanan ortalama 7.04/10.
Not: Bu grupta her müzik alanından tek örnek vardır. Bu puanlar tür ortalaması değildir.

Ayrı önceki örneklerde Melodic Trap 7.9 ve Organic Afro House 8.5 değerlendirmeleri de kaydedilmişti. Bunlar Stage274 yedi örnek setine dahil değildir ve örnek sayısı tür geneli çıkarımı için yetersizdir.

## 5. Geçerli tür bazlı kanıt sınırları
- Modern Trap / Drill: Stage274'te Dostluk örneği 6.2; tek örnek, tür geneli puanı değil.
- Melodic Rap / Hip-Hop: Ustalık örneği 6.4; tek örnek, tür geneli puanı değil.
- Organic Afro House: Sessiz Miras örneği 6.5; tek örnek, tür geneli puanı değil.
- Melodic Trap: İlk Kahve 7.2; ayrı önceki örnek 7.9. Aynı brief veya aynı test koşulu olduğu doğrulanmadı.
- Emotional Trap: Sessiz Adımlar 7.7; tek örnek.
- Turkish Pop: Zirvenin Gölgesi 7.8; tek örnek.
Önceki konuşmada hatalı/kanıtsız şekilde sunulan Stage270/271/272 tür bazlı tablolar geçerli veri kabul edilmemelidir; bu rapora alınmamıştır.

## 6. Tespit edilen geliştirme açıkları
1. Türkçe doğallığı: deyim, kelime birlikteliği, fiil seçimi, ek, söz dizimi, konuşma dili ve doğal vurgu.
2. Türkçe prozodi: hece yoğunluğu, vurgu, durak, nefes ve melodik cümleye uyum.
3. Nakarat özgünlüğü: şarkıya özel ana düşünce, başlık-nakarat bağı, ezberlenebilir ama klişe olmayan hook.
4. Anlam açıklığı: özne, eylem, nesne, zamir ve referansların netliği; şiirsellik adına belirsizlik üretmeme.
5. Hikâye nedenselliği: olay, tepki, karar ve sonuç; karakterin meslek/etiket/slogana indirgenmemesi.
6. Bölüm işlevi: Verse 2'nin yeni bilgi, eylem, sonuç veya bakış açısı getirmesi; Bridge'in gerçek değişim sağlaması.
7. Kafiye disiplini: kafiye anlamı, grameri veya doğal vurguyu bozmamalı.
8. Türüne uygun söz yoğunluğu: prodüksiyon/DNA tarifini değiştirmeden, mevcut müziğe uygun cümle uzunluğu, tekrar ve vokal yaklaşımı.
9. Melodic Rap: rap verse ile melodik hook arasında belirgin ama doğal geçiş; flow çeşitliliği.
10. Organic Afro House: kısa/uzun vokal cümlesini parçanın ihtiyacına göre seçme; anlamlı tekrar ve call-response; uzun şiirsel kıtaları otomatik dayatmama.
11. Modern Trap / Drill: klişe slogan ve yapay sertlik yerine özgün anlatıcı; ritmik vurgu ve flow; Chicago/UK/Brooklyn gibi alt tür farklarını yalnızca kullanıcı DNA'sı seçtiğinde gözetme.
12. Düet sürekliliği: anlatıcı, ses rolü, olay, zamir ve nesne sahipliği.
13. Tema çeşitliliği: tekrar eden mekân/nesne/motif ve aynı hikâye sonucunu farklı kelimelerle üretme riskini ölçme.
14. Çok dilli genelleme: Türkçe özel kontrollerini diğer dillere körlemesine uygulamadan, her dil için doğal dil ve prozodi profili kullanma.

## 7. Değişmeyecek ürün sınırları
- Mevcut Music DNA ve prodüksiyon yapısı korunur; bu çalışma prodüksiyon reçetelerini yeniden yazma projesi değildir.
- Geliştirilecek katman, mevcut prodüksiyona uygun şarkı sözü yazımı ve dilsel uyarlamadır.
- Birincil Music DNA, BPM, enerji, vokal rolleri ve kullanıcı brief'i korunur.
- İki çıktı: Suno Styles ve Lyrics. Üçüncü çıktı eklenmez.
- Mevcut tek /api/lyrics isteği korunur; ek planlayıcı veya ekstra üretim API çağrısı eklenmez.
- İlk şarkı üretimi puan nedeniyle engellenmez.
- Otomatik tam şarkı yeniden yazımı yapılmaz; seçici ve en küçük etkili düzeltme yaklaşımı korunur.
- Render deploy ve main dalına merge bu çalışma kapsamında otomatik yapılmaz.

## 8. Aksiyon planı
### Stage276 — Kalite baz çizgisi ve ortak dil/şarkı yazarlığı
- Bu raporu ve mevcut puanları sabitle.
- Doğal Türkçe, anlam açıklığı, prozodi, kafiye, hook ve bölüm işlevleri için ayrı testler yaz.
- Stage275'in mevcut testlerini ve Android kimliğini koru.
- Prodüksiyon promptlarını değiştirmeden yalnızca söz üretim katmanına dokun.

### Stage277 — Türlere özgü söz uyarlama profilleri
- Melodic Rap: rap/melodi bölüm ayrımı, flow ve hook.
- Organic Afro House: vokal yoğunluğu, anlamlı tekrar, call-response ve groove'a uygun söz.
- Modern Trap/Drill: özgün anlatıcı, ritmik vurgu, flow ve klişe önleme.
- Mevcut prodüksiyon DNA profilleriyle çakışma olmadığını doğrula.

### Stage278 — Tema ve hikâye çeşitliliği
- En az 20 otomatik konu üretimi.
- Ana tema, hikâye benzerliği, karakter, mekân/nesne motifi ve duygusal sonuç çeşitliliği raporu.
- Geniş bir temanın tekrarını yasaklama; aynı hikâyenin tekrarını tespit et.

### Stage279 — Eşleştirilmiş kör kalite deneyi
- Aynı yaratıcı brief, dil, BPM, vokal rolü ve tür koşullarını sürümler arasında sabitle.
- En az altı müzik ailesinde aynı briefleri kullan.
- Hikâye, doğal dil, karakter, özgünlük, nakarat, flow/prozodi ve tür uyumunu ayrı puanla.
- Her ana boyutta 8.0+ hedefle; düşük boyutu ortalamayla gizleme.
- Gerçek ses kaydı olmadan ses/miks performansı iddiası yapma.

## 9. Araştırma kaynakları
- Ben Duinker, “Segmentation, Phrasing, and Meter in Hip-Hop Music”, Music Theory Spectrum (2021): https://academic.oup.com/mts/article-abstract/43/2/221/6356178
- Mitchell Ohriner, “Five Features of Flow in the Genre and the Artist”, Oxford Academic (2019): https://academic.oup.com/book/37383/chapter-abstract/331380079
- Ben Duinker, “Good things come in threes: triplet flow in recent hip-hop music”, Cambridge University Press (2019): https://www.cambridge.org/core/journals/popular-music/article/abs/good-things-come-in-threes-triplet-flow-in-recent-hiphop-music/99BC46987A0BF369A0A3CCFC54F1CDBB
- Kyle Adams, “On the Metrical Techniques of Flow in Rap Music”, Music Theory Online (2009): https://mtosmt.org/issues/mto.09.15.5/mto.09.15.5.adams.php
- Resident Advisor, Afro House tarih ve kültürel bağlam araştırması: https://ra.co/features/
- Bu kaynaklar tür ve yazarlık prensiplerini destekler; MelodiDNA puanlarının kaynağı değildir.

## 10. Stage275 teknik doğrulama kaydı
- Stage275 branch: stage275-evidence-led-lyric-craft
- PR #19: https://github.com/ersindede04-cmyk/songdna-studio-2/pull/19 (open, draft, not merged)
- Commit: 78fe3862b9830293d089c854dee0c80c30855978
- Version: 8.5.19 / versionCode 119 / package com.songdna.studio
- Workflow run: 48999832901; focused Stage270–275 checks passed; Gradle 8.9 Debug APK build and package verification passed.
- Historical suite: 228 tests were counted; workflow records it with '|| true', so this is not a claim that all historical tests passed.
- Artifact ID: 16627546547; uploaded artifact ZIP digest: c8c4ebdd86bdacc05b8664d5a9765ec6b065f9416e0bbb91fa65b8263033b44b. This is the artifact ZIP digest, not the APK SHA256.
- Debug APK only; no release signing, no real-device test, no Render deployment, no merge to main.
