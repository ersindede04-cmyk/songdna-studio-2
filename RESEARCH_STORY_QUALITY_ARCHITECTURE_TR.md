# MelodiDNA — Şarkı sözü üretim motoru araştırma notu

Tarih: 2026-12-10  
Kapsam: Hikâye odaklı, yetişkin anlatımlı, doğal, özgün ve söylenebilir şarkı sözleri.  
Ürün sınırı: MelodiDNA bir Suno Styles + Lyrics hazırlama aracıdır; kendi melodi/ses üretim modelini eğitmek bu fazın hedefi değildir.

## Araştırma kaynaklarından çıkan teknik sonuçlar

### 1. Şarkı sözü ve müzik birbirinden kopuk ele alınmamalı

ACL 2025 SongComposer çalışması, kelime düzeyinde söz-melodi hizalaması ve motiften müzikal cümle yapısına ilerleyen çok aşamalı bir yapı öneriyor. Bu, MelodiDNA'nın Suno için söz yazması bakımından doğrudan bir model kopyalama talimatı değildir; fakat hece yoğunluğu, vurgu, vokal cümlesi ve bölüm uzunluğunun yalnızca sonradan puanlanmaması, üretim isteminin başında ana DNA/BPM/groove ile birlikte ele alınması gerektiğini destekler.

Kaynak: https://aclanthology.org/2025.acl-long.352/

### 2. Söylenebilirlik, yalnızca hece sayısı değildir

IJCAI 2024 XAI-Lyricist çalışması, müzikal prozodi açıklamalarının şarkı sözlerinin söylenebilirliğini artırabildiğini; insan katılımcılarla yapılan değerlendirmede sözleri yorumlama/söyleme sürecini kolaylaştırdığını raporlar. MelodiDNA'da bu fikir; Türkçe kelime vurgusu, doğal nefes aralığı, uzun ünlü/ünsüz kümeleri, satır içi vurgu ve ritmik yerleşim kontrolüne dönüştürülebilir. Tam melodi olmadığı durumda kesin nota hizalaması iddia edilmemeli; yalnızca BPM/groove ve metinsel prozodi üzerinden ölçülü değerlendirme yapılmalı.

Kaynak: https://ijcai.org/proceedings/2024/872

### 3. Tek üretim adımı yerine kontrollü çok aşamalı üretim

ACL 2025 VersBand çalışması, şarkı üretiminde Lyrics ve Melody gibi görevleri ayıran çok görevli bir sistem kuruyor; şarkı üretiminin prompt kontrolü ve vokal/altyapı uyumunu birlikte ele almanın önemini gösteriyor. MelodiDNA'nın kapsamına uygun karşılığı, ayrı ama birbirine bağlı aşamalardır: hikâye planı → anlatıcı/duygu omurgası → bölüm görevleri → söz taslağı → bağımsız denetim → yalnızca sorunlu alanların sınırlı onarımı.

Kaynak: https://aclanthology.org/2025.findings-emnlp.13/

### 4. Öz-eleştiri faydalı olabilir, ancak tek başına güvenilir kalite kanıtı değildir

Self-Refine çalışması, ilk taslaktan sonra geri bildirim ve düzeltme döngüsünün bazı görevlerde çıktıyı geliştirebildiğini gösteriyor. Bununla birlikte, LLM öz-düzeltmesi üzerine eleştirel araştırmalar, yalnızca aynı modelin kendi hatasını bulmasını genel durumda güvenilir bir garanti olarak görmüyor. Bu nedenle MelodiDNA'da aynı Gemini'ye "daha iyi yaz" demek tek kalite kapısı olmamalı. Denetim; hikâye planına sadakat, bölüm sözleşmesi, karakter/olay tutarlılığı, tekrar ve klişe kontrolleri, dil/prozodi kontrolleri ve sabit insan değerlendirme setiyle desteklenmeli.

Kaynaklar:
- https://arxiv.org/abs/2303.17651
- https://aclanthology.org/2025.findings-emnlp.13/

### 5. Kaliteyi tek bir genel puana indirmemek gerekir

2025 lyric evaluation çalışması, genel kalite/natürellik ve prompt'a uygunluk gibi ayrı insan değerlendirme boyutları kullanıyor; metin değerlendirmesinin yanı sıra müziğe uyumun dinlenerek ayrıca değerlendirilmesini ele alıyor. MelodiDNA'daki puanlar bu yüzden birbirinden bağımsız tutulmalı: hikâye nedenselliği, hikâye sadakati, özgünlük, doğal dil, insan sesi, söylenebilirlik, ana DNA/Music Fit. Tek bir toplam puan teşhis yerine geçmemeli.

Kaynak: https://aclanthology.org/2025.findings-emnlp.13/

## MelodiDNA için önerilen üretim mimarisi

