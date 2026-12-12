# Stage279 — Doğrulanmış İstatistik Kaydı

Tarih: 2026-12-12  
Kaynak dal: `stage279-hybrid-songwriting-core`  
Kaynak commit: `761f723bc4a46978d8f7a3dc38c0226d07ae0db7`  
PR: #23 (açık, taslak; birleştirilmedi)  
Arşivleme dalı: `stage280-genre-prompt-experiments`

## 1. Sürüm ve derleme kimliği

- Uygulama: MelodiDNA 8.5.23
- Android versionCode: 123
- Application ID: `com.songdna.studio`
- Gradle: 8.9
- Derleme türü: Debug APK
- GitHub Actions run: `49014995094`
- Job: `150762889696`

## 2. Teknik test sonuçları

| Test grubu | Test | Başarılı | Başarısız |
|---|---:|---:|---:|
| Stage279 odaklı Stage278 + Stage279 testleri | 11 | 11 | 0 |
| Tarihsel tüm `tests/test-stage*.js` paketi | 241 | 196 | 45 |

Önemli yorum:
- Stage279 odaklı 11 testin tamamı geçti.
- Tarihsel pakette 45 başarısız test vardır. Workflow bu tarihsel paketi `|| true` ile raporladığı için bu başarısızlıklar derlemeyi durdurmamıştır; bunlar gizlenmiş veya geçmiş sayılmamalıdır.
- Bu sonuçlar kod yönlendirmesi, profil koruması, runtime aynaları ve Android derleme kimliği gibi teknik kontrollerdir. Şarkı sözlerinin kalitesini ölçmez.

## 3. Android artefaktı

- Artefakt adı: `MELODYDNA-8.5.23-STAGE279-HYBRID-SONGWRITING-CORE-ANDROID-DEBUG`
- Artefakt ID: `16634615804`
- GitHub Actions run: `49014995094`
- Oluşturulma: 2026-12-12 19:19:09 UTC
- Son kullanma: 2027-01-11 19:19:07 UTC
- Yüklenen artefakt ZIP SHA256: `0679db98c2320375fdcebaff87d8aaee4cf73dfaba9fd46aebf20a0d3c225aa9`

Bu SHA256, GitHub Actions'a yüklenen artefakt ZIP'inin özetidir; APK dosyasının kendi SHA256 değeri olarak kullanılmamalıdır.

## 4. Stage279 şarkı kalitesi istatistiği

Stage279 kalite raporu ve workflow kayıtlarında, aynı brieflerle yapılmış kör/eşleştirilmiş gerçek şarkı testi veya Stage279'a ait doğrulanmış bir şarkı puan ortalaması bulunmuyor.

Bu nedenle:
- Stage279 için şarkı kalitesi ortalaması: **ölçülmedi / doğrulanmış veri yok**.
- Stage279'un 11/11 odak test başarısı, şarkı kalitesinin yükseldiği anlamına gelmez.
- Stage279 PR açıklaması da kalite iddiası için eşleştirilmiş prompt karşılaştırmasının gerekli olduğunu açıkça belirtir.

## 5. Önceki editoryal baz çizgileri

Aşağıdaki değerler kendi örnek gruplarının tanımlayıcı ortalamalarıdır; aynı brief ve aynı koşullarda yapılmış kontrollü A/B testi değildir.

| Sürüm | Örnek sayısı | Ortalama | Veri niteliği |
|---|---:|---:|---|
| Stage270 | 6 | 7.25/10 | Kullanıcı şarkı değerlendirmeleri |
| Stage271 | 6 | 7.03/10 | Ayrı altı şarkılık grup |
| Stage272 | 6 | 7.18/10 | Ayrı altı şarkılık grup |
| Stage273 | — | Ölçülmedi | Doğrulanmış ayrı puan seti yok |
| Stage274 | 7 | 7.04/10 | Yedi kullanıcı örneği |
| Stage275 | — | Ölçülmedi | Doğrulanmış ayrı puan seti yok |
| Stage276 | 6 | 6.73/10 | Altı yeni kullanıcı örneği |
| Stage277 | — | Ölçülmedi | 7.5 Afro House örneği tekil referans; sürüm ortalaması değil |
| Stage278 | — | Ölçülmedi | 7.5 referansı Stage277 örneği; kontrollü Stage278 sonucu değil |
| Stage279 | — | Ölçülmedi | Doğrulanmış Stage279 şarkı puanı yok |

## 6. Stage279 komut kapsamı

- Organic Afro House: Stage278 yönlendirmesi aynen korundu; Stage279 katmanı eklenmedi.
- Modern Trap / Drill: anlatıcı kimliği, şarkıya özgü nakarat, ritmik çeşitlilik ve klişe persona kullanımını azaltan kısa ek katman.
- Melodic Trap / Emotional Trap / Cloud Rap: duygusal özgüllük, rap-melodi geçişi, ayırt edici nakarat ve zorunlu olay örgüsünden kaçınma katmanı.
- Melodic Rap / Hip-Hop / R&B, Turkish Pop / Slow ve diğer profiller: eşleştirilmiş kanıt beklenerek değiştirilmeden bırakıldı.

## 7. Kapsam ve sınırlamalar

- Tek mevcut `/api/lyrics` isteği, mevcut doğrulama/retry/audit akışı ve Styles + Lyrics sözleşmesi korundu.
- Yeni planlayıcı/API çağrısı, puan kapısı, otomatik tam şarkı yeniden yazımı veya üçüncü çıktı eklenmedi.
- Bu kayıt yalnızca doğrulanmış Stage279 teknik verisini ve önceki örnek gruplarının puanlarını sabitler. Stage279'a ait olmayan puanlar Stage279 sonucu gibi gösterilmemiştir.
- Debug APK, gerçek cihaz testi veya release imzalı APK ile aynı şey değildir.
