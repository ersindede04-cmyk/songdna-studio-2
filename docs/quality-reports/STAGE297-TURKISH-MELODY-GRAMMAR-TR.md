# MelodiDNA Stage297 — Türk Müziği Ezgi ve Güfte Uyumu

## Amaç
Türk halk müziği, Türk sanat müziği, Türk arabesk ve fantezi üretimlerinde Gemini'nin hem şarkı sözlerini hem Suno Styles metnini ezgi cümlesi, motif, karar hissi, vokal yayılımı, güfte–beste prozodisi ve türün söz söyleme geleneğine göre biçimlendirmesini sağlamak.

## Katmanlar
- Ortak doğal Türkçe ve anlam önceliği korunur.
- Halk müziği: sözlü anlatım, kıta/motif, soru-cevap, ezgi cümlesi ve karar kapanışı; yöre/diyalekt yalnızca seçilmiş ve doğrulanabilir olduğunda.
- Türk sanat müziği: güfte–beste prozodisi, belirtilen makam/usûl/formu koruma, ölçülü şiirsellik; makam, aruz veya form tahmin edilmez.
- Arabesk: konuşma dilinden yükselen duygusal vokal yayı, anlamlı kelimede melodik açılma, iniş/çözülme; kader/acı klişeleri yığılmaz.
- Fantezi: çağdaş ve akılda kalıcı nakarat ile ölçülü Arabesk duygusu arasında ayrı bir köprü.

## Ezgi arketipleri
Sistem, her gelenek için birden fazla olası cümle/motif arketipi tarif eder; bunları zorunlu şablon yapmaz. Kullanıcının seçtiği makam, usûl, form, bölge, gelenek veya ezgi kalıbı varsa açıkça önceliklidir. Seçim yoksa makam/usûl/form uydurulmaz.

## Koruma sözleşmesi
- Yalnızca Türkçe söz üretiminde ve ilgili birincil Music DNA seçildiğinde etkinleşir.
- Modern Trap/Drill, Pop ve diğer türlere sızmaz; Türkçe olmayan söz üretimini etkilemez.
- Fusion seçimini tahmin ederek yeniden sınıflandırmaz.
- Mevcut Styles içeriği korunur ve yalnızca türüne uygun melodik anlatım yönergesi eklenir; BPM, enstrüman seçimi, aranjman, prodüksiyon, vokal seçimi, kullanıcı kontrolleri ve Styles/Lyrics çıktı sayısı değiştirilmez. Bu aşama Render backend'ine dokunmaz; Stage252 tek onaylı backend referansı olarak kalır.
- Yeni API/Gemini isteği eklemez; mevcut tek Lyrics isteğine ek bağlam sağlar.

## Test kapsamı
Tür yönlendirme, dil izolasyonu, açık makam/usûl/form seçimine sadakat, halk müziğinde ağız uydurmama, Arabesk'te klişe ve dil bozulması önleme, fantezi ayrımı, mevcut Stage288/293 katmanlarının korunması ve beş runtime kopyasının eşitliği.