1. **İstem ayrıştırma:** Kullanıcının konusu, dil, anlatıcı, bakış açısı, müzik DNA'sı, BPM, enerji, vokal türü ve istenen bölüm biçimini ayıkla. Kullanıcının açık hikâyesi otomatik tema seçiminden üstündür.
2. **Hikâye çekirdeği:** Tek bir merkezî çelişki/istek/karar belirle. Karakterlerin motivasyonlarını, tetikleyici olayı, bedeli, dönüm noktasını ve kazanılmış sonucu tanımla. Birbiriyle ilgisiz olayları sırf dramatik olsun diye ekleme.
3. **Özgünlük ve bellek kontrolü:** Mevcut 32-slot hikâye sırası ve Story DNA/Original Story Memory korunur. Yakın dönem sahne, karakter rolü, olay örgüsü ve başlık benzerliği kontrol edilir. Benzerlik yalnızca kelime düzeyinde değil, olay işlevi ve dramatik iskelet düzeyinde de ele alınır.
4. **Şarkı anlatı planı:** Her bölümün ayrı görevi tanımlanır. Verse sahne/karakteri ilerletir; chorus ana duygusal çekirdeği taşır; bridge yalnızca yeni bakış/değişim sunacaksa kullanılır. İstem veya istemci formatı istemiyorsa yeni bölüm eklenmez.
5. **Söz yazımı:** Hikâye özeti değil, müzikal sıkıştırma yapılır. Anlatıcıya insanî ve tanınabilir bir bakış verilir. Duygu, mümkün olduğunda öğüt ve açıklama yerine davranış, seçim, diyalog ve alt metinle gösterilir. Kafiye isteğe bağlıdır; düzenli çift uyak ve mekanik simetri varsayılan değildir.
6. **Prosodi ve DNA:** Ana DNA korunur. BPM/groove, satır uzunluğu, hece yoğunluğu, doğal Türkçe vurgu, nefes ve vokal cümlesi birlikte düşünülür. Eksik müzikal bilgi uydurulmaz; gerçek melodi yoksa kesin nota hizalaması iddiası yapılmaz.
7. **Bağımsız audit:** Hikâye, dil, özgünlük, söylenebilirlik, jingle/çocuk şarkısı riski ve Music Fit ayrı ayrı değerlendirilir. Her puan somut metin kanıtına dayanır; Music Fit yalnızca sağlanan müzikal verilere dayanır.
8. **Sınırlı onarım:** Sorun yalnızca bir kıtadaysa bütün şarkı yeniden yazılmaz. Seçilen satır/kıta, hikâye ve anlatıcı bağlamı korunarak onarılır. Önceki ve sonraki satırla uyum yeniden kontrol edilir. İlk geçerli üretim hiçbir genel puan yüzünden silinmez veya bloke edilmez.
9. **Kıyaslama:** Aynı sabit benchmark istemleri baseline ve yeni prompt sürümünde çalıştırılır. Model, sürüm, istem, fallback ve maliyet/latency bilgisi kaydedilir. Kalite kazanımı; aynı istemde karşılaştırmalı insan değerlendirmesiyle teyit edilir.

## Özellikle kaçınılacak hatalı optimizasyonlar

- Her satıra kafiye zorlamak.
- Şarkıyı şiir yarışması metnine veya kafiyeli kısa öyküye çevirmek.
- Her kıtayı aynı uzunlukta ve aynı sentaktik kalıpta üretmek.
- Nakaratı marka sloganı/reklam jingle'ı gibi tekrarlatmak.
- Duyguyu sürekli büyük kelimeler, soyut metaforlar ve öğütlerle açıklamak.
- Hikâye çeşitliliğini yalnızca mekân isimlerini değiştirerek sağlamak.
- Tek bir LLM hakem puanını nesnel kalite gerçeği saymak.
- Tam otomatik çoklu yeniden yazımla maliyeti artırıp ilk iyi taslağı bozmak.
- Sağlanmayan BPM, melodi, akor veya vokal verisi hakkında kesin Music Fit iddiası kurmak.

## Uygulama sırası

- **Aşama A:** Paralel Stage253 backend'i canlıya al, health ve endpoint sözleşmesini doğrula.
- **Aşama B:** Beş Türkçe sabit vaka üzerinde gerçek üretim yap; ilk taslakları sakla ve bağımsız boyutlarda değerlendir.
- **Aşama C:** Hataların kümelerini çıkar; prompt, hikâye planı ve audit kurallarını hedefli iyileştir.
- **Aşama D:** Aynı vakaları tekrar üret ve baseline ile karşılaştır. 9+ puan ancak gerçek ölçütler karşılanıyorsa verilsin.
- **Aşama E:** Türkçe kalite kararlı hale geldikten sonra farklı dil ve geleneksel/modern DNA gruplarına genişlet.
- Arayüz ve 14 UI dilinin çeviri işleri bu kalite kapısı geçilene kadar öncelik değildir.

## Araştırma sınırları

Bu kaynakların bazıları söz ve melodi üretimini birlikte ele alır; MelodiDNA'nın mevcut ürün kapsamı Suno Styles + Lyrics prompt üretimidir. Burada alınan fikirler doğrudan model/dataset kopyalama değil, üretim mimarisi ve değerlendirme prensipleridir. Kaynaklarda gösterilen sonuçlar MelodiDNA'nın kendi Gemini yapılandırmasında otomatik olarak aynı kazanımı sağlayacağını kanıtlamaz; her değişiklik kendi benchmark'ında doğrulanmalıdır.
