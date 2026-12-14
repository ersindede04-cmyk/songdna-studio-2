/* MelodiDNA Stage302 — event-first human story architecture. */
(function(root){'use strict';
const VERSION=1,KEY='melodydna_stage302_story_concepts_v1',MAX=64,RECENT=32;
const N=[
['family','Aile ve kuşaklar','Bir ailede yıllardır herkesin başka türlü anlattığı bir karar, bugün yaşayanların sorumluluğunu değiştirir. Olay, hatıra eşyası değil aile üyelerinin bugünkü davranışları üzerinden ilerler.'],
['friendship','Dostluk ve dayanışma','Herkesin güvendiği bir arkadaş ilk kez yardıma ihtiyaç duyar; çevresindekiler dostluğun tek yönlü olmadığını davranışlarıyla göstermek zorundadır.'],
['craft','Meslek ve ustalık','Bir insan işinde önemli bir eşiğe gelir; asıl mesele yaptığı iş değil, bu kararın ailesiyle, kendine saygısıyla veya hayatındaki biriyle ilişkisini nasıl değiştirdiğidir. Meslek arka plandır; alet ve teknik iş listesi anlatının konusu değildir.'],
['success','Başarı ve bedeli','Uzun zamandır istenen başarı gelir; fakat karakter bu hedefe ulaşırken ihmal ettiği bir ilişki veya kendi değerleriyle yüzleşir. Sonuç otomatik olarak yalnızlık değildir.'],
['community','Toplumsal yaşam','Bir topluluğun ortak kararından etkilenen sıradan bir kişi, çoğunluğun görmediği insani bedeli görünür kılar ve kendi tutumunu belirler.'],
['truth','Gizem ve sırlar','Birbirine yakın iki kişinin aynı olay hakkında farklı şeyler bildiği anlaşılır; merak nesne avından değil, insanların neden sustuğundan doğar.'],
['discovery','Keşif ve yolculuk','Bir yolculuk beklenmedik biçimde yön değiştirir; karakter yeni yer keşfetmekten çok, karşılaştığı insan veya durum nedeniyle önceliğini yeniden düşünür.'],
['encounter','Tesadüf ve karşılaşmalar','Birbirini hiç tanımayan iki insan, kısa bir karşılaşmada birbirlerinin hayatındaki önemli bir karara istemeden dokunur. Karşılaşma romantik olmak zorunda değildir.'],
['growing','Çocukluk ve büyüme','Genç bir insan ilk kez kendi kararının gerçek sonucunu üstlenir; öğütten çok yaptığı seçimin etkisiyle değişir.'],
['humor','Mizah ve ironi','İyi niyetle saklanan küçük bir gerçek, komik bir yanlış anlaşılmaya dönüşür; karakterler kusurlarını kabul ederek veya beklenmedik bir çözümle durumu değiştirir.'],
['inner','İç dünya ve psikoloji','Karakter, kendisi hakkında doğru sandığı bir düşüncenin başkasına verdiği zararı fark eder; iç hesaplaşma somut davranış değişikliğiyle görünür olur.'],
['culture','Tarih ve kültür','Bir gelenek iki kuşak veya iki insan için farklı anlam taşır; geçmiş dekor değil, bugünkü ilişkinin nasıl değiştiğini etkiler.'],
['imagination','Hayal gücü ve kurgu','Gerçeküstü bir varsayım, karakterlerin gündelik korku, sorumluluk veya bağlılıklarını görünür kılan bir araca dönüşür; fantastik ayrıntı kendi başına amaç değildir.'],
['existence','Yaşam ve varoluş','Karakter, hayatının yönünü belirleyen büyük bir soruya küçük ama geri alınamaz bir karar vererek cevap arar; final mutlaka umutlu olmaz.'],
['nature','Bilim ve doğa','Doğayla veya bilimsel bir gelişmeyle ilişki, farklı insan ihtiyaçlarını karşı karşıya getirir; teknik açıklama yerine insanların yaşamında yarattığı sonuç anlatılır.'],
['team','Spor ve takım ruhu','Bir takımın kritik anında mesele yalnızca kazanmak değildir; güven, adalet, aidiyet veya bir arkadaşın yükünü paylaşmak gerçek sınav hâline gelir.']
];
const L=[
['first','İki insan birbirini etkilemek için rol yapmayı bırakıp gerçek hâlleriyle karşılaşır; yakınlık dürüst bir seçimden doğar.'],
['quiet','Uzun zamandır hayatı paylaşan iki insan, sevgilerinin görünmez emeklerden oluştuğunu fark eder; biri bunu ilk kez açıkça dile getirir.'],
['long','Bir çiftin yıllardır sürdürdüğü düzen artık ikisine de uymamaktadır; ilişkiyi korumak eski hâle dönmek değil, yeni bir anlaşma kurmaktır.'],
['dream','İki partnerin ayrı ayrı önemli hedefleri aynı zamana denk gelir; sevgi, ikisinin de kendi yolunu sürdürebileceği kararı bulmaktır.'],
['distance','Uzaklık gündelik kararları etkiler; çift belirsizliği sürdürmek mi yoksa hayatlarını yeniden düzenlemek mi gerektiğine karar verir.'],
['age','İki insan geleceklerini konuşurken değişen ihtiyaçlarını, korkularını ve birbirlerine nasıl eşlik edeceklerini keşfeder.'],
['worlds','Aile, kültür veya yaşam alışkanlıkları farklı iki insan kendi sınırlarını ve ortak kararlarını dürüstçe konuşur.'],
['hard','Bir partnerin hayatındaki ağır değişim ilişkiyi sınar; destek vermek ile karşı tarafın yerine karar vermek arasındaki fark belirleyici olur.'],
['misread','Küçük bir yanlış yorum güveni zedeler; ilişkiyi değiştiren şey büyük jest değil, sorumluluk alan açık konuşmadır.'],
['friends','Yıllardır birbirini tanıyan iki insan aralarındaki bağın değiştiğini fark eder; acele etmek yerine dürüst olmayı seçerler.'],
['create','İki partnerin ortak hedefi farklı çalışma biçimleri yüzünden gerilim yaratır; farklılıkla birlikte hareket etmeyi öğrenirler.'],
['new','Yeni başlayan ilişkide iki taraf da yanlış anlaşılmaktan çekinir; yakınlık kusursuz görünmeye çalışmadıkları bir anda gelişir.'],
['reunion','Geçmişte birbirini seven iki insan yeniden karşılaşır; otomatik kavuşma yerine bugünkü kişilerin değişip değişmediği sorgulanır.'],
['jealousy','Bir partner diğerinin başarısı karşısında kendi güvensizliğini fark eder; sevgi kontrol etmek yerine duygunun sorumluluğunu almaya dayanır.'],
['ordinary','İki insanın sıradan bir günü aralarındaki mizahı ve uyumu görünür kılar; büyük sürpriz veya romantik dekor gerekmez.'],
['trust','İlişkinin önemli bir kararında söz ile davranış arasındaki fark ortaya çıkar; güven, seçim ve bedelini üstlenmekle sınanır.']
];
const F=[['middle','Kararın sonucu yaşanırken başla; nedeni davranışlar ve diyaloglarla sonra aç.'],['dual','Aynı olayı iki kişinin farklı bakış açısından göster.'],['single','Tek bir karşılaşma veya konuşma etrafında ilerle; her bölümde anlam değişsin.'],['jump','Önemli olaydan önce ve sonra arasında ölçülü zaman sıçramaları yap.'],['witness','Olayı merkezde olmayan bir tanığın sınırlı bakışından anlat.'],['address','Anlatıcı belirli bir kişiye doğrudan seslensin; nedeni açık olsun.'],['contrast','Önceki tutum ile bugünkü davranış arasındaki farkı olaylarla göster.'],['dialogue','Diyalog ve tepkiler anlatıyı taşısın; her replik ilişkiyi biraz değiştirsin.'],['compressed','Kısa bir zaman aralığındaki kararları anlat; rutin sıralama yapma.'],['reframe','İlk izlenimi sonradan anlamlı biçimde değiştir; yapay sır ekleme.']];
const S=['verilmiş bir sözün gerçek bir bedeli olması','iki kişinin de haklı olduğu ihtiyaçların çatışması','başkasının güvenini kaybetme ihtimali','karakterin kendi sınırını ilk kez savunması','gecikmiş bir kararın başka birini etkilemesi','başarı uğruna vazgeçilen bir değerin fark edilmesi','yanlış anlaşılmanın masum birini incitmesi','bir sorumluluğun beklenmedik biçimde tek kişiye kalması','bir fırsatın başkasının hakkını da etkilemesi','gerçeği söylemek ile birini korumak arasında kalınması','karakterin yardım istemek zorunda kalması','geçmişteki bir seçimin bugünkü ilişkiye etkisi'];
const P=['birinci tekil anlatıcı','iki karakter arasında dönüşümlü anlatıcı','olayın içindeki ama her şeyi bilmeyen tanık','karşısındaki kişiye seslenen anlatıcı','topluluk içinden birinin sınırlı bakışı','olaydan yıllar sonra bugünü değerlendiren anlatıcı'];
const E=['karakterin kararının bedelini üstlendiği net kapanış','iki tarafın farklı yollar seçtiği ama duygunun tamamlandığı kapanış','beklenen çözümün gelmediği, fakat karakterin değiştiği açık uçlu kapanış','küçük bir davranışla anlam kazanan sakin final','mizahi veya ironik bir tersine dönüş','başarıyla birlikte yeni sorumluluğun başladığı final','dürüst bir vedanın veya sınır koymanın öne çıktığı final','ortak bir eylemin sonuçtan daha önemli olduğu final'];
const EVENTS=[
['decision','geri alınması zor bir karar'],['disclosure','saklanan bir gerçeğin ortaya çıkması'],['boundary','kişisel bir sınırın ilk kez açıkça çizilmesi'],['reversal','alışılmış rollerin beklenmedik biçimde değişmesi'],['responsibility','beklenmedik bir sorumluluğun üstlenilmesi'],['opportunity','iki kişinin aynı fırsat karşısında farklı bedellerle karşılaşması'],['misjudgment','bir davranışın yanlış yorumlanması ve sonucuyla yüzleşilmesi'],['accountability','geçmişteki bir seçimin sorumluluğunun bugüne dönmesi'],['negotiation','bir ilişkinin devamı için yeni bir anlaşma gerekmesi'],['departure','bir ayrılığın veya yön değişikliğinin ertelenememesi'],['recognition','görünmeyen bir emeğin veya ihtiyacın fark edilmesi'],['solidarity','bir kişinin tek başına taşıyamadığı yükün paylaşılması'],['conflict','iki meşru ihtiyacın aynı anda karşılanamaması'],['repair','zarar gören güvenin onarılıp onarılamayacağının sınanması'],['reveal','ilk bakışta önemsiz görünen bir davranışın gerçek nedeninin anlaşılması'],['choice','kolay olanla doğru bulunan arasında seçim yapılması']
];
const RELATIONS=['kardeşler','ebeveyn ve yetişkin çocuk','uzun süreli arkadaşlar','yeni tanışan iki insan','romantik partnerler','eski partnerler','iş arkadaşı olan iki insan','komşular veya aynı topluluktaki kişiler','bir ekip ve içindeki tek kişi','bir insanın kendisiyle çatışması','farklı kuşaklardan iki insan','birbirine borçlu hisseden iki insan'];
const CONFLICTS=['söylenmeyen beklentiler','eşit dağılmayan sorumluluk','güven ile kontrol arasındaki çizgi','zamanlama ve öncelik çatışması','başarı ile bağlılık arasındaki gerilim','yanlış anlaşılmış bir niyet','haklı ihtiyaçların çarpışması','verilen söz ile değişen koşullar','kabul görmek ile kendin olmak arasındaki seçim','birinin kararının başkasına yüklediği bedel','geçmişteki davranışın bugünkü sonucu','yardım istemenin yarattığı kırılganlık'];
const CHOICES=['gerçeği açıkça söylemek','yardım istemek veya kabul etmek','bir beklentiyi reddetmek','sorumluluğu paylaşmak','özür dilemek yerine davranışı değiştirmek','ilişkiyi eski hâline döndürmemek','bir fırsattan vazgeçmek','kendi kararının arkasında durmak','karşı tarafı dinleyip yeni koşul önermek','sessiz kalmak yerine soru sormak','başkasının yerine karar vermemek','bir vedayı ertelememek'];
const OUTCOMES=['ilişkinin sınırlarının yeniden belirlenmesi','güvenin davranışlarla yeniden kurulması','iki tarafın farklı yollar seçmesi','sorumluluğun adil biçimde paylaşılması','bir fırsatın bedelinin kabul edilmesi','karakterin kendi ihtiyacını ilk kez sahiplenmesi','eski düzenin bitip yeni bir ilişkinin başlaması','çözüm gelmese de belirsizliğin sona ermesi','birinin kararının diğerinde kalıcı iz bırakması','beklenmedik bir dayanışmanın ortaya çıkması','bir yanılgının düzeltilmesi ama sonucun silinmemesi','karakterin seçiminin sonuçlarını üstlenmesi'];
const MOTIFS=['mutfak','masa','fincan','kahve','çay','bardak','pencere','yağmur','deniz','sahil','köprü','eski ev','köy','dede','toprak','toprak kokan eller','kökler','atölye','tezgâh','sokak lambası','fotoğraf','valiz','anahtar','kapı eşiği','telefon ekranı','gece otobüsü'];
const pick=a=>a[Math.floor(Math.random()*a.length)],norm=s=>String(s||'').toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[^a-z0-9çğıöşü\s-]/gi,' ').replace(/\s+/g,' ').trim();
function read(){try{let x=JSON.parse(root.localStorage?.getItem(KEY)||'[]');return Array.isArray(x)?x.slice(-MAX):[]}catch(_){return[]}}
function write(a){try{let s=JSON.stringify(a.slice(-MAX));root.localStorage?.setItem(KEY,s);return root.localStorage?.getItem(KEY)===s}catch(_){return false}}
function create({seed={},domain='modern'}={}){
 let love=seed.isLove===true||seed.themeType==='love',i=Math.max(0,Math.min(15,Number(seed.pairIndex||1)-1)),card=(love?L:N)[i],h=read().slice(-RECENT),best=null,bestSimilarity=Infinity;
 for(let n=0;n<128;n++){
  const f=pick(F),st=pick(S),p=pick(P),e=pick(E),ev=pick(EVENTS),rel=pick(RELATIONS),co=pick(CONFLICTS),ch=pick(CHOICES),out=pick(OUTCOMES);
  const candidate={eventId:ev[0],relation:rel,conflict:co,choice:ch,outcome:out,lensId:f[0],stake:st,pov:p};
  let similarity=0;
  for(const x of h){
   let score=0;
   if(x.eventId===candidate.eventId)score+=0.24;
   if(x.relation===candidate.relation)score+=0.16;
   if(x.conflict===candidate.conflict)score+=0.16;
   if(x.choice===candidate.choice)score+=0.14;
   if(x.outcome===candidate.outcome)score+=0.10;
   if(x.lensId===candidate.lensId)score+=0.08;
   if(x.stake===candidate.stake)score+=0.07;
   if(x.pov===candidate.pov)score+=0.05;
   if(x.cardId===card[0]&&x.eventId===candidate.eventId)score+=0.12;
   if(score>similarity)similarity=score;
  }
  const tie=Math.random()*0.025,rank=similarity+tie;
  if(rank<bestSimilarity){bestSimilarity=rank;best={f,st,p,e,ev,rel,co,ch,out,sig:[card[0],ev[0],rel,co,ch,out,f[0]].join('|')}}
 }
 const novelty=Math.max(0,Math.min(100,Math.round(100-bestSimilarity*100)));
 let c={version:2,domain:domain==='traditional'?'traditional':'modern',themeType:love?'love':'non-love',theme:String(seed.theme||card[1]),category:String(seed.category||card[1]),pairIndex:i+1,cycleNumber:Number(seed.cycleNumber)||null,cardId:card[0],cardBrief:card[2],eventId:best.ev[0],event:best.ev[1],relationship:best.rel,conflict:best.co,choice:best.ch,outcome:best.out,lensId:best.f[0],lens:best.f[1],stake:best.st,pov:best.p,ending:best.e,signature:best.sig,noveltyScore:novelty};
 c.storyBrief=['HİKÂYE MERKEZİ: '+card[2],'ANA OLAY: '+c.event+'.','İNSAN İLİŞKİSİ: '+c.relationship+'.','ÇATIŞMA MEKANİZMASI: '+c.conflict+'.','İNSANİ RİSK: '+c.stake+'. Bu risk karakterin davranışını ve kararını etkilemeli.','KARAKTERİN SEÇİMİ: '+c.choice+'.','OLASI SONUÇ: '+c.outcome+'. Bu bir zorunluluk değil; olayların doğal sonucunu seç.','ANLATICI: '+c.pov+'.','ANLATI YÖNTEMİ: '+c.lens,love?'AŞK KURALI: Romantik ilişki hikâyenin merkezinde ve olayların nedenlerinden biri olmalı.':'AŞK DIŞI KURAL: Romantik ilişkiyi ana konuya dönüştürme; seçili insan meselesi merkezde kalsın.','Karakterin ne istediği, neden şimdi harekete geçtiği, hangi seçimi yaptığı ve bu seçimin neyi değiştirdiği açık olsun.'].join('\n');
 c.writerDirective=['STAGE303 STORY DIVERSITY — HUMAN EVENT, NOT DECOR.','The story concept is a starting direction, not a checklist. Keep only details that naturally belong to this specific person and event.','Do not default to domestic interiors, kitchens, tables, cups, tea, coffee, windows, rain, sea, beaches, bridges, old houses, villages, grandparent nostalgia, soil imagery or workshop props. These are not banned, but recent repetition creates a strong reason to choose a different detail unless the story causally needs it. Setting is optional.','No prop inventory, no routine diary, no profession-as-subject. Setting is optional and must emerge only when the event needs it. Do not replace a repeated object with another decorative object. Vary the underlying human event, relationship dynamic, conflict mechanism, decision and consequence.','Every verse must add a new fact, action, decision or changed understanding. Do not restate the same emotion with synonyms.','A concrete detail is justified only when it reveals character, causes an event, changes a relationship or carries necessary emotion. No prop inventory or routine diary.','Keep profession in the background unless the user explicitly asks for a profession-centered story.','Do not force reconciliation, apology, hopeful closure, sadness, metaphor or rhyme.','QUALITY PRESERVATION — NON-NEGOTIABLE. NATURALNESS AND MUSIC QUALITY ARE NON-NEGOTIABLE: natural everyday Turkish, idiomatic grammar, semantic clarity, believable character behavior, singable syllable flow, vocal phrasing and a distinctive memorable chorus. Rhyme never outranks meaning. Let primary Music DNA control poetic intensity and musical language; secondary tags remain layers.','EDITORIAL AND SONGWRITING QUALITY IS A HARD, HIGHER-PRIORITY INVARIANT. Stage303 is permitted to diversify story concepts only; it must never replace, weaken, bypass, reorder or override the established lyric-writing engine or editorial-quality engine. Preserve the full existing songwriting standards and every independent editorial scoring dimension with its existing strict calibration: natural idiomatic Turkish, grammar and semantic clarity, believable human voice, coherent narrative, emotional credibility, original and memorable hook/chorus, rhyme only when natural, genre-appropriate poetic intensity, syllable/stress/meter and singable vocal flow, section-to-section progression, selected primary Music DNA and instrumental/vocal identity. Story novelty is never a reason to accept awkward, forced, generic, incoherent or musically unsingable lyrics. Preserve existing scoring thresholds, score independence, calibrated Music Fit, editorial diagnostics, natural word substitution and user-selected-section Gemini editing. Do not lower quality thresholds, add generation gates, reject initial low-scoring drafts, add API calls or trigger full-song automatic rewrites. The story engine may supply a concept and cooldown guidance only; the existing lyric and editorial systems retain final authority over the words and their quality.','Each verse advances the same story; the chorus expresses its central human truth in a memorable, singable way.','STAGE303 CONCEPT:\n'+c.storyBrief,'Do not output this plan separately. Write Suno lyrics in the existing output format.'].join('\n\n');
 return c
}
function guidance(){
 const h=read().slice(-12),counts=new Map();
 for(const x of h){const lyric=norm(x.lyricsSignature||'');for(const motif of MOTIFS){const m=norm(motif);if(m&&lyric.includes(m))counts.set(motif,(counts.get(motif)||0)+1)}}
 const repeated=[...counts.entries()].filter(([,n])=>n>=2).sort((a,b)=>b[1]-a[1]).slice(0,10).map(([m,n])=>m+' ('+n+')');
 const recent=h.slice(-8).map(x=>[x.eventId,x.relation,x.conflict,x.choice].filter(Boolean).join(' / ')).filter(Boolean);
 return ['STAGE303 CROSS-SONG MEMORY: '+h.length+' recent successful automatic songs are stored.','RECENT STORY PATTERNS: '+(recent.join(' || ')||'none')+'. Do not reproduce the same event-conflict-choice combination by changing only names or locations.','REPEATED CONCRETE MOTIFS IN RECENT SONGS: '+(repeated.join(', ')||'none detected')+'. Treat these as soft cooldowns, not absolute bans; use only when causally necessary and specific to the story.','Choose a different human action, relationship dynamic or decision before choosing scenery. Do not add substitute props merely to create novelty.'].join('\n')
}
function remember({concept,lyrics,title=''}={}){
 if(!concept||!String(lyrics||'').trim())return false;
 let a=read();
 if(a.some(x=>x.signature===concept.signature&&x.title===title))return true;
 a.push({signature:concept.signature,cardId:concept.cardId,eventId:concept.eventId,relation:concept.relationship,conflict:concept.conflict,choice:concept.choice,outcome:concept.outcome,lensId:concept.lensId,stake:concept.stake,pov:concept.pov,themeType:concept.themeType,theme:concept.theme,title:String(title||'').slice(0,120),lyricsSignature:norm(String(lyrics).slice(0,5000)).slice(0,1200),savedAt:Date.now()});
 return write(a)
}
function clear(){try{root.localStorage?.removeItem(KEY);return true}catch(_){return false}}
root.MelodyDnaStage302StoryEngine={version:VERSION,key:KEY,create,read,write,remember,guidance,clear,nonLoveCardCount:N.length,loveCardCount:L.length,lensCount:F.length,eventCount:EVENTS.length,motifCount:MOTIFS.length};if(typeof module!=='undefined'&&module.exports)module.exports=root.MelodyDnaStage302StoryEngine;
})(typeof window!=='undefined'?window:globalThis);
