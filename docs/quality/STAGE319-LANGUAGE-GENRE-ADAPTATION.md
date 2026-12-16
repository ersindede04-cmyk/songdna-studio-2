# MelodiDNA Stage319 — Dil × Birincil Müzik Türü Söz Yazarlığı Uyarlaması

## Amaç
Stage270'in doğal dil ve anlam-önce standardını, Stage274/272/279/284'te kaydedilen tür bazlı başarı referanslarını ve Stage318'in hikâye çeşitliliği motorunu tek üretim akışında korumak. Stage319, yeni bir hikâye motoru veya ek Gemini çağrısı eklemez; mevcut Lyrics promptuna tek ve kısa bir dil × birincil tür uyarlaması ekler.

## Tasarım kararı
- Kullanıcının seçtiği ana Music DNA ve şarkı dili otoritedir.
- Dilin doğal sözdizimi, vurgu, hece akışı, nefes ve ses hareketi müzik türünün ritmik beklentileriyle birlikte ele alınır.
- İngilizce cümle uzunluğu veya sözdizimi başka dillere taşınmaz.
- Türkçede ekler, hâl ve doğal söz dizimi korunur; kısa ifade üretmek için kelime parçalama veya yapay devriklik yapılmaz.
- İspanyolcada doğal kelime vurgusu ve deyimsel sözdizimi korunur; sırf kafiye için ters dizim yapılmaz.
- İngilizcede doğal kelime vurgusu ve konuşma akışı korunur.
- Diğer desteklenen dillerde aynı dil-agnostik doğal vurgu ve idiom ilkesi uygulanır.

## Birincil tür yazarlığı
- Organic Afro House: kısa, nefes alan, ritme oturan vokal motifleri; anlam/enerji geliştiren tekrar. Tam olay örgüsü zorunlu değildir.
- Modern Trap / Drill: çağdaş konuşma dili, vurgu ve esnek ritmik yoğunluk; yapay sertlik, slogan ve punchline zorlaması yok.
- Melodic Trap / Cloud Rap: konuşma diline yakın kıtalar, melodik ve anlamlı nakarat.
- Boom Bap: yaşanmış ayrıntı, gözlem ve doğal rap akışı.
- Pop: açık merkezî düşünce, akılda kalan ve şarkıya özgü nakarat.
- Arabesk: belirli insan çatışmasına dayalı duygusal yoğunluk.
- Türk Sanat Müziği: makam/usûl ve repertuvar diline saygı; uydurma eski kelime yok.
- Türk Halk Müziği: doğal sözlü anlatım, seçilmiş yöre ve ozan/deyiş geleneğine saygı; uydurma ağız yok.

## Değişmeyen sınırlar
- Stage318 hikâye motoru ve anti-tekrar hafızası korunur.
- Kullanıcının açık hikâyesi otomatik hikâye yönlendirmesinden üstündür.
- Nesne yasağı, zorunlu kafiye, sabit hece kotası veya zorunlu olay örgüsü yoktur.
- Ana tür ve ana dil değiştirilmez; ikincil/fusion katmanı ana türü devralmaz.
- Tek mevcut Lyrics isteği korunur; ek Gemini çağrısı, planlayıcı veya puan engeli yoktur.
- Stage252 backend/API/Render değişmez ve deploy edilmez.

## Uygulama notu
Stage319 yalnızca birincil Music DNA ve seçilen şarkı dili üzerinden mevcut prompta kısa yönlendirme ekler; hikâye seçim motorunun eksenlerini veya hafızasını değiştirmez.

## Doğrulama sınırı
Otomatik testler prompt yönlendirmesini, dil/tür ayrımını, runtime kopyalarını ve sürüm kimliğini doğrular. Gerçek Gemini sözlerinin kalitesi otomatik testlerle kanıtlanmış sayılmaz. Türkçe/İngilizce/İspanyolca aynı brief karşılaştırması ve farklı türlerde gerçek şarkı değerlendirmeleri gereklidir.

## Sürüm
MelodiDNA 8.5.62 · Stage319 · versionCode 162. Stage318 kaynak paketi üzerine istemci tarafı prompt uyarlaması.
