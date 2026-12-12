# MelodiDNA Stage270 — Doğal Şarkı Yazarlığı ve Bölüm Zanaatı

## Neden bu aşama?
Stage269 A'nın altı şarkılık metin değerlendirmesinde ortalama 6,18/10 elde edildi. Öne çıkan sorunlar doğal Türkçe, anlamsal açıklık, ikinci kıtanın ilerlememesi, Bridge'in tekrar etmesi, genel nakaratlar ve şarkı kimliğiyle uyuşmayan başlıklardı. Bu sonuçlar metin temelli editoryal gözlemlerdir; tek başına model/sürüm etkisini kanıtlamaz.

## Stage270 uygulama katmanı
Stage269 ve Stage269 A katmanları korunarak tek mevcut lyrics isteğine aşağıdaki editoryal kontroller eklendi:

1. **Doğal cümle önce:** Her satırın sade dilde anlamı, özne-eylem-nesne ilişkisi ve gönderimleri anlaşılır olmalı.
2. **Dilbilgisi ve kelime birlikteliği:** Yanlış ek, yapay tamlama, doğal olmayan söz dizimi ve yalnızca kafiye için seçilmiş kelimeler elenmeli.
3. **Anlamdan müziğe:** Önce düşünce, sonra ritim/vurgu/nefes, en son isteğe bağlı kafiye.
4. **Neden-sonuç ve gönderim izi:** Kişiler, ilişkiler, nesneler, zaman ve eylemler arasında gerekçesiz kopuş olmamalı.
5. **Bölüm ilerlemesi:** İkinci kıta yeni bilgi/eylem/sonuç/bakış açısı eklemeli; Bridge ayrı bir işlev taşımalı. Vinyet ve dans formlarına zorunlu olay örgüsü dayatılmaz.
6. **Nakarat çıpası:** Tek, doğal, kolay anlaşılır ve o şarkıya ait ana ifade çevresinde kurulmalı; slogan kalabalığı ve açıklama fazlalığı azaltılmalı.
7. **Başlık kimliği:** Başlık şarkının gerçek fikrinden çıkmalı; rastgele, çocukça veya yanlış temsil eden isimlerden kaçınılmalı.
8. **Ses ve düet mantığı:** Çoklu vokallerin anlatıdaki rolleri anlaşılır olmalı; istenen vokal düzeni korunmalı.
9. **Söylenebilirlik:** BPM/groove, doğal vurgu, hece yoğunluğu ve nefes birlikte gözetilmeli; diller arasında sabit hece kalıbı dayatılmaz.
10. **Seçici son kontrol:** En küçük zayıf bölüm onarılır; çalışan satırlar korunur.

## Korunan mimari ve ürün sözleşmesi
- Mevcut `/api/lyrics` üretim yolu korunur; yeni planner veya API çağrısı eklenmez.
- Mevcut doğrulama, retry ve audit akışı değiştirilmez.
- Yeni puan kapısı veya yeni otomatik tam şarkı yeniden yazımı eklenmez.
- Kullanıcı brief'i, seçilen dil, karakterler, olaylar, bakış açısı, dışlamalar, ana Music DNA, BPM/groove ve vokal rolleri korunur.
- Styles + Lyrics dışında üçüncü çıktı eklenmez.
- Android `applicationId` `com.songdna.studio` olarak kalır.
- Render ve ana dal değiştirilmez.

## Sürüm ve doğrulama
- MelodiDNA 8.5.14 · Stage270 · Build 114.
- Gradle 8.9 ile Debug APK derlenir.
- Stage270 odak testi ve Stage269 A/269/268/267 uyumluluk testleri çalıştırılır.
- Beş JavaScript runtime aynası karşılaştırılır.
- APK içindeki paket adı, versionCode ve versionName doğrulanır; APK ve kaynak ZIP için SHA256 üretilir.
- Tarihsel test paketi eski başarısız testleri de raporlar; başarısızlıklar gizlenmez.

## Kalite kabul notu
CI ve APK başarısı teknik bütünlük kanıtıdır, şarkı kalitesinin kanıtı değildir. Stage270'in gerçek yazarlık başarısı aynı altı brief, aynı Music DNA ve aynı üretim koşullarıyla eşleştirilmiş/kör editoryal test yapıldıktan sonra değerlendirilecektir. Metin değerlendirmesi ses performansını kanıtlamaz; Suno çıktısı ayrıca dinlenmelidir.
