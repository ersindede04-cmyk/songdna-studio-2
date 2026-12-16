/* MelodiDNA Stage318 — unified story loop with narrative-form and emotional-register diversity. */
(function(root){'use strict';
 const KEY='melodydna_stage315_editorial_story_v1',VERSION=2,MAX=64;
 const AREAS={
  love:[
   ['first-meeting','İlk karşılaşma ve merak'],['mutual-love','Karşılıklı sevgi ve yakınlık'],['passion','Tutku ve çekim'],['reunion','Kavuşma ve yeniden buluşma'],['distance','Uzak mesafe ve zaman'],['separation','Ayrılık ve kopuş'],['trust','Güven ve sadakat'],['jealousy','Kıskançlık ve güvensizlik'],['forbidden','İmkânsız veya engellenmiş aşk'],['secret-love','Gizli aşk ve söylenemeyenler'],['unrequited','Karşılıksız sevgi'],['wrong-time','Yanlış zaman ve kaçırılmış fırsat'],['forgiveness','Barışma ve affetme'],['relationship-growth','İlişkide dönüşüm ve olgunlaşma'],['shared-life','Birlikte büyümek ve ortak hayat'],['commitment','Evlilik ve bağlılık'],['love-freedom','Aşk ve özgürlük dengesi'],['family-pressure','Aile ve çevrenin etkisi'],['generational-love','Kuşaklar arası aşk hikâyeleri'],['love-after-loss','Yas ve kayıp sonrası sevgi'],['later-life-love','İkinci bahar ve geç yaşta aşk'],['digital-intimacy','Dijital çağda yakınlık'],['power-imbalance','Güç dengesi ve eşitsizlik'],['sacrifice','Fedakârlık ve bedel'],['love-triangle','Aşk üçgeni ve rekabet'],['second-chance','Yeniden başlayan ilişki'],['identity-after-love','Aşkın bitişinden sonra kimlik'],['lonely-together','Birlikteyken yalnız hissetmek'],['turning-moment','İlişkiyi değiştiren küçük dönüm anları'],['moral-choice','Aşk ve ahlaki seçim'],['cross-cultural-love','Kültürler ve yaşam tarzları arasında aşk'],['playful-love','Aşkın neşesi, oyunu ve hafifliği']
  ],
  nonLove:[
   ['family-generations','Aile bağı ve kuşaklar'],['friendship','Dostluk ve yoldaşlık'],['loss-grief','Kayıp ve yas'],['migration','Göç ve yer değiştirme'],['belonging','Aidiyet ve kökler'],['identity','Kendini bulma ve kimlik'],['freedom','Özgürlük ve bağımsızlık'],['justice','Adalet ve haksızlık'],['solidarity','Toplumsal dayanışma'],['economic-pressure','Yoksulluk ve ekonomik baskı'],['labor','Emek ve görünmeyen katkı'],['ambition','Hayal ve hedef peşinde gitmek'],['success-cost','Başarı ve bedeli'],['failure-resilience','Başarısızlık ve yeniden ayağa kalkma'],['conscience','Vicdan ve ahlaki ikilem'],['regret-repair','Pişmanlık ve telafi'],['courage','Cesaret ve korkuyla yüzleşme'],['aging-time','Zaman ve yaş alma'],['childhood-memory','Çocukluk ve hafıza'],['caregiving','Ebeveynlik ve bakım sorumluluğu'],['sibling-fracture','Kardeşlik ve aile içi kırılma'],['faith-meaning','İnanç, anlam ve manevi arayış'],['nature','Doğa ve insanın yeri'],['social-change','Toplumsal değişim ve kuşak çatışması'],['digital-life','Teknoloji ve dijital yalnızlık'],['crisis','Savaş, kriz ve belirsizlik'],['reconciliation','Barış ve uzlaşma'],['leadership','Liderlik ve sorumluluk'],['competition','Rekabet ve hırs'],['creative-struggle','Sanat, üretim ve yaratıcı mücadele'],['collective-memory','Toplumsal hafıza ve ortak geçmiş'],['humor-small-wins','Mizah, hayatın absürtlüğü ve küçük zaferler']
  ]
 };
 const AXES={
  event:['Bir kararın geri alınamaz sonucu','Saklanan bir gerçeğin ortaya çıkması','Beklenmedik bir karşılaşma','Kaçırılmak üzere olan bir fırsat','Bir sorumluluğun beklenmedik biçimde üstlenilmesi','Yanlış anlaşılmanın büyümesi veya çözülmesi','Bir yüzleşme','Bir dayanışma eylemi','Tutulan ya da bozulan bir söz','Bir sınır koyma anı','Bir yolculuk veya dönüş','Alışılmış düzeni değiştiren gelişme'],
  relation:['İki kardeş','Ebeveyn ve yetişkin çocuk','Uzun süreli arkadaşlar','Yeni tanışan iki insan','Romantik partnerler','Eski partnerler','Farklı kuşaklardan iki insan','Bir ekip ve içindeki tek kişi','Komşular veya aynı topluluktakiler','Bir insanın kendi iç çatışması','Birbirine borçlu hisseden iki insan','Bir topluluk ve tek bir tanık'],
  conflict:['Söylenmeyen beklentiler','Eşit dağılmayan sorumluluk','Güven ile kontrol arasındaki çizgi','Zamanlama ve öncelik çatışması','Başarı ile bağlılık arasındaki gerilim','Yanlış anlaşılmış bir niyet','İki meşru ihtiyacın çarpışması','Verilen söz ile değişen koşullar','Kabul görmek ile kendin olmak arasındaki seçim','Bir kararın başkasına yüklediği bedel','Geçmiş davranışın bugünkü sonucu','Yardım istemenin yarattığı kırılganlık'],
  choice:['Gerçeği açıkça söylemek','Yardım istemek veya kabul etmek','Bir beklentiyi reddetmek','Sorumluluğu paylaşmak','Davranışı değiştirerek özür dilemek','İlişkiyi eski hâline döndürmemek','Bir fırsattan vazgeçmek','Kendi kararının arkasında durmak','Yeni koşullar önermek','Sessiz kalmak yerine soru sormak','Başkasının yerine karar vermemek','Bir vedayı ertelememek'],
  pov:['Birinci tekil anlatıcı','İkinci kişiye doğrudan seslenen anlatıcı','Üçüncü kişi gözlemci','Olayın içindeki sınırlı tanık','İki karakter arasında dönüşümlü bakış','Topluluk içinden çoğul anlatıcı','Geçmişteki kendine seslenen anlatıcı','Olaydan sonra geriye bakan anlatıcı'],
  arc:['Meraktan kabullenişe','Öfkeden kararlılığa','Korkudan cesarete','Yanılgıdan farkındalığa','Güvenden kuşkuya veya yeniden güvene','Kayıptan yeni bir sorumluluğa','Gururdan kırılganlığa','Belirsizlikten net bir seçime','Neşeden buruk bir anlayışa','Yalnızlıktan dayanışmaya'],
  atmosphere:['Sıcak ve oyunbaz','Gerilimli ve belirsiz','Umutlu ama ölçülü','Öfkeli ve kararlı','Kırılgan ve içten','Gururlu ve meydan okuyan','Şefkatli ve sakin','Meraklı ve keşif duygulu','Özgürleştirici','Buruk ve ironik','Coşkulu ve ortak','Dingin ama duygusal açıdan yoğun'],
  ending:['Çözülme ve yeni denge','Açık uçlu ama duygusu tamamlanan son','Kabulleniş','Yeni bir başlangıç','Seçimin bedelini üstlenme','Uzlaşma','Farklı yollara ayrılma','Gerçeği öğrenme','Yeni bir sorumluluk','Umudu bilinçli seçme','İlk sahnenin anlamını değiştiren kapanış','Küçük bir davranışla başlayan kalıcı değişim'],
  mechanism:[],
  narrativeMode:['Olayın içinden ilerleyen sahne anlatımı','Bir karakteri davranışlarıyla tanıtan portre','Ahlaki ikilem ve zor seçim','Beklenmedik bilgiyle yön değiştiren anlatı','Yolculuk veya geçiş anı','Diyalog ve karşılıklı yüzleşme','Bir topluluğun içinden çoğul anlatım','Mizah veya küçük bir ters köşe','Ortak bir başarının çevresindeki insan hikâyesi','Tek bir ana odaklanan şiirsel kesit','Bir sözün veya kararın sonuçlarını izleyen anlatı','Gözlemci anlatıcıyla açılan gündelik hayat sahnesi'],
  emotionalRegister:['Merak ve keşif','Neşe ve hafiflik','Oyunbazlık ve mizah','Şefkat ve yakınlık','Gurur ve özsaygı','Cesaret ve kararlılık','Dayanışma ve güven','Hayret ve hayranlık','Öfke ve adalet duygusu','Hüzün ve özlem','Buruk mizah ve kabulleniş','Sakinlik ve iç huzur'],
  dramaticMovement:['Bir gerçeğin fark edilmesi','Bir beklentinin tersine dönmesi','Bir kararın uygulanması','Bir ilişkinin yeni koşullarla kurulması','Bir sorumluluğun paylaşılması','Bir engelin birlikte aşılması','Bir yanlışın telafi edilmesi','Bir başarının bedelinin görülmesi','Bir çatışmanın beklenmedik biçimde çözülmesi','Bir karakterin fikrini değiştirmesi','Bir anın giderek büyümesi','Sonucu açık bırakılan anlamlı bir seçim']
 };
 const MECHANISMS={
  love:[
   'Bir fırsat iki kişinin gelecek planlarını aynı anda değiştirir; ikisi de diğerinin önceliğini varsaymak yerine ilk kez açıkça konuşur.',
   'Aynı ortak anıyı iki kişi farklı hatırlar; anlaşmazlık, o günden beri ayrı ayrı taşıdıkları fedakârlıkları açığa çıkarır.',
   'Birinin başarısı ilişkide görünmeyen emeği görünür kılar; takdir, kıskançlık ve ortaklık yeniden konuşulur.',
   'Beklenmedik bir sorumluluk çiftin kurduğu planı bozar; mesele kimin haklı olduğu değil, yükün nasıl paylaşılacağıdır.',
   'Bir sınır ilk kez açıkça dile getirilir; ilişkinin devamı, diğer kişinin bu sınıra davranışlarıyla saygı göstermesine bağlıdır.',
   'Eski iki partner bir başkasına yardım etmek için aynı yerde buluşur; geçmişi tekrarlamak yerine bugünkü niyetlerini netleştirir.',
   'Bir kutlama günü, başarıya ulaşmanın görünmeyen bedelini ortaya çıkarır; sevinç ile kırgınlık aynı anda yaşanır.',
   'İki kişi aynı gelecek kararını birbirinden habersiz ertelemiştir; karşılaşınca fedakârlık değil, dürüst bir ortak plan seçerler.',
   'Bir özür beklenirken beklenmedik bir soru sorulur; konuşmanın yönü suçlamadan gerçek ihtiyaca döner.',
   'Bir davet, iki kişiyi artık istemedikleri eski rollere çağırır; birlikte görünmek yerine kendi koşullarını belirlerler.',
   'Birinin sessiz desteği yanlış anlaşılır; niyet açıklanınca sevgi sözüyle değil, somut bir davranışla sınanır.',
   'Yeniden başlama ihtimali doğar ama eski düzenin aynen dönmeyeceği kabul edilmeden karar verilemez.'
  ],
  nonLove:[
   'Herkesin önünde başarı yanlış kişiye yazılır; bunu düzeltebilecek tek tanık susmakla konuşmak arasında seçim yapar.',
   'Kardeşler ortak bir bakım sorumluluğunu paylaşmak zorunda kalır; eski roller yerine gerçek imkânlarını ilk kez masaya koyarlar.',
   'Eski bir mentor bu kez yetiştirdiği kişiden yardım ister; güç dengesi değişince saygının neye dayandığı görünür olur.',
   'Bir topluluk kuralı korumakla zor durumdaki bir kişiye istisna tanımak arasında kalır; kararın bedelini biri üstlenir.',
   'Yıllar önce başkasının hatasını üstlenen biri, benzer bir olay tekrarlandığında gerçeği söylemeyi seçer.',
   'Bir ekipte herkes aynı kişiden karar bekler; o kişi yetkiyi paylaşmadan sorunun çözülemeyeceğini fark eder.',
   'Bir rakip başarısız olduğunda kazanan ona yardım teklif eder; teklifin merhamet mi, eşit ortaklık mı olduğu davranışla anlaşılır.',
   'Yetişkin bir çocuk kendi kararını açıklar; ebeveynin sevgisi, kararı onaylamadan da yanında durabilip duramayacağıyla ölçülür.',
   'Uzun süre ortada olmayan biri geri döner; açıklama yapmak yerine üstlendiği bir sorumlulukla güveni yeniden kurmaya çalışır.',
   'Birinin emeği başkasının adıyla anılır; sessizce kabullenmek yerine hakkını ararken başkalarının emeğini de görünür kılar.',
   'Bir lider ayrılmadan önce yetkisini tek kişiye bırakmak yerine ekibe dağıtır; kontrolü bırakmanın sonuçları ortaya çıkar.',
   'İki eski dost yıllar önce verdikleri sözü bugünkü koşullara göre yeniden yorumlamak zorunda kalır.'
  ]
 };
 const RELATIONS={love:['birbirine yaklaşan iki insan','romantik partnerler','eski partnerler','uzun süreli bir çift','yeni başlayan bir ilişki','gizli bir ilişki yaşayan iki insan','farklı yaşam koşullarındaki iki sevgili','yeniden güven kurmaya çalışan iki partner','birbirinin hayallerine alan açan iki insan','uzak mesafedeki bir çift','geç yaşta birbirini bulan iki insan','birbirini sevdiği hâlde farklı seçimlerle karşılaşan iki insan'],nonLove:['kardeşler','ebeveyn ve yetişkin çocuk','uzun süreli arkadaşlar','yeni tanışan iki insan','farklı kuşaklardan iki insan','bir ekip ve içindeki tek kişi','komşular veya aynı topluluktaki kişiler','bir insanın kendi iç çatışması','birbirine borçlu hisseden iki insan','bir topluluk ve tek bir tanık','usta ve yetişen genç','rakip iki insan']};
 const norm=s=>String(s||'').toLocaleLowerCase('tr').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/ı/g,'i').replace(/[^a-z0-9çğıöşü\s-]/gi,' ').replace(/\s+/g,' ').trim();
 const pick=a=>a[Math.floor(Math.random()*a.length)];
 function read(){try{const saved=root.localStorage?.getItem(KEY);if(saved){const x=JSON.parse(saved);return {version:VERSION,lastCategory:x.lastCategory==='love'||x.lastCategory==='nonLove'?x.lastCategory:null,items:Array.isArray(x.items)?x.items.slice(-MAX):[]}}const legacy=JSON.parse(root.localStorage?.getItem('songdna_story_diversity_v2')||'{}');const count=Number.isInteger(legacy.cycleCount)&&legacy.cycleCount>=0?legacy.cycleCount:(Array.isArray(legacy.items)?legacy.items.length:0);const lastCategory=count===0?null:(count%2===1?'nonLove':'love');const items=Array.isArray(legacy.items)?legacy.items.slice(-MAX).map(x=>({category:x.themeType==='love'?'love':'nonLove',areaId:x.categoryId||'legacy',area:x.theme||x.topic||'Önceki üretim',custom:false,axes:{event:x.trigger||'',relation:x.role||'',conflict:x.conflict||'',choice:x.turn||'',pov:x.narrativeForm||'',arc:x.emotionalMode||'',atmosphere:x.emotionalMode||'',ending:x.ending||''}})):[];return {version:VERSION,lastCategory,items}}catch(_){return {version:VERSION,lastCategory:null,items:[]}}}
 function write(state){try{const value=JSON.stringify({version:VERSION,lastCategory:state.lastCategory,items:state.items.slice(-MAX)});root.localStorage?.setItem(KEY,value);return root.localStorage?.getItem(KEY)===value}catch(_){return false}}
 function classify(text){const t=norm(text);if(/ask disi|romantik olmayan|iliski disi|sevgiden bagimsiz|love free/.test(t))return 'nonLove';if(/ask|sevda|sevgili|sevgilim|iliski|romantik|asik|asigim|opucuk|kavus|ayril|kalbim|eski sevgili|partner|esim|esimle|esime|love|lover|romance/.test(t))return 'love';return 'nonLove'}
 function nextCategory(state){return state.lastCategory==='love'?'nonLove':'love'}
 function similarity(a,b){
  const weights={event:1,relation:1,conflict:1.5,choice:1.5,pov:1,arc:1,atmosphere:.5,ending:.8,mechanism:2.5,narrativeMode:2.2,emotionalRegister:1.6,dramaticMovement:1.7};
  let same=0,total=0;
  for(const [k,w] of Object.entries(weights)){total+=w;if(a?.axes?.[k]&&a.axes[k]===b?.axes?.[k])same+=w}
  if(a?.areaId&&a.areaId===b?.areaId){same+=1.5;total+=1.5}
  return same/Math.max(1,total)
 }
 function prepare({userRequest='',explicitCategory=''}={}){
  const state=read(),custom=!!String(userRequest||'').trim();
  const category=(explicitCategory==='love'||explicitCategory==='nonLove')?explicitCategory:(custom?classify(userRequest):nextCategory(state));
  const areas=AREAS[category],recent=state.items.slice(-MAX),noveltyHistory=recent.slice(-30);
  const used=new Set(recent.filter(x=>!x.custom&&x.category===category).map(x=>x.areaId));
  const unused=areas.filter(x=>!used.has(x[0]));
  const areaPool=unused.length?unused:areas;
  let chosen=null,best=Infinity;
  const loopCooldown=recent.slice(-5);
  const loopAxes=new Set(['narrativeMode','emotionalRegister','dramaticMovement']);
  for(let i=0;i<100;i++){
   let area=pick(areaPool);const axes={};for(const [k,v] of Object.entries(AXES)){
    const pool=k==='relation'?RELATIONS[category]:k==='mechanism'?MECHANISMS[category]:v;
    if(loopAxes.has(k)){
     const used=new Set(loopCooldown.map(item=>item.axes&&item.axes[k]).filter(Boolean));
     const fresh=pool.filter(value=>!used.has(value));
     axes[k]=pick(fresh.length?fresh:pool);
    }else axes[k]=pick(pool);
   }
   let score=0;for(const old of noveltyHistory){const s=similarity({areaId:area[0],axes},old);if(s>score)score=s}
   score+=Math.random()*0.015;
   if(score<best){best=score;chosen={area,axes}}
  }
  const area=custom?null:chosen.area,axes=custom?{}:chosen.axes;
  const areaText=area?area[1]:'Kullanıcının kendi hikâye fikri';
  const writerBrief=custom
   ?'USER STORY OVERRIDE: Kullanıcının verdiği hikâye ve yaratıcı niyet tek otoritedir. Otomatik tema, anlatım biçimi veya olay tasarımıyla değiştirme. Yalnızca kullanıcının fikrini doğal, tutarlı ve şarkıya uygun biçimde geliştir. Tema kategorisi: '+(category==='love'?'AŞK':'AŞK DIŞI')+'.'
   :'THEME: '+(category==='love'?'AŞK':'AŞK DIŞI')+'. '+(category==='love'?'AŞK KURALI: Romantik ilişki hikâyenin merkezinde ve olayların nedenlerinden biri olmalı. ':'AŞK DIŞI KURALI: Romantik ilişki ana konuya dönüşmemeli; seçilen insan deneyimi merkezde kalmalı. ')+'CREATIVE TERRITORY: '+areaText+'. OPTIONAL STORY LOOP: FORM: '+axes.narrativeMode+' | FEELING: '+axes.emotionalRegister+' | MOVEMENT: '+axes.dramaticMovement+'. STORY MATERIAL: EVENT: '+axes.event+' | RELATION: '+axes.relation+' | CONFLICT: '+axes.conflict+' | CHOICE: '+axes.choice+' | POV: '+axes.pov+' | ARC: '+axes.arc+' | MECHANISM: '+axes.mechanism+'. These are brief creative cues, not a checklist or fixed plot. Choose only what genuinely fits; invent specific people and believable behaviour. Do not default to silence, distance, regret, separation or acceptance when another emotional movement fits better.';
  return {version:VERSION,category,themeType:category==='love'?'love':'non-love',areaId:area?.[0]||'user-defined',area:areaText,axes,custom,writerBrief,noveltyScore:Math.max(0,Math.min(100,Math.round((1-best)*100)))};
 }
 function commit({selection,title='',lyrics='',userRequest=''}={}){
  if(!selection||!String(lyrics||'').trim())return false;
  const state=read();const item={category:selection.category,areaId:selection.areaId,area:selection.area,axes:selection.axes||{},title:String(title||'').slice(0,120),brief:selection.writerBrief.slice(0,700),custom:!!userRequest,savedAt:Date.now()};
  state.items.push(item);state.items=state.items.slice(-MAX);state.lastCategory=selection.category;return write(state);
 }
 function guidance(selection){
  const s=selection||prepare({}),h=read().items.slice(-3);
  const recent=h.map((x,i)=>{
   const a=x.axes||{};
   const parts=[a.narrativeMode&&('form='+String(a.narrativeMode).slice(0,18)),a.emotionalRegister&&('feel='+String(a.emotionalRegister).slice(0,14)),a.dramaticMovement&&('move='+String(a.dramaticMovement).slice(0,18))].filter(Boolean);
   return (i+1)+') '+(x.category==='love'?'love':'non-love')+' '+parts.join(', ');
  }).filter(Boolean).join(' | ');
  return ('CURRENT: '+(s.category==='love'?'LOVE':'NON-LOVE')+'. Soft hint; recent selected directions (lyric use unknown): '+(recent||'none')+'. Vary form and feeling, not props. Never force novelty, override the brief or ban objects; preserve genre-required hooks and repetition. Unused suggestions are not confirmed repetitions.').slice(0,480)
 }
 function reset(){try{root.localStorage?.removeItem(KEY);return true}catch(_){return false}}
 const api={version:VERSION,key:KEY,areas:AREAS,axes:AXES,read,write,prepare,commit,guidance,classify,nextCategory,similarity,reset,areaCounts:{love:AREAS.love.length,nonLove:AREAS.nonLove.length},mechanismCounts:{love:MECHANISMS.love.length,nonLove:MECHANISMS.nonLove.length},storyLoopAxes:['narrativeMode','emotionalRegister','dramaticMovement'],storyLoopCooldown:5};
 root.MelodyDnaEditorialStoryEngine=api;if(typeof module!=='undefined'&&module.exports)module.exports=api;
})(typeof window!=='undefined'?window:globalThis);
