# MelodiDNA Stage288 — Complete Gemini Prompt Synthesis

## Amaç
Stage278–Stage285 arasında oluşturulmuş en güçlü mevcut Gemini Lyrics tariflerini yeni ve tek bir üretim zincirinde, metinlerini kısaltmadan veya yeniden ifade etmeden bir araya getirmek.

## Kaynakların birleştirilme biçimi
Stage288, Stage287'nin prompt çekirdeğini korur ve mevcut Lyrics üretim yolunda çağrılan `buildStage285BestGenreGuidance` fonksiyonunu birleştirici bir fonksiyonla değiştirir. Bu fonksiyon tarihsel prompt üreticilerinin mevcut çıktılarını aynen birleştirir:

1. **Stage279 → Stage278:** Stage278'in ortak insan hikâyesi, anlam, doğallık, seçici editörlük ve tür uyumu çekirdeği; Organic Afro House seçildiğinde Stage278'in tam Afro House özel yazım rehberi. Stage279'un Modern Trap/Drill ve Melodic/Emotional Trap özel katmanları da korunur.
2. **Stage283 → Stage281/282:** Doğal dil, şarkıya özgü nakarat, bölüm işlevi, birincil Music DNA önceliği ve Stage283'ün türlere özel profilleri. Organic Afro House, Melodic/Emotional Trap/Cloud Rap, Modern Trap/Drill, Melodic Rap/Hip-Hop/R&B ve Turkish Pop tarifleri içerilir.
3. **Stage285:** Önceki doğrudan şarkı değerlendirmelerinde seçilmiş en yüksek puanlı tür profilleri aynen korunur: Organic Afro House, Turkish Pop, Emotional Trap/Cloud Rap, Boom Bap/Soul Hip-Hop, Melodic Rap/Hip-Hop/R&B, Melodic Trap ve Modern Trap/Drill.

Bu yapı, aynı tür için birden fazla başarılı sürümün birbirini silmeden aynı Gemini isteğinde bulunmasını sağlar. Tekrarlanan ilkeler kasıtlıdır: kullanıcı talebi doğrultusunda eski komutların metinleri aynen korunmuştur. Bunların ileride kısaltılması ancak kontrollü testlerle hangi cümlenin gereksiz veya çelişkili olduğu gösterilirse yapılmalıdır.

## Korunan ürün ve teknik sınırlar
- Stage287 8.5.31 tabanından Stage288 8.5.32 / Android versionCode 132.
- `applicationId`: `com.songdna.studio`.
- Gradle 8.9, Android SDK 35.
- Styles + Lyrics dışında üçüncü çıktı yok.
- Tek mevcut `/api/lyrics` üretim çağrısı; yeni planner veya ek üretim çağrısı yok.
- Puan kapısı, üretimi engelleme veya otomatik tam şarkı yeniden yazımı eklenmez.
- Birincil Music DNA, BPM, groove, enstrümanlar, aranje, enerji, vokal rolleri, ad-lib seçimleri ve kullanıcı brief'i değiştirilmez.
- Secondary/fusion tags birincil Music DNA'yı değiştiremez.
- LYRICMIND ve mevcut kullanıcı kontrollü düzenleme akışı korunur.
- Stage252 Render, varsayılan dal ve üretim ayarları değiştirilmez; deploy veya merge yapılmaz.

## Doğrulama sınırları
Odak testleri prompt fonksiyonlarının aynen birleştirilmesini, otomatik ve manuel hikâye modlarında birincil DNA'nın korunmasını, HTML yükleme sırasını ve Android kimliğini doğrular. Tarihsel test paketi ayrı raporlanır. APK'nın derlenmesi Gemini'nin daha iyi şarkı yazdığını kanıtlamaz. Gerçek kalite kabulü için aynı brief, dil, BPM, vokal rolleri ve model koşullarıyla Stage270, Stage287 ve Stage288 kör karşılaştırılmalıdır; her tür için bağımsız ilk üretimler puanlanmalıdır.

## CI build
Stage288 Android Debug APK workflow: `.github/workflows/build-stage288.yml`. The build is intentionally based on the verified Stage287 artifact and remains isolated on this draft branch.
