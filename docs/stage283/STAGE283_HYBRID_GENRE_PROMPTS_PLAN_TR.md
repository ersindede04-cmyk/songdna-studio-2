# MelodiDNA Stage283 — Hibrit Müzik DNA Komutları

## Amaç
Stage282'nin kararlı üretim tabanını koruyarak, yalnızca doğrulanmış tür-profili komutlarını bir araya getirmek. Bu dal Stage282'den ayrıdır; Render dağıtımı ve varsayılan dala birleştirme kapsam dışıdır.

## Kaynak seçimi
- Stage270 / `stage270-natural-songwriting-craft`: Melodic / Emotional Trap, Modern Trap / Drill, Emotional Trap.
- Stage274 / `stage274-8plus-creative-production-engine`: Turkish Pop.
- Stage277 / `stage277-concise-style-instructions`: Organic Afro House ana aday komutu (önceki bağımsız değerlendirme: 7.5/10).
- Stage278 / `stage278-shared-human-story-quality-core`: Organic Afro House karşılaştırma adayı ve destekleyici iyileştirmeler (önceki değerlendirme: 7.3/10).
- Stage282 / `stage282-native-speech-hook-coherence`: Melodic Rap / Hip-Hop / R&B.

## Değişmez kurallar
1. Her Music DNA profili kendi komutunu kullanır; profiller arasında komut sızıntısı olmaz.
2. Primary Music DNA baskın kalır. İkincil katmanlar ana türün ritmini, vokalini veya enstrüman kimliğini değiştiremez.
3. Stage282'nin tek üretim akışı, Styles + Lyrics çıktıları, API sözleşmesi, Android paket kimliği `com.songdna.studio` ve mevcut kalite/kararlılık kazanımları korunur.
4. Yeni üretim çağrısı, otomatik tam şarkı yeniden yazımı, puan kapısı veya üçüncü çıktı eklenmez.
5. Bir türde yapılan değişiklik diğer profillere uygulanmaz.
6. Komutlar tahminle yeniden yazılmaz; tarihsel kaynak dosyalarından alınır ve diff ile doğrulanır.

## Uygulama sırası
1. Stage270, 274, 277, 278 ve 282 dallarındaki gerçek profil/katalog kaynaklarını tespit et.
2. İstenen altı profil grubunun komutlarını dosya ve satır bazında karşılaştır; Afro House için Stage277 ve Stage278'i aynı girdilerle değerlendirip en güçlü komutu temel al.
3. Stage282 katalog mimarisine yalnızca bu profilleri aktar; ortak üretim motorunu değiştirme.
4. Her profil için kaynak-komut eşleşmesi ve değişiklik kapsamı testi ekle.
5. Mevcut testleri çalıştır; ayrıca seçilen profillerin komut izolasyonu, primary DNA önceliği, 1000 karakter Styles sınırı ve tek üretim çağrısı koşullarını doğrula.
6. Android debug APK üretimini CI üzerinden doğrula; artifact ve SHA256 değerlerini yalnızca gerçek çıktılardan raporla.

## Kabul ölçütleri
- Altı hedef profil grubu doğru tarihsel kaynaktan besleniyor.
- Hedef dışındaki Music DNA profilleri değişmeden kalıyor.
- Her profilin Styles çıktısı kendi tür kimliğini koruyor; özellikle Traditional/Modern ayrımı ve seçilmiş dil korunuyor.
- Lyrics üretim hattı, Stage282'deki kararlı davranışını sürdürüyor.
- Test sonuçları ve kaynak diff'i raporlanıyor; başarısız testler gizlenmiyor.

## Durum
Geliştirme dalı oluşturuldu. Bu kayıt tek başına komutların taşındığı veya APK üretildiği anlamına gelmez. Profil kaynaklarının tarihsel dallardan tespiti ve kod değişikliği sonraki uygulama adımlarıdır.
