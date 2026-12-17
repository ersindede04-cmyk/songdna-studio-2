"use strict";

/* Stage300 unified lexical selector. The same API is used by Stage288:
 * retrieveLexicalPacket({ musicDNA, requestText, region, tradition, limit }).
 * Expressions are optional hints, never mandatory lyric tokens.
 */
const RAW_LIBRARIES = {
  "anadolu-halk-ozanlik.json": require("./anadolu-halk-ozanlik.json"),
  "turk-sanat-muzigi-gufte.json": require("./turk-sanat-muzigi-gufte.json"),
  "turk-arabesk-duygu.json": require("./turk-arabesk-duygu.json"),
  "turk-yasayan-gunluk-dil.json": require("./turk-yasayan-gunluk-dil.json"),
  "turk-halk-muzigi-soz-varligi.json": require("./turk-halk-muzigi-soz-varligi.json"),
  "turk-halk-karacaoglan-profili.json": require("./turk-halk-karacaoglan-profili.json"),
  "turk-halk-alevi-bektasi-deyis.json": require("./turk-halk-alevi-bektasi-deyis.json"),
  "turk-halk-mahzuni-toplumsal-dil.json": require("./turk-halk-mahzuni-toplumsal-dil.json"),
  "turk-halk-modern-turku-dili.json": require("./turk-halk-modern-turku-dili.json"),
  "turk-halk-yoresel-agiz-sozvarligi.json": require("./turk-halk-yoresel-agiz-sozvarligi.json"),
  "turk-halk-hatayi-soz-varligi.json": require("./turk-halk-hatayi-soz-varligi.json"),
  "turk-halk-pir-sultan-abdal-sozvarligi.json": require("./turk-halk-pir-sultan-abdal-sozvarligi.json"),
  "turk-halk-asik-veysel-soz-varligi.json": require("./turk-halk-asik-veysel-soz-varligi.json"),
  "turk-halk-abdullah-papur-soz-varligi.json": require("./turk-halk-abdullah-papur-soz-varligi.json"),
  "turk-halk-ozan-arif-soz-varligi.json": require("./turk-halk-ozan-arif-soz-varligi.json"),
  "turk-arabesk-duygu-ek-kutuphanesi.json": require("./turk-arabesk-duygu-ek-kutuphanesi.json"),
  "turk-sanat-muzigi-gufte-ek-kutuphanesi.json": require("./turk-sanat-muzigi-gufte-ek-kutuphanesi.json"),
  "turk-modern-pop-sozluk.json": require("./turk-modern-pop-sozluk.json"),
  "turk-modern-hiphop-rap-sozluk.json": require("./turk-modern-hiphop-rap-sozluk.json"),
  "turk-modern-trap-sozluk.json": require("./turk-modern-trap-sozluk.json"),
  "turk-duygusal-trap-melodic-rap-sozluk.json": require("./turk-duygusal-trap-melodic-rap-sozluk.json"),
  "turk-modern-rock-sozluk.json": require("./turk-modern-rock-sozluk.json"),
  "turk-dance-pop-sozluk.json": require("./turk-dance-pop-sozluk.json"),
  "turk-house-sozluk.json": require("./turk-house-sozluk.json"),
  "turk-afro-house-sozluk.json": require("./turk-afro-house-sozluk.json"),
  "turk-elektronik-muzik-sozluk.json": require("./turk-elektronik-muzik-sozluk.json")
};

function normalize(value) {
  return String(value || "").toLocaleLowerCase("tr-TR").normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "").replace(/ı/g, "i")
    .replace(/[^a-z0-9\s-]/g, " ").replace(/\s+/g, " ").trim();
}
function normalizeLibrary(library, key) {
  const fallbackTags = Array.isArray(library.genreProfiles) ? library.genreProfiles : [];
  return (library.records || []).map(record => ({
    ...record,
    themes: Array.isArray(record.themes) ? record.themes : (record.emotion || []),
    traditions: Array.isArray(record.traditions) && record.traditions.length ? record.traditions : fallbackTags,
    register: record.register || "living",
    language: record.language || "tr",
    function: record.function || "lexical",
    provenance: record.provenance || "curated-guidance",
    source: record.source || (record.sourceRefs || library.researchBasis || []).join("; "),
    usageGuidance: record.usageGuidance || ""
  }));
}
const LIBRARIES = Object.fromEntries(Object.entries(RAW_LIBRARIES).map(([key, value]) => [key, normalizeLibrary(value, key)]));

