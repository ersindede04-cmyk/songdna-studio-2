# Stage354 — Müzik kimliği ve füzyon arayüzünü sadeleştirme

## Amaç

Üretim ekranındaki ana müzik kimliği, enerji ve füzyon seçimlerini daha anlaşılır hale getirmek; aynı işi kısmen tekrarlayan ikinci tam Music DNA seçimini görünür arayüzden kaldırırken mevcut üretim davranışını korumak.

## Kod denetiminden çıkanlar

| Alan | Mevcut işlev | Stage354 kararı |
|---|---|---|
| Ana Music DNA | Şarkının ana tür/kimliğini belirler; üretim profili ve prompt yönlendirmesinin temelidir. | Görünür ve ana seçim olarak kalır. |
| Enerji | Enerji profili, prodüksiyon preset'i ve bölüm düzenini etkiler. Füzyondan bağımsızdır. | Ayrı seçim olarak kalır. |
| Füzyon | Mevcut Afro House, Tech House, Deep House gibi preset'lere ek olarak tam Music DNA kataloğundaki profilleri de ikinci müzikal katman olarak seçebilir. | Tek, aranabilir füzyon seçimi olur; mevcut preset'ler ve tam DNA kataloğu aynı listede bulunur. |
| İkincil Music DNA | Tam katalogdan ikinci bir profil seçer ve üç katmanlı orkestratörde ikinci katmana gider. Füzyon seçimiyle kısmen örtüşür. | Kullanıcı arayüzünden kaldırılır; eski kayıtlarla uyumluluk için gizli alan korunur. |
| Füzyon rolü / yoğunluğu / notları | Füzyonun hangi müzikal alana ve ne kadar etki edeceğini belirler. | İsteğe bağlı gelişmiş ayarlar olarak korunur. |
| Yardımcı prodüksiyon | İkinci katmandan ayrı, tamamlayıcı üçüncü rol sağlar. | Gelişmiş/isteğe bağlı kontrol olarak korunur. |

## Uygulama

1. Ana Music DNA, enerji ve füzyon alanlarını ayrı ve görünür tut.
2. “İkincil Music DNA” tam katalog seçicisini görünür ekrandan kaldır.
3. Mevcut sabit füzyon preset'lerini tam Music DNA kataloğuyla birleştir; arama alanı ekle ve seçimi mevcut fusion profile ile üç katmanlı prodüksiyon orkestratörünün ikincil rolüne bağla.
4. Ana Music DNA'yı her durumda yapısal ve türsel dayanak olarak koru; füzyon ana türün yerine geçmesin.
5. Füzyon rolü, yoğunluğu, özel talimatı ve yardımcı prodüksiyon seçeneklerini kaybetme. Aynı ana Music DNA profilinin kendisiyle ikinci kez seçilmesini engelle.
6. Eski kayıtlarla uyumluluk için eski ikincil seçici kimliğini gizli tut; kullanıcı yeni bir füzyon seçtiğinde eski ikincil seçimi temizle.
7. Türkçe arayüzde Türkçe etiketleri, İngilizce arayüzde İngilizce karşılıklarını göster.
8. Gemini komut sırasını, lyrics/styles üretim akışını, backend/API ve kalite motorlarını değiştirme.

## Geleneksel müzik

Stage351'in geleneksel form, bölge ve kültürel gelenek yönlendirmesi bu çalışmanın tabanına dahil edilir. Bölge, form ve ozan/ekol birbirinden ayrı veri boyutları olarak kalır; kullanıcıya tek ve anlaşılır seçim akışı sunulur. TSM, Arabesk ve Fantezi profilleri birbirine karıştırılmaz.

## Kullanım ilkesi

Füzyon alanı tek seçim noktasıdır: önce mevcut füzyon preset'leri, ardından tam Music DNA kataloğundaki profiller aranabilir. Bir katalog profili seçildiğinde aynı profil yardımcı katmanda tekrar önerilmez. Böylece ikinci seçici kalkarken hibrit kombinasyon yeteneği kaybolmaz.

## Test ölçütleri

- Ana DNA, enerji ve füzyon alanları görünür ve birbirinden bağımsız.
- Görünür ikinci tam Music DNA alanı yok; tam DNA kataloğu aranabilir tek füzyon listesinde mevcut.
- Füzyon listesi hem sabit preset'leri hem de tam DNA kataloğunu içeriyor; arama doğru sonuçları filtreliyor ve seçim mevcut fusion profile ile orkestratöre ulaşıyor.
- Ana tür füzyon tarafından ezilmiyor.
- Füzyon rolü, yoğunluğu, notları ve yardımcı prodüksiyon çalışıyor.
- Eski ikincil seçim alanı geriye dönük uyumluluk için korunuyor.
- Türkçe/İngilizce etiketler doğru.
- Android/web kaynak kopyaları birebir eşleşiyor.
- Yeni Gemini isteği, backend/API değişikliği veya kalite promptu değişikliği yok.

## Kapsam dışı

Bu aşama genel ayar ekranının tamamını yeniden tasarlamaz. Vokal, hikâye, kalite denetimi, şarkı sözü standartları, Gemini komut sırası ve müzik kataloğunun içeriği değiştirilmez.

## Başlangıç tabanı ve sürüm

- Stage350: 8.5.89 / versionCode 189
- Stage351: geleneksel form yönlendirmesi
- Stage352: Arabesk Rap prompt ön kontrol düzeltmesi
- Stage353: Türkçe söz varlığı aday havuzu genişletmesi
- Stage354 hedefi: 8.5.93 / versionCode 193

Stage351–353 PR'ları başlangıçta açık kaldığından Stage354 dalı Stage353 dalından türetilmiştir. CI, doğrulanmış Stage350 kaynak paketini alıp Stage351–354 yamalarını sırayla uygular ve birleşik regresyon paketini test eder.
