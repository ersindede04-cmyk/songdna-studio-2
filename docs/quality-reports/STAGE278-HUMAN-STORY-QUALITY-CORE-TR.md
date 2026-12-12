# MelodiDNA Stage278 — Stage270 Kalite Çekirdeği + Organic Afro House İnsan Hikâyesi Yaklaşımı

Tarih: 2026-12-12  
Çalışma dalı: `stage278-shared-human-story-quality-core`  
Temel dal: `stage277-concise-style-instructions`  
Hedef sürüm: 8.5.22 / versionCode 122  
Android kimliği: `com.songdna.studio`

## 1. Geliştirme kararı

Stage277, Organic Afro House için uzun talimat yığınını kısa bir türe özgü tanımla değiştirmişti. Kullanıcının son üretim örneği bu yaklaşım altında 7.5/10 editoryal değerlendirme aldı. Ancak Stage277'nin Afro House kısa talimatı Stage270'in doğal dil, anlam, hikâye devamlılığı, nakarat ve söylenebilirlik kalite çekirdeğini açıkça içermiyordu.

Stage278'in amacı, bu iki yaklaşımı birleştirmektir:
- Stage270 kalite disiplini korunur.
- Organic Afro House örneğinde görülen gerçek insan durumu, küçük ama anlamlı olay, davranışla karakter kurma ve doğal hikâye akışı benimsenir.
- Gereksiz kural yığını yerine kısa ve anlaşılır yönlendirme kullanılır.
- Afro House'a özgü döngü, nefes alan kısa cümleler, anlamlı tekrar ve isteğe bağlı çağrı-cevap yalnızca bu müzik kimliğine uygulanır.

## 2. Bu aşamanın kapsamı

**Bu ilk aşamada yalnızca Organic Afro House çalışma zamanı yönlendirmesi değiştirilir.**

Modern Trap/Drill, Melodic Trap, Emotional Trap, Melodic Rap/Hip-Hop/R&B ve diğer profiller bu aşamada değiştirilmez. Modern Trap/Drill, Afro House birleşik yaklaşımı test edildikten sonra sıradaki profil olarak ele alınacaktır. Her profil ayrı ayrı uygulanıp değerlendirilir.

## 3. Stage270 kalite çekirdeğinin korunan ilkeleri

- Her satırın doğal dilde açık ve savunulabilir bir anlamı olması.
- Dilbilgisi, doğal kelime birliktelikleri ve doğru referanslar.
- Anlamın kafiyeden önce gelmesi; kafiye için anlamın bozulmaması.
- Karakter, eylem, ilişki, zaman ve nesne devamlılığı.
- Kıtalar ve bölümler arasında işlevsel ilerleme.
- Şarkıya özgü, doğal ve hatırlanabilir nakarat fikri.
- Vokal rolü, nefes, vurgu, cümle uzunluğu ve söylenebilirlik.
- Metaforların yalnızca anlamı veya duyguyu güçlendirdiğinde kullanılması.
- En küçük gerekli editoryal düzeltme; tüm şarkıyı otomatik yeniden yazmama.

## 4. Organic Afro House'tan aktarılan yaratıcı yaklaşım

- Önce insanın yaşayabileceği gerçek bir durum ve duygusal anlam kur.
- Küçük, somut ve karakteri açığa çıkaran davranışlardan yararlan.
- Her nesne, mekân veya olay bu şarkının kendi hikâyesine hizmet etsin.
- Yapay dramatik olay, rastgele dekor ve hazır klişe imgeler ekleme.
- Hikâyeyi zorunlu bir olay örgüsüne hapsetme; doğal bir an veya döngüsel sahne de yeterli olabilir.
- Tekrarı boş dolgu olarak değil, anlam, enerji veya karşılık geliştirdiğinde kullan.

## 5. Değişmeyecek teknik sınırlar

- Music DNA, BPM, groove, enstrüman, bas, synth, perküsyon, düzenleme, enerji, vokal rolleri, ad-lib ve kullanıcının seçimleri değiştirilmez.
- Değişiklik yalnızca söz üretim talimatıdır.
- Tek mevcut lyrics API çağrısı korunur.
- Suno Styles + Lyrics olmak üzere iki çıktı korunur.
- Yeni planlayıcı/API çağrısı, puan kapısı, otomatik tam şarkı yeniden yazımı veya üçüncü çıktı eklenmez.
- Render deploy, varsayılan dala merge ve release imzalama yapılmaz.

## 6. Doğrulama ve kalite iddiası

Odaklı Stage278 testleri; Afro House'un hem Stage270 kalite çekirdeğini hem kısa insan hikâyesi yaklaşımını aldığını, diğer profillerin bu aşamada değişmediğini, iki gerçek lyrics üretim yolunun aynı helper'ı kullandığını ve Android uygulama kaynak kopyalarının eşit kaldığını doğrular.

Kod testleri ve başarılı APK derlemesi, Gemini'nin ürettiği şarkı kalitesinin arttığını kanıtlamaz. Stage278 APK'sı kurulduktan sonra Organic Afro House'ta aynı veya eşleştirilmiş brieflerle gerçek üretim örnekleri alınmalı; aynı kör editoryal ölçütlerle karşılaştırılmalıdır. Önceki 7.5/10 örneği umut verici referanstır, kontrollü karşılaştırma değildir.

Stage278 doğrulaması tamamlandıktan sonra, kullanıcı testlerinin sonucuna göre Modern Trap/Drill için aynı ortak kalite çekirdeği ve türe özgü kısa yazarlık tanımı ayrı bir sonraki aşamada hazırlanacaktır.
