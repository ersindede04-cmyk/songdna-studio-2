# MelodiDNA — Sürüm Bazlı Gerçek Kullanıcı Şarkı Test Raporları

Bu arşivde her sürüm için **tek bir toplu test raporu** tutulur. Her sürümün altı gerçek kullanıcı şarkı testi tamamlandıktan sonra sonuçlar bir araya getirilir ve sürüm raporu GitHub'a yüklenir. Testler devam ederken tek tek örnekleri ayrı ayrı yayımlamak yerine değerlendirmeler çalışma oturumunda tutulur; altı test tamamlandığında altısının tamamı ayrıntılı biçimde raporlanır.

## Raporlama düzeni

Her sürüm için ayrı bir dosya oluşturulur. Örnek dosya adları:
- `MelodiDNA-8.5.6-Test-Sonuclari.md`
- `MelodiDNA-8.5.7-Test-Sonuclari.md`
- `MelodiDNA-8.5.8-Test-Sonuclari.md`

Her sürüm raporu şunları içermelidir:

1. **Test kapsamı:** sürüm, test tarihi, kullanılan Music DNA/stiller, dil ve kullanıcı brief'leri.
2. **Altı testin ayrı değerlendirmesi:** her şarkının konusu, ilk üretim puanı ve ölçüt bazlı puanları.
3. **Ayrıntılı editoryal inceleme:** güçlü satırlar; yapay/bozuk ifadeler; hikâye ve neden-sonuç kopuklukları; bölüm ilerlemesi; klişe ve tekrarlar; metafor tutarlılığı; nakarat/hook; dil doğallığı; ritim ve söylenebilirlik.
4. **Hatanın tam yeri ve nedeni:** yalnızca “zayıf” demek yerine sorunlu bölüm veya satırın neyi neden başaramadığı açıklanır.
5. **Ortak hata analizi:** altı testte tekrar eden kusurlar, tekil kusurlar ve olası kök nedenler ayrıştırılır.
6. **Sürüm özeti:** altı testin ortalaması, ölçüt bazında ortalamalar, güçlü/zayıf alanlar ve önceki sürümle karşılaştırma.
7. **LYRICMIND / sonradan düzenleme:** varsa ilk Gemini üretiminden ayrı puanlanır. İlk üretim puanı geriye dönük değiştirilmez.
8. **Sonuç ve geliştirme öncelikleri:** sonraki sürümde hangi somut sorunların ele alınması gerektiği.

## Değerlendirme ilkeleri

- Teknik CI/test başarısı, gerçek şarkı yazarlığı başarısı olarak gösterilmez.
- Puanlar gerçekçi ve eleştireldir; düşük puanlı örnekler ortalamayı güzelleştirmek için çıkarılmaz.
- Kullanıcının yanlışlıkla tekrar gönderdiğini belirttiği örnekler bağımsız test sayılmaz.
- Aynı ölçütler sürümler arasında korunur: hikâye/tutarlılık, duygu, özgünlük, dil doğallığı, sanatsal anlatım, akış/söylenebilirlik ve nakaratın ayırt ediciliği.
- Altı test tamamlanmadan sürüm geneli başarı veya başarısızlık hükmü verilmez.
- Test sayısı veya kapsamı kullanıcı tarafından değiştirilirse raporda açıkça belirtilir.

## Geçmiş değerlendirme notları — Stage259

Önceki konuşmalardan kalan notlarda şu puanlar bulunuyor:
- Kuşaklar arası aile mirası / Afro House: 6.8/10
- Zoraki ilk karşılaşma / Melodic Trap: 7.1/10
- Arkadaşlık ve dayanışma / Trap-Drill: 6.2/10
- Sakin romantizm / Melodic Rap-R&B: 6.9/10
- “Sessiz Büyüyen”: kullanıcının tekrar olabileceği yönündeki uyarısı nedeniyle bağımsız test olarak sayılmayacak.

Bu geçmiş kayıtlar tam şarkı metinleri ve tüm puan dökümleriyle birlikte mevcut olmadığından, Stage259 için kesin bir altı testlik rapor veya güvenilir genel ortalama üretilmiş sayılmaz. Geçmiş puanlar yalnızca sınırlı tarihsel referanstır.

## Aktif test döngüsü

Stage262 (MelodiDNA 8.5.6) için ilk test değerlendirilmiştir: baba ve kuşaklar arası miras temalı Organic Afro House üretimi, ilk Gemini çıktısı **6.5/10**. Bu puan ve ayrıntılı değerlendirme altı test tamamlandığında Stage262 toplu raporuna aktarılacaktır. Şu an Stage262 için yalnızca 1/6 test tamamlanmıştır.
