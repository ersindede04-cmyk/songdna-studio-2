# MelodiDNA Stage269 A — Anlamsal Bütünlük ve Şarkı Kimliği

## Dayanak
Stage268 yedi şarkılık metin değerlendirmesinde ortalama 6,47/10 elde edildi. Önceki gruplar 5,43 (Stage265), 5,51 (Stage266), 5,66 ve 6,82 (Stage267'nin iki ayrı alt grubu) olarak kaydedildi. Gruplar eşleştirilmiş kontrollü deneyler olmadığı için bu ortalamalar sürüm etkisini tek başına kanıtlamaz. Tekrarlanan eksikler doğal dil, anlam açıklığı, hikâye ilerlemesi, klişe ayrıntılar ve nakarat özgüllüğüydü.

## Stage269 A'nın eklediği katman
Stage269'un doğal dil ve özgünlük yaklaşımı korunarak tek mevcut lyrics isteği içine şu kalite ilkeleri eklendi:

1. **Düşünce-dize bütünlüğü:** özne, eylem, nesne, zaman, neden ve gönderim açık olmalı; kasıtsız anlamsal çelişki bulunmamalı.
2. **Anlatıcı devamlılığı:** anlatıcı, muhatap, ilişki, zaman ve bakış açısı tutarlı kalmalı; ses değişimi anlaşılır olmalı.
3. **İşlevli ayrıntı:** gerçekçilik, eşya/iş/yiyecek/günlük görev listeleriyle taklit edilmemeli; az sayıda ayrıntı karakteri veya duyguyu taşımalı.
4. **Gelişen tekrar:** nakarat tekrarının müzikal ve duygusal gücü korunmalı; yalnızca aynı bilgiyi yineleyen satırlar azaltılmalı.
5. **Nakarat hafıza çıpası:** ilk dinleyişte anlaşılır, şarkıya ait tek ana ifade; gereksiz açıklama ve slogan kalabalığı olmamalı.
6. **İmge ve mantık uyumu:** metaforlar aynı anlam dünyasında kalmalı; süslü ama belirsiz ifade yerine duygusal olarak kesin ifade seçilmeli.
7. **Açık öncelik sırası:** olgusal/anlamsal doğruluk → doğal dil → inandırıcı anlatıcı/duygu → bölüm işlevi/şarkı kimliği → vokal akışı/groove → isteğe bağlı kafiye.
8. **En küçük onarım:** yalnızca gerekli satır/pasaj düzeltilmeli; çalışan özgün satırlar korunmalı.

## Korunan mimari
- Tek mevcut `/api/lyrics` üretim yolu ve mevcut retry/audit davranışı.
- Ek hikâye planlayıcı/API isteği yok.
- Puan kapısı veya otomatik tam şarkı yeniden yazımı yok.
- Kullanıcı brief'i, dil, karakterler, bakış açısı, dışlamalar, ana Music DNA, BPM/groove, vokal rolleri ve Styles + Lyrics sözleşmesi korunur.
- Android applicationId: `com.songdna.studio`.
- Render'a dağıtım yapılmaz.

## Sürüm
MelodiDNA 8.5.13 · Stage269 A · Android versionCode 113.

## Doğrulama ve kabul ölçütü
Odak testi ile Stage269/268/267 uyumluluk testleri, beş JS runtime aynası ve beş HTML kimlik aynası denetlenir. Gradle 8.9 Debug APK CI'da üretilir. Tarihsel test paketi eski testleri de içerir; mevcut temel sayım 222 testte 189 başarılı, 33 eski başarısızdır.

CI başarısı yalnızca teknik bütünlük/derleme kanıtıdır; şarkı kalitesini kanıtlamaz. Kalite kabulü için Stage268'in aynı yedi konusu, aynı istem ve Music DNA koşullarıyla Stage269 A'da yeniden üretilmeli; sekiz editoryal kriter aynı puan çıpalarıyla kör biçimde karşılaştırılmalıdır. Ses performansı ayrıca Suno çıktısı üzerinden değerlendirilmelidir.
