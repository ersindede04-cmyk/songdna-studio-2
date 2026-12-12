# MelodiDNA Stage282 — Doğal Konuşma, Şarkıya Özgü Nakarat ve Bölüm İşlevi
Tarih: 2026-12-13
Temel: Stage281 / 8.5.25 / versionCode 125
Hedef: 8.5.26 / versionCode 126 / com.songdna.studio

## Veri dayanağı
Altı bağımsız ilk üretim örneğinin ilk puanları: Organic Afro House 7.0; Melodic/Emotional Trap 7.2; Modern Trap/Drill 7.5; Emotional Trap/Cloud Rap 6.9; Melodic Rap/Hip-Hop/R&B 7.4; Turkish Pop 7.0. Aynı şarkının düzeltmeleri ve tekrar puanları dışarıda bırakılmıştır. Bu puanlar kontrollü A/B deneyi değildir.

Tekrarlayan kusurlar: doğal konuşmada kullanılmayan kelime-fiil eşleşmeleri; anlamı açıklanamayan metaforlar; başka şarkılara da taşınabilen genel nakaratlar; köprüde yeni bir bakış açısı veya karar oluşmaması.

## Uygulanan Stage282 katmanı
Stage281'in dil, hook ve birincil Music DNA katmanı aynen korunur. Üzerine kısa bir yazarlık kontrolü eklenir:
- Önce düz ve doğal düşünceyi kur; sonra ritim, melodi ve kafiyeye uyarla.
- Kelime birlikteliği, fiil-nesne ilişkisi, ekler, zamir referansı ve konuşma vurgusunu denetle.
- Nakaratın bu şarkıya özgü çelişki, tercih veya sonucu taşımasını zorunlu kıl.
- Kıtaya, pre-chorus'a, nakarata ve köprüye ayrı işlev ver; mood/chant/portrait biçimlerini zorla hikâyeye çevirme.

## Korunanlar
Stage280 B ve Stage281 tarz parmak izleri korunur. Tek üretim çağrısı, Styles + Lyrics çıktısı, birincil DNA, BPM, groove, prodüksiyon, vokal rolleri, kullanıcı seçimleri ve Android paket kimliği değişmez. Planner, ilave API çağrısı, puan kapısı, engelleme, otomatik tam şarkı yeniden yazımı veya üçüncü çıktı eklenmez. Render deploy ve main merge yoktur.

## Kabul ölçütü
Otomatik testler entegrasyonu doğrular; canlı üretim kalitesini tek başına kanıtlamaz. Kalite kabulü için Stage281 ve Stage282 aynı brief, dil, BPM, vokal rolleri ve model ayarlarıyla kör karşılaştırılmalı; yalnızca bağımsız ilk üretimler puanlanmalıdır.
