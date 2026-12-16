# MelodiDNA Stage318 — Birleşik Hikâye Döngüsü ve Sade Yazarlık Modeli

## Amaç
Stage270'in doğal dil, açık anlam ve kafiyeden önce anlam ilkelerini; Stage287'nin tek ve kompakt Lyrics zarfını; Stage288'in tek birincil Music DNA yazım rehberini; Stage315/317'nin aşk/aşk dışı alan ve nedensel mekanizma mimarisini tek bir üretim akışında birleştirmek.

## Üretim modeli
1. Kullanıcının açık hikâye isteği, seçtiği dil ve birincil Music DNA her zaman önceliklidir.
2. Otomatik üretimde mevcut aşk/aşk dışı tema döngüsü ve 32+32 alan kütüphanesi korunur.
3. Hikâye seçimi üç ek yaratıcı ekseni dengeler: anlatım biçimi, duygusal kayıt ve dramatik hareket. Her eksende 12 seçenek bulunur.
4. Bu üç eksen son beş başarılı seçilmiş yön içinde mümkün olduğunca tekrar etmez. Bu bir çeşitlilik filtresidir; Gemini'ye zorunlu olay örgüsü dayatmaz.
5. Gemini, seçilen ipuçlarından yalnızca şarkıya doğal gelenleri kullanır; karakterleri, davranışları, sahneleri ve sonuçları kendisi kurar.
6. Son üç seçilmiş hikâye yönünden en fazla 480 karakterlik kısa bir anti-tekrar notu verilir. Bu kayıtların sözlerde gerçekten kullanıldığı varsayılmaz; doğrulanmış sözlerden çıkarılan hafıza daha önceliklidir.
7. Stage270 doğal dil ve anlam denetimi, mevcut tek hikâye tasarım bölümü ve sessiz editoryal kontrol içinde uygulanır.

## Çeşitlilik eksenleri
- **Anlatım biçimi:** olay sahnesi, karakter portresi, ahlaki ikilem, keşif/tersine dönüş, yolculuk, diyalog, topluluk anlatısı, mizah, ortak başarı, şiirsel kesit, kararın sonucu ve gözlemci anlatımı.
- **Duygusal kayıt:** merak, neşe, oyunbazlık, şefkat, gurur, cesaret, dayanışma, hayret, öfke/adalet, hüzün, buruk mizah ve iç huzur.
- **Dramatik hareket:** fark ediş, tersine dönüş, karar, yeni ilişki koşulları, sorumluluk paylaşımı, engeli aşma, telafi, başarının bedeli, beklenmedik çözüm, fikir değiştirme, anın büyümesi ve açık uçlu seçim.

## Yazarlık ilkeleri
- Nesneler yasaklanmaz; yalnızca hikâyeye hizmet etmeyen dekoratif nesne envanteri önlenir.
- Her şarkıya olay örgüsü dayatılmaz. Vinyet, portre ve dans odaklı şarkılar kendi biçiminde gelişebilir.
- Melankoli, sessizlik, pişmanlık, mesafe, ayrılık ve kabulleniş otomatik varsayılan sonuçlar değildir.
- Doğal Türkçe, anlaşılır anlam, karakter davranışı ve şarkıya özgü nakarat korunur; zorunlu kafiye yoktur.
- Seçilen ana tür, dil, BPM, vokal rolleri ve kullanıcı prodüksiyon tercihleri değiştirilmez.

## Gemini komut mimarisi
Yeni prompt katmanı eklenmez. Story loop ipuçları mevcut tek `STORY EDITORIAL DESIGN` bölümüne yerleşir. Stage287 tek Lyrics zarfı ve mevcut `/api/lyrics` isteği korunur. Ek planlayıcı çağrısı, ek Gemini denemesi, puan engeli veya otomatik tam şarkı yeniden yazımı yoktur.

## Sınırlar ve doğrulama
Otomatik testler seçenek havuzlarını, beş üretimlik tekrar önleme davranışını, son üç yönün kısa hafızasını, kullanıcı brief önceliğini, tek hikâye bölümü ve tek Lyrics çağrısını doğrular. Bunlar sistem davranışını doğrular; gerçek Gemini çıktılarında kalite artışını tek başına kanıtlamaz.

## Sürüm
- Stage318 — MelodiDNA 8.5.61, Android versionCode 161.
- Stage317 tabanından istemci tarafı değişiklik.
- Stage252 backend, API ve Render değişmedi; deploy yapılmadı.
- Fiziksel cihaz kurulumu bu aşamada doğrulanmış sayılmaz.
