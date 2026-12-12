# MelodiDNA Stage281 — Doğal Türkçe, Özgün Nakarat ve Music DNA Tutarlılığı

Tarih: 2026-12-12  
Temel kaynak: Stage280, commit 2118d96e946eb1fedd24acfd5f471aab5c5597fe  
Hedef: 8.5.25 · Android versionCode 125 · com.songdna.studio

## Kanıt tabanı

Son altı ilk/orijinal kullanıcı üretiminin editoryal puanları:

| Music DNA | Puan |
|---|---:|
| Organic Afro House | 7.0 |
| Melodic / Emotional Trap | 7.2 |
| Modern Trap / Drill | 7.5 |
| Emotional Trap / Cloud Rap | 6.9 |
| Melodic Rap / Hip-Hop / R&B | 7.4 |
| Turkish Pop | 7.0 |

Ortalama 7.17/10. Aynı şarkıların düzeltmeleri ve ikinci puanları dahil edilmemiştir. Bunlar farklı brieflerden gelen tekil örneklerdir; kontrollü sürüm testi veya kalıcı tür ortalaması değildir.

Stage276'nın altı farklı örneği 6.73/10 ortalamaya sahipti. Orada Organic Afro House 6.4, Modern Trap/Drill 6.2, Melodic Rap/Hip-Hop/R&B 6.3, Turkish Pop 7.4 ve Emotional Trap 7.0 idi. Bu iki veri grubu eşleştirilmiş değildir.

Ortak bulgular: doğal olmayan kelime birliktelikleri, kafiye için bozulan cümleler, birbirine bağlanmayan metaforlar, başka şarkılara da taşınabilecek nakarat sloganları, bölümler arasında tekrarlanan duygu ve ikincil tarzların ana Music DNA'yı gölgeleme riski.

## Stage281 değişiklikleri

1. **Doğal Türkçe:** Ek hâlleri, iyelik, zaman, özne/referans, fiil-nesne birlikteliği ve deyimsel kelime birliktelikleri kontrol edilir. Her satır gerçek bir Türkçe konuşurun doğal biçimde söyleyebileceği şekilde kurulmalıdır. Diğer dillerde Türkçe söz dizimi dayatılmaz.
2. **Özgün nakarat:** Tek bir şarkıya özgü duygusal/anlatısal düşünce bulunur. Nakarat tek başına anlaşılır olmalı; başka şarkılara aynen taşınabiliyorsa somutlaştırılmalıdır. Genel slogan, soyut hayat dersi ve yarışan hook'lar azaltılır. Tekrarın anlamı geliştirmesi gerekir; sabit nakarat uzunluğu zorlanmaz.
3. **Tarz tutarlılığı:** Birincil Music DNA belirleyicidir; ikincil etiketler ana tarzı değiştiremez. Afro House, Modern Trap/Drill, Melodic/Emotional Trap/Cloud Rap, Melodic Rap/Hip-Hop/R&B, Turkish Pop, Turkish Classical, geleneksel/Anadolu folk, Arabesk/Fantezi, elektronik dans ve Rock için ayrı söz/vokal parmak izleri uygulanır. Diğer profiller kendi seçili groove ve vokal biçimini korur.

## Korunanlar

Stage280 Modern Trap/Drill konuşma kadansı ve Stage278 Organic Afro House/Stage270 kalite çekirdeği korunur. BPM, groove, enstrüman, bas, perküsyon, synth, enerji, düzenleme, vokal rolleri, kullanıcı seçimi ve Styles yönlendirmesi değişmez. İki üretim yolu aynı Stage281 yardımcısını kullanır. Styles + Lyrics sözleşmesi korunur. Yeni planner/API isteği, puan kapısı, üretimi engelleme, otomatik tam şarkı yeniden yazımı veya üçüncü çıktı eklenmez.

## Doğrulama sınırı

Odaklı testler prompt yönlendirmesini, dil seçimini, hook ölçütlerini, birincil DNA korumasını, iki üretim rotasını, kaynak aynalarını ve Android sürüm kimliğini doğrular. Bu testler canlı Gemini söz kalitesinin arttığını kanıtlamaz. Kalite kabulü için Stage280/281 aynı brief, dil, BPM, vokal rolleri ve model ayarlarıyla üretilmeli; varyantlar gizlenerek doğal dil, nakarat, hikâye ve Music DNA uyumu ayrı puanlanmalıdır.

Stage281 ayrı dalda geliştirilir; default branch'e merge edilmez. Render deploy veya backend yapılandırma değişikliği yapılmaz. Debug APK, gerçek cihaz testi veya imzalı release değildir.
