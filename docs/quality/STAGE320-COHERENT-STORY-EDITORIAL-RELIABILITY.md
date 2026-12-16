# MelodiDNA Stage320 — Coherent Story & Editorial Reliability

## Amaç

Stage319'un dil × ana tür uyarlamasını ve geçmişte işe yarayan tür reçetelerini korurken, üretimde tekrar eden iki temel kusuru azaltmak: birbirinden kopuk hikâye ipuçlarının tek bir olay örgüsü gibi birleştirilmesi ve doğal olmayan dizelerin üretimden sonra fark edilmeden kalması.

## Kök nedenlere karşı yapılan değişiklikler

1. **Tek bir baskın hikâye öncülü:** Otomatik seçimdeki mekanizma artık hikâyenin merkezî öncülü. Olay, ilişki, çatışma, seçim ve sonuç havuzlarından gelen bağımsız ipuçları zorunlu bir kontrol listesi gibi birleştirilmiyor. Anlatım biçimi ve duygu kaydı yalnızca ana öncülle uyumluysa kullanılıyor.
2. **Nedensel hikâye zinciri:** Gemini'den aynı Lyrics isteği içinde, görünür bir plan döndürmeden, karakterin isteğini, durumu değiştiren olayı, engeli, eylem/seçimi ve kazanılmış sonucu tutarlı biçimde kurması isteniyor.
3. **Gerçek çıktıdan hafıza:** Hikâye motoru seçilmiş öncülün yanında üretilen sözlerin ilk birkaç satırından kısa bir kesit saklıyor. Sonraki üretim yönergesi yalnızca seçilmiş kategorileri değil, son şarkıların gerçek söz başlangıçlarını da içeriyor.
4. **Doğal dilin açık önceliği:** Aktif Stage287 → Stage288 prompt sırası; kullanıcı brief'i, hikâye bütünlüğü, doğal dil, ana tür reçetesi, nakarat/form, anlamlı ayrıntılar ve satır satır editoryal kontrol olarak düzenlendi. Doğal dil, kafiye ve süslemeye göre açıkça öncelikli.
5. **Satır satır son kontrol:** Her satırın hem normal konuşma hem de söylenebilir söz olarak okunması; anlam, dil, neden-sonuç, anlatıcı, vurgu ve nefes açısından kontrol edilmesi isteniyor.

## Korunanlar

- Stage285'ten gelen doğrulanmış tür yazım reçeteleri.
- Stage319 dil × ana tür uyarlaması.
- Stage308'in yalnızca uygun ana türlerde çalışan melodik nakarat editoryali.
- Kullanıcının açık hikâyesi ve seçtiği ana dil/ana Music DNA üzerindeki önceliği.
- Tek mevcut Gemini Lyrics isteği ve STYLES + LYRICS çıktı sözleşmesi.
- Nesnelerin anlamlı kullanımına izin; nesne yasağı veya nesne kotası yok.
- Zorunlu kafiye, sabit hece kotası, otomatik kalite engeli veya tam şarkı rewrite çağrısı yok.
- Backend, API, Stage252, Render ayarları ve dağıtımı değişmez.

## Bilinçli sınırlar

- Bu değişiklikler promptun ve hikâye hafızasının davranışını iyileştirmek üzere tasarlanmıştır; Gemini'nin her üretimde kusursuz hikâye veya doğal Türkçe yazacağını garanti etmez.
- Saklanan söz başlangıcı, gerçek şarkının tüm dramatik yapısını anlamsal olarak çözümlemez. Bu sürüm ek Gemini çağrısı olmadan hafızanın gerçek çıktıya yaklaşmasını sağlar; tam anlamsal hikâye sınıflandırması iddiasında bulunmaz.
- Otomatik testler kod yolu, prompt sırası, hafıza kaydı, tür reçeteleri, tek çağrı ve runtime kopyalarını doğrular. Gerçek söz kalitesi yalnızca canlı üretimlerle ve bağımsız editoryal değerlendirmeyle kanıtlanabilir.
- 7,5–8,0 puan hedefi bir test hedefidir; CI sonucu veya sürüm numarasıyla garanti edilmiş sayılmaz.

## Sürüm

MelodiDNA 8.5.63 · Stage320 · Android versionCode 163. Base: Stage319 / 8.5.62. Render deploy edilmez; fiziksel cihaz kurulumu CI kapsamı dışındadır.
