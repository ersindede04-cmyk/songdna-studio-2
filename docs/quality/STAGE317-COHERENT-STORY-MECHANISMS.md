# MelodiDNA Stage317 — Tutarlı Hikâye Mekanizmaları

## Amaç
Stage270'in doğal Türkçe, anlamın kafiyeden önce gelmesi ve zorlanmış uyak kullanmama ilkeleri; Stage287'nin kompakt yazım çekirdeği; Stage285'in başarılı tür tarifleri, Stage288'in tek birincil Music DNA rehberi ve Stage315'in hikâye alanı çeşitliliği korunur. Yeni bir yazarlık prompt katmanı eklenmez.

## Üretim sırası
1. Kullanıcının açık hikâye isteği, dili ve seçtiği birincil Music DNA.
2. Mevcut Stage287/288 tek yazım promptu: doğal ifade, tutarlı anlam, türe uygun vokal formu ve şarkıya özgü nakarat.
3. Stage315'in aşk/aşk dışı dönüşümlü yaratıcı alan seçimi ve geçmiş hikâye eksenleri.
4. Stage317'nin kategoriye özgü 12'şer dramatik mekanizma önerisinden bir tanesi. Bu yalnızca olası bir neden-sonuç kıvılcımıdır; zorunlu olay örgüsü, kontrol listesi veya şarkı formülü değildir.
5. Gemini mevcut tek `/api/lyrics` isteğinde insanları, davranışları, sahneleri ve sonuçları kendisi kurar.
6. Mevcut sessiz editoryal kontrol; güçlü dizeler korunur, yalnızca gerçek dil/anlam/tutarlılık sorunları düzeltilir.

## Stage317 değişikliği
- Aşk ve aşk dışı alanlar için 12'şer farklı nedensel durum önerisi eklendi.
- Hikâye geçmişi benzerliğinde mekanizma, olay/ilişki/çatışma/seçim/POV/duygu eksenlerinden daha yüksek ağırlık alır.
- Son seçilmiş mekanizma en fazla 480 karakterlik, kullanılmamış olabilecek bir öneri olarak hafızaya verilir. Gerçek sözlerden çıkarılan doğrulanmış motif hafızası önceliğini korur.
- Mekanizma yalnızca şarkıya doğal biçimde uyuyorsa kullanılır. Kullanıcı isteğini geçersiz kılamaz; nesne/kelime yasağı üretmez; dans türlerinde tam hikâye dayatmaz.

## Korunan sınırlar
- Yeni prompt katmanı: 0.
- Ek Gemini üretim isteği: 0.
- İlk üretimde puan engeli: yok.
- Otomatik tam şarkı yeniden yazımı: yok.
- Styles + Lyrics çıktı sözleşmesi: değişmedi.
- Stage252 backend, API ve Render: değişmedi; deploy yapılmadı.
- Kullanıcıdan yeni şarkı testi istenmez; doğrulama otomatik birim/entegrasyon testleriyle yapılır.

## Doğrulama
Otomatik testler hikâye mekanizması havuzlarını, kategori ayrımını, hafızaya yazılmasını, 480 karakter sınırını, tek hikâye tasarım bölümü bulunduğunu ve beş çalışma zamanı kopyasının eşitliğini kontrol eder. Bu testler prompt bütünlüğünü kanıtlar; Gemini'nin gerçek şarkı kalitesinde artış olduğunu tek başına kanıtlamaz.

## Sürüm
- Stage317 — MelodiDNA 8.5.60, Android versionCode 160.
- Temel: doğrulanmış Stage316 Android kaynak paketi.
- Render: değişmedi / deploy edilmedi.
- Fiziksel cihaz kurulumu: workflow tarafından test edilmez.
