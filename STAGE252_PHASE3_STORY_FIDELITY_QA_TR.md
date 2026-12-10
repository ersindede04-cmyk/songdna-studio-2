# MelodiDNA Stage252 / 8.1.1 — Hikâye Sadakati Faz 3 QA

Tarih: 2026-12-10. Durum: kaynak kodu ve sentetik regresyonlar tamamlandı; SOURCE_ONLY.

## Bulunan boşluk
approvedStoryPlan Lyrics prompt'una ekleniyordu; ancak üretim sonrası LYRICMIND denetimi planı ana olay, karakter/roller, çatışma, dönüm noktası, final ve kronoloji başlıklarında ayrı ayrı doğrulamıyordu.

## Uygulama
- lyrics-coherence-engine.js 1.8-stage252-story-fidelity sürümüne yükseltildi.
- Otomatik plan için altı temel hikâye kontrolü; kullanıcı hikâyesi için açık olay, özel isim, ilişki, olay sırası ve istenen sonuç kontrolleri eklendi.
- Birebir kelime eşleşmesi şartı yok: aynı anlamı taşıyan eylem, diyalog, sonuç, sahne veya metafor kabul edilir.
- JSON kontrol kapsamı zorunlu ve benzersizdir. Alıntıların gerçek Lyrics satırında bulunması doğrulanır. Otomatik planın temel alanları keyfî not_applicable ile atlanamaz.
- Orta/yüksek güvenli sapmalarda tek sınırlı onarım ve ikinci denetim yapılır. Onarım başarısızsa üretim teslim edilmez; döngü ve hikâye belleği ilerlemez.
- Başarı/onarım sonucu üretim bağlamına yazılır ve kullanıcıya gösterilir.
- 5 app.js ve 4 lyrics-coherence-engine.js runtime aynası eşitlendi.

## Testler
- Hedefli regresyonlar: 8/8 PASS.
- JavaScript syntax: 9/9 PASS.
- Runtime mirror bütünlüğü: 9/9 PASS.
- Yeni hikâye sadakati sentetik testi: PASS.
- Gerçek Gemini/Render, APK, fiziksel cihaz ve WebView: NOT TESTED.

## Eski test notu
tests/test-stage241-editorial-gate.js, orijinal kaynakta bulunmayan eski app-level fonksiyonları aradığı için FAIL verdi. Orijinal arşivde de bu ifadelerin bulunmadığı doğrulandı; test değiştirilmedi ve faz regresyon toplamına alınmadı.

## Korunanlar
Stage198 Render, server.js, API/auth, APP_ACCESS_TOKEN, render.yaml, tek GEMINI_API_KEY, applicationId com.songdna.studio, 32-slot döngü, 8-success cooldown ve başarılı teslimat dışındaki memory/cycle yazmama koşulları değişmedi.