const THEME_TERMS = {
  ask:["aşk","sevda","sevgili","romantik","flört","kalp","ilişki","love"],
  hasret:["hasret","gurbet","yolunu gözlemek","özlem"],
  aile:["aile","anne","annem","baba","babam","çocuk","evlat","kardeş"],
  hayat_mucadelesi:["hayat mücadelesi","geçim derdi","ekmek kavgası","alın teri","işsizlik","emek"],
  adalet:["adalet","hak aramak","hak arıyorum","eşitsizlik","haksızlık"],
  ozlem:["özlem","özledim","hasret","gurbet","beklemek","bekliyorum","geri dön","miss you"],
  kirginlik:["kırgın","incin","sitem","vefasız","ihanet","güvenim","hayal kırıklığı"],
  yalnizlik:["yalnız","tek başıma","kimsem yok","yalnızlık","solitude"],
  umut:["umut","yeniden","başlamak","iyileş","toparlan","gelecek"],
  ozgurluk:["özgür","kurtul","kaçmak","bağımsız","zincir","kendi yolum"],
  isyan:["isyan","başkaldır","haksızlık","adaletsiz","baskı","öfke","itiraz"],
  ozsaygi:["özsaygı","kendime değer","kendim olmak","gurur","onur"],
  heyecan:["heyecan","kıpır","çekim","ilk görüş","flört"],
  nese:["neşe","mutlu","gülmek","kahkaha","eğlen"],
  cosku:["coşku","enerji","dans","ritim","hareket","parti","gece"],
  huzur:["huzur","sakin","dingin","nefes","rahatla"],
  kaygi:["kaygı","endişe","korku","overthinking","panik"],
  pismanlik:["pişman","keşke","hata","özür"],
  guven:["güven","sadakat","sözünü tut","ihanet","respect"],
  mucadele:["mücadele","emek","çalış","geçim","hak","başarı","kendimi kanıt"],
  kimlik:["kimliğim","kendim","duruş","tarzım","çizgim"],
  gece:["gece","tonight","all night","sabah"],
  dans:["dans","beat","groove","hareket","beden"]
};
function containsTerm(text, term) {
  const needle = normalize(term);
  if (!needle) return false;
  return needle.length <= 3 ? text.split(" ").includes(needle) : text.includes(needle);
}
function detectThemes(requestText) {
  const text = normalize(requestText);
  const selected = new Map();
  for (const [theme, terms] of Object.entries(THEME_TERMS)) {
    if (terms.some(term => containsTerm(text, term))) selected.set(normalize(theme), theme);
  }
  // Include the actual labels used by all genre libraries, not only the
  // initial shared emotion taxonomy. This keeps retrieval useful for themes
  // such as belonging, confidence, curiosity, solidarity and transformation.
  const knownLabels = new Set(
    Object.values(LIBRARIES).flat().flatMap(record => record.themes || [])
  );
  for (const label of knownLabels) {
    if (containsTerm(text, label)) selected.set(normalize(label), label);
  }
  return [...selected.values()];
}
function detectGenre(musicDNA, requestText) {
  const primary = normalize(musicDNA);
  const text = primary || normalize(requestText);
  if (!text) return null;
  // Explicit modern primary identities precede broad traditional/folk tags.
  if (/afro house|afro-house/.test(text)) return "afroHouse";
  if (/emotional trap|duygusal trap|melodic trap|cloud rap/.test(text)) return "melodicTrap";
  if (/modern trap|dark trap|uk drill|turkish drill|\bdrill\b|\btrap\b/.test(text)) return "trap";
  if (/hip hop|hip-hop|hiphop|boom bap|\brap\b/.test(text)) return "rap";
  if (/dance pop|dance-pop/.test(text)) return "dancePop";
  if (/deep house|melodic house|organic house|\bhouse\b/.test(text)) return "house";
  if (/electronic|techno|trance|edm|electronica|progressive house/.test(text)) return "electronic";
  if (/rock|metal|punk|alternative rock|indie rock/.test(text)) return "rock";
  if (/turkish pop|türkçe pop|turkce pop|slow pop|melodic pop|contemporary pop|\bpop\b/.test(text)) return "pop";
  if (/fantezi|fantazi/.test(text)) return "fantezi";
  if (/turkish arabesk|türk arabesk|\barabesk\b/.test(text)) return "arabesk";
  if (/turkish classical|classical turkish|turkish art music|turk sanat muzigi|turk klasik muzigi|\btsm\b|makam|güfte|gufte/.test(text)) return "tsm";
  if (/turkish folk|anatolian folk|turk halk muzigi|türk halk müziği|\bthm\b|zeybek|karadeniz|bozlak|deyiş|deyis|nefes|ozan|âşık|asik/.test(text)) return "folk";
  return null;
}
function detectFolkProfile(tradition="", requestText="", region="") {
  const text = normalize([tradition, requestText, region].join(" "));
  if (/asik veysel|aşık veysel/.test(text)) return "asikVeysel";
  if (/abdullah papur|papur/.test(text)) return "abdullahPapur";
  if (/ozan arif|arif sirin|arif şirin/.test(text)) return "ozanArif";
  if (/hatayi/.test(text)) return "hatayi";
  if (/pir sultan/.test(text)) return "pirSultan";
  if (/alevi|bektasi|deyis|nefes|semah|cem/.test(text)) return "aleviBektasi";
  if (/karacaoglan/.test(text)) return "karacaoglan";
  if (/mahzuni|mahzunî/.test(text)) return "mahzuni";
  if (/modern turku|modern folk|cagdas turku|çağdaş türkü/.test(text)) return "modernTurku";
  if (/yoresel|yöresel|regional folk|ege|karadeniz|rumeli|toros|ic anadolu|iç anadolu|dogu anadolu|doğu anadolu/.test(text)) return "regional";
  return null;
}
const FOLK_PROFILE_TAGS = {
  karacaoglan:["karacaoglan"],
  aleviBektasi:["alevi-bektasi","deyis","nefes"],
  hatayi:["hatayi"],
  pirSultan:["pir-sultan-abdal"],
  mahzuni:["mahzuni"],
  asikVeysel:["asik-veysel"],
  abdullahPapur:["abdullah-papur"],
  ozanArif:["ozan-arif"],
  modernTurku:["modern-turku","contemporary-folk"],
  regional:["regional-folk"]
};
const FOLK_PROFILE_GROUPS = {
  karacaoglan:["turk-halk-karacaoglan-profili.json"],
  aleviBektasi:["turk-halk-alevi-bektasi-deyis.json"],
  hatayi:["turk-halk-alevi-bektasi-deyis.json","turk-halk-hatayi-soz-varligi.json"],
  pirSultan:["turk-halk-alevi-bektasi-deyis.json","turk-halk-pir-sultan-abdal-sozvarligi.json"],
  mahzuni:["turk-halk-mahzuni-toplumsal-dil.json"],
  asikVeysel:["turk-halk-asik-veysel-soz-varligi.json"],
  abdullahPapur:["turk-halk-abdullah-papur-soz-varligi.json"],
  ozanArif:["turk-halk-ozan-arif-soz-varligi.json"],
  modernTurku:["turk-halk-modern-turku-dili.json"],
  regional:["turk-halk-yoresel-agiz-sozvarligi.json"]
};
const GROUPS = {
  common:["turk-yasayan-gunluk-dil.json"],
  pop:["turk-modern-pop-sozluk.json"],
  rap:["turk-modern-hiphop-rap-sozluk.json"],
  trap:["turk-modern-trap-sozluk.json"],
  melodicTrap:["turk-duygusal-trap-melodic-rap-sozluk.json"],
  rock:["turk-modern-rock-sozluk.json"],
  dancePop:["turk-dance-pop-sozluk.json","turk-modern-pop-sozluk.json"],
  house:["turk-house-sozluk.json"],
  afroHouse:["turk-afro-house-sozluk.json","turk-house-sozluk.json"],
  electronic:["turk-elektronik-muzik-sozluk.json","turk-house-sozluk.json"],
  folk:["anadolu-halk-ozanlik.json","turk-halk-muzigi-soz-varligi.json"],
  tsm:["turk-sanat-muzigi-gufte.json","turk-sanat-muzigi-gufte-ek-kutuphanesi.json"],
  arabesk:["turk-arabesk-duygu.json","turk-arabesk-duygu-ek-kutuphanesi.json"],
  fantezi:["turk-arabesk-duygu.json","turk-arabesk-duygu-ek-kutuphanesi.json","turk-modern-pop-sozluk.json"]
};
const GENRE_INSTRUCTIONS = {
  pop:"Pop: yaşayan, anlaşılır ve melodik Türkçe kullan. Duyguyu konuşma dilinden koparma; nakaratı kolay hatırlanır ama kişiye ve hikâyeye özgü kur.",
  rap:"Hip-hop/Rap: kişisel gözlem, özgün bakış, doğal konuşma ritmi ve amaçlı kelime oyunları kullan. Teknik terim veya argo gösterişi için söz yazma.",
  trap:"Modern Trap/Drill: kısa, doğrudan, ritmik ve inandırıcı ifadeler seç. Gereksiz şiirsellik, yapay sokak dili ve zoraki İngilizce ekleme.",
  melodicTrap:"Duygusal Trap/Melodic Rap: iç konuşma ve duygusal ayrıntıyı doğal konuşma akışıyla birleştir. Melodik bölümde imge kullanabilirsin; klişe ayrılık cümleleriyle doldurma.",
  rock:"Rock: kendine özgü, doğrudan ve güçlü bir anlatıcı sesi kur. Başkaldırı ve özgürlük sloganlarını somut bir çatışma veya seçimle temellendir.",
  dancePop:"Dance Pop: kısa, akıcı ve ritme oturan vokal ifadeleri seç. Hook tekrarı anlam veya enerji geliştirsin; sırf dolgu olmasın.",
  house:"House: nefes alan, kısa ve groove odaklı cümleler kullan. Tekrarı hipnotik etki için ölçülü kur; uzun anlatımı zorla ekleme.",
  afroHouse:"Afro House: kısa, nefesli, ritmik vokal motifleri ve uygun olduğunda çağrı-cevap kullan. Belirli bir Afrika dilini, ritüelini veya kültürel ifadesini uydurma/taklit etme.",
  electronic:"Elektronik: kısa ve atmosfer taşıyan vokal motiflerini tercih et. Soyut ifadeleri hikâyenin yerine koyma; tekrarın müzikal bir işlevi olsun.",
  folk:"Türk Halk Müziği: seçilmiş kültürel profili ve yöreyi esas al. Karacaoğlan, Alevi-Bektaşi deyiş/nefes, Hatayi, Pir Sultan Abdal, Âşık Mahzuni Şerif, Âşık Veysel, Abdullah Papur, Ozan Arif, modern türkü ve yöresel ağız profillerini birbirine karıştırma. Kaynakla doğrulanmamış ağız biçimi veya ozana atfedilmiş söz üretme; sanatçı taklidi ve eser alıntısı yapma. Geleneksel terimleri yalnızca açıkça seçilmiş, anlamca uygun profilde kullan.",
  tsm:"Klasik veya çağdaş güfte dilini seçilen kayda göre ayarla; Türkçe vurgu ve güfte–beste prozodisini gözet, aruzu her güfteye zorlama.",
  arabesk:"İstenen temayı somut bir insan hikâyesiyle anlat; soyut dert kelimelerini yığma. İsyan, toplumsal mücadele ve direnç gibi yönleri de brief destekliyorsa işle.",
  fantezi:"Popun anlaşılır ve akılda kalıcı nakaratını, ölçülü Arabesk duygusuyla birleştir; eski kelimeleri ve hazır kalıpları zorlamadan kaçın."
};
// Match an exact lexical expression with ordinary Turkish inflection, without
// reintroducing broad one-token overlap. Genre routing is already fixed before
// this function; only a meaningful expression root (5+ chars) may use suffixes.
const INFLECTION_STOPWORDS = new Set(["kendi", "birlik", "gece", "ask", "yol", "soz", "daha", "cok", "gibi", "olan", "olmak"]);
const TURKISH_SUFFIXES = [
  "larından", "lerinden", "larımız", "lerimiz", "larının", "lerinin",
  "larından", "lerinden", "larımızı", "lerimizi", "larına", "lerine",
  "ımızdan", "imizden", "umuzdan", "ümüzden", "larını", "lerini",
  "ımızı", "imizi", "umuzu", "ümüzü", "ından", "inden", "undan", "ünden",
  "ımız", "imiz", "umuz", "ümüz", "ları", "leri", "ının", "inin", "unun", "ünün",
  "ına", "ine", "una", "üne", "ını", "ini", "unu", "ünü",
  "dan", "den", "tan", "ten", "lar", "ler", "lık", "lik", "luk", "lük",
  "dır", "dir", "dur", "dür", "tır", "tir", "tur", "tür",
  "ım", "im", "um", "üm", "ın", "in", "un", "ün", "ı", "i", "u", "ü", "a", "e", "da", "de", "ta", "te", "la", "le"
].sort((a,b) => b.length-a.length);
function hasTurkishInflectedPhrase(requestText, expression) {
  const request = normalize(requestText);
  const phrase = normalize(expression);
  if (!request || !phrase) return false;
  if (containsTerm(request, phrase)) return true;
  const words = phrase.split(" ");
  const root = words[words.length - 1];
  if (root.length < 5 || INFLECTION_STOPWORDS.has(root)) return false;
  const prefix = words.slice(0, -1).join(" ");
  const tokens = request.split(" ");
  return tokens.some((token, index) => {
    if (!token.startsWith(root)) return false;
    const suffix = token.slice(root.length);
    if (!TURKISH_SUFFIXES.includes(suffix)) return false;
    if (!prefix) return true;
    const preceding = tokens.slice(Math.max(0, index - words.length + 1), index).join(" ");
    return preceding === prefix;
  });
}
function scoreRecord(record, themes, requestText) {
  const request = normalize(requestText);
  const labels = (record.themes || []).map(normalize);
  const haystack = normalize([record.expression, record.meaning, record.function, ...(record.themes || [])].join(" "));
  let score = 0;
  for (const theme of themes) {
    const variants = THEME_TERMS[theme] || [];
    if (labels.some(label => label === normalize(theme) || variants.some(term => label === normalize(term)))) score += 5;
    if (variants.some(term => containsTerm(haystack, term))) score += 1;
  }
  if (hasTurkishInflectedPhrase(requestText, record.expression)) score += 10;
  // Do not award relevance for a single shared word. Generic overlap caused
  // unrelated phrases to enter a packet even when no theme/meaning matched.
  // Direct phrase matches and explicit theme matches remain supported.
  return score;
}
function retrieveLexicalPacket({ musicDNA="", requestText="", region="", tradition="", limit=5 }={}) {
  const genre = detectGenre(musicDNA, requestText);
  const themes = detectThemes(requestText);
  if (!genre) return { genre:null, themes, records:[], instruction:"No dedicated Turkish lexical collection matched. Preserve the shared naturalness core and selected primary Music DNA." };
  const folkProfile = genre === "folk" ? detectFolkProfile(tradition, requestText, region) : null;
  const keys = genre === "folk" && folkProfile
    ? [...(GROUPS[genre] || []), ...(FOLK_PROFILE_GROUPS[folkProfile] || []), ...GROUPS.common]
    : [...(GROUPS[genre] || []), ...GROUPS.common];
  const combined = [];
  const seen = new Set();
  for (const key of keys) for (const record of (LIBRARIES[key] || [])) {
    const unique = record.id + "|" + normalize(record.expression);
    if (!seen.has(unique)) { seen.add(unique); combined.push(record); }
  }
  const reqTradition = normalize(tradition);
  const reqRegion = normalize(region);
  const candidates = combined.filter(record => {
    const tags = (record.traditions || []).map(normalize);
    const ritual = tags.some(tag => ["deyis","nefes","alevi-bektasi"].includes(tag));
    if (ritual && !["aleviBektasi","hatayi","pirSultan"].includes(folkProfile) && !/(deyiş|deyis|nefes|alevi.?bektaşi|alevi.?bektasi)/i.test([musicDNA, tradition, requestText].join(" "))) return false;
    if (reqTradition && !folkProfile && tags.length && !tags.some(tag => tag.includes(reqTradition)) && !tags.some(tag => ["modern","pop","rap","trap","rock","house","electronic","dance-pop"].includes(tag))) return false;
    if (record.region && reqRegion && !normalize(record.region).includes(reqRegion)) return false;
    return true;
  }).map(record => ({record,score:scoreRecord(record,themes,requestText) + (folkProfile ? 1 : 0) + ((FOLK_PROFILE_TAGS[folkProfile] || []).some(tag => (record.traditions || []).map(normalize).includes(tag)) ? 8 : 0)}))
    .filter(item => item.score > 0)
    .sort((a,b)=>b.score-a.score || a.record.id.localeCompare(b.record.id));
  const max = Math.max(1,Math.min(Number(limit)||5,6));
  const selected = [];
  let englishCount = 0;
  const codeSwitchRequested = /ingilizce|english|code.?switch|iki dilli|karma dil/i.test(requestText);
  for (const item of candidates) {
    const lang = String(item.record.language || "tr").toLowerCase();
    const isEnglish = lang !== "tr" && lang !== "tr-en";
    if ((isEnglish || lang === "tr-en") && (!codeSwitchRequested || englishCount >= 1)) continue;
    selected.push(item.record);
    if (isEnglish || lang === "tr-en") englishCount++;
    if (selected.length >= max) break;
  }
  const packet = selected.map(record => ({
    expression:record.expression, meaning:record.meaning,
    usageGuidance:record.usageGuidance, provenance:record.provenance,
    language:record.language, function:record.function
  }));
  const instruction = [
    GENRE_INSTRUCTIONS[genre],
    "Kullanım zorunlu değildir; bu kelime ve ifadeleri kullanmak zorunda değilsin. Yalnızca anlamı, anlatıcıya ve hikâyeye gerçekten uyuyorsa seç; doğal bir Türkçe karşılığı daha iyiyse onu tercih et.",
    "Kafiye uğruna kelimeyi, dilbilgisini veya anlamı bozma. Aynı ifadeyi veya aynı imgeyi tekrar tekrar kullanma.",
    "İngilizce/karma dil ifadesi en fazla bir küçük seçenek olarak değerlendir; karakterin konuşma biçimine ve seçilen türe doğal gelmiyorsa hiç kullanma.",
    "Sanatçı sözlerini kopyalama veya yaşayan bir sanatçının ayırt edici üslubunu taklit etme.",
    packet.length ? "Bağlama uygun söz varlığı adayları: " + packet.map(x=>x.expression+" — "+x.meaning+" ("+x.usageGuidance+")").join("; ") : ""
  ].filter(Boolean).join("\n");
  return {genre, traditionProfile:folkProfile, themes, records:packet, instruction};
}
if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };
