"use strict";

// MelodiDNA multilingual lexical retrieval v1.
// Kept separate from the legacy Turkish selector until production call sites are audited.
const LIBRARIES = {
  tr: require("./turkish-emotional-language.v1.json"),
  en: require("./english-emotional-language.v1.json"),
  es: require("./spanish-emotional-language.v1.json")
};

const LANGUAGE_ALIASES = {
  tr: "tr", turkish: "tr", türkçe: "tr", turkce: "tr",
  en: "en", english: "en", ingilizce: "en",
  es: "es", spanish: "es", español: "es", espanol: "es", ispanyolca: "es"
};

const THEME_ALIASES = {
  tr: {
    love:["aşk","ask","sevgi","tutku","romantizm"],
    separation:["ayrılık","ayrilik","kopuş","ayrılma"],
    longing:["özlem","ozlem","hasret","gurbet","beklemek"],
    betrayal:["aldatma","ihanet","güven kaybı","guven kaybi","sadakatsizlik","yalan"],
    loneliness:["yalnızlık","yalnizlik","tek başına","yabancılaşma"],
    reunion:["kavuşma","kavusma","barışma","barisma","yeniden buluşma"],
    family:["aile","anne","baba","evlat","kardeş","kardes","yuva"],
    friendship:["dostluk","arkadaş","arkadas","dost","yoldaş","yoldas"],
    hope:["umut","ümit","yeniden başlamak","yeniden baslamak","gelecek"],
    lifeStruggle:["hayat mücadelesi","yaşam mücadelesi","yasam mucadelesi","emek","direnmek","zorluk"],
    justice:["adalet","haksızlık","haksizlik","hak aramak","eşitlik","esitlik"],
    identity:["kimlik","kendini bulmak","aidiyet","yabancılaşma","yabancilasma"],
    spirituality:["maneviyat","inanç","inanc","dua","kader","gönül","gonul","tasavvuf"],
    forgiveness:["affetmek","affetme","bağışlamak","bagislamak","helallik"],
    grief:["yas","kayıp","kayip","vefat","ölüm","olum"]
  },
  en: {
    love:["love","romance","passion","attraction"],
    separation:["separation","breakup","parting","distance"],
    longing:["longing","missing","miss","yearning","homesick"],
    betrayal:["betrayal","cheating","infidelity","deception","broken trust"],
    loneliness:["loneliness","alone","isolation","alienation"],
    reunion:["reunion","reconcile","reconciliation","getting back together"],
    family:["family","mother","father","child","sibling","home"],
    friendship:["friendship","friend","loyalty","companionship"],
    hope:["hope","renewal","new beginning","future"],
    lifeStruggle:["struggle","hardship","resilience","labor","survival"],
    justice:["justice","injustice","equality","rights"],
    identity:["identity","belonging","self-discovery","alienation"],
    spirituality:["spirituality","faith","prayer","destiny"],
    forgiveness:["forgiveness","forgive","reconciliation"],
    grief:["grief","loss","mourning","death"]
  },
  es: {
    love:["amor","enamoramiento","pasión","pasion"],
    separation:["separación","separacion","ruptura","distancia","desamor"],
    longing:["anhelo","añoranza","extrañar","echar de menos"],
    betrayal:["traición","traicion","engaño","engano","infidelidad","desconfianza"],
    loneliness:["soledad","aislamiento","alienación","alienacion"],
    reunion:["reencuentro","reconciliación","reconciliacion","hacer las paces"],
    family:["familia","madre","padre","hijo","hermano","hogar"],
    friendship:["amistad","amigo","compañero","companero","lealtad"],
    hope:["esperanza","renacer","nuevo comienzo","futuro"],
    lifeStruggle:["lucha","dificultad","resiliencia","esfuerzo","superación","superacion"],
    justice:["justicia","injusticia","igualdad","derechos"],
    identity:["identidad","pertenencia","autodescubrimiento","alienación","alienacion"],
    spirituality:["espiritualidad","fe","oración","oracion","destino"],
    forgiveness:["perdón","perdon","perdonar","reconciliación","reconciliacion"],
    grief:["duelo","pérdida","perdida","luto","muerte"]
  }
};

const GENRE_ALIASES = {
  afroHouse: ["afro house","afro-house","afrohouse"],
  melodicTrap: ["melodic trap","emotional trap","melodic rap"],
  modernTrap: ["modern trap","trap"],
  drill: ["drill","uk drill","ny drill"],
  boomBap: ["boom bap","boombap"],
  arabeskRap: ["arabesk rap","arabesque rap"],
  turkishPop: ["türkçe pop","turkish pop"],
  turkishArtMusic: ["türk sanat müziği","turkish art music"],
  folk: ["turkish folk","halk müziği","halk muzigi","folk music","folk"],
  reggaeton: ["reggaeton","regueton","reguetón"],
  bachata: ["bachata"],
  salsa: ["salsa"],
  rnb: ["r&b","rnb","rhythm and blues"],
  hiphop: ["hip hop","hip-hop","hiphop"],
  rap: ["rap"],
  arabesk: ["arabesk","turkish arabesk"],
  pop: ["pop","latin pop","pop latino"],
  rock: ["rock","alternative rock","indie rock"],
  ballad: ["ballad","balada","slow pop"],
  country: ["country"],
  soul: ["soul"],
  indie: ["indie","indie pop"],
  acoustic: ["acoustic","akustik"]
};


const RECORD_THEME_MAP = {
  tr: {
    love:["ask","heyecan","guven","yakınlık","yakinlik","sevgi","tutku","empati"],
    separation:["ayrilik","kabullenme","kopus","degisim","uyumsuzluk","iletisim","kirginlik"],
    longing:["ozlem","hasret","pismanlik","gurbet","bekleyis","ani","takilma"],
    betrayal:["aldatma","ihanet","kirginlik","guven","guvensizlik","yalan","ofke","hesaplasma"],
    loneliness:["yalnizlik","yabancilasma","kimlik","kaygi","aidiyet","cekingenlik","anlasilmamak","kirilganlik"],
    reunion:["kavusma","barisma","umut","guven","affetme","uzlasma"],
    family:["aile","vefa","minnet","yas","kayip","sevgi","sorumluluk","fedakarlik"],
    friendship:["dostluk","dayanisma","vefa","paylasma","birlik","saygi"],
    hope:["umut","yenilenme","ferahlik","dayaniklilik","kabullenme","karar","talih"],
    lifeStruggle:["hayat_mucadelesi","emek","dayaniklilik","sabir","sorumluluk","engel","kararlilik","basari"],
    justice:["adalet","itiraz","ozsaygi","toplum","hak","esitlik"],
    identity:["kimlik","yabancilasma","aidiyet","ozguven","bagimsizlik"],
    spirituality:["maneviyat","bilgelik","inanc","kader","dua"],
    forgiveness:["affetme","barisma","kabullenme","guven","helallik"],
    grief:["yas","kayip","aci","pismanlik","hasret"]
  },
  en: {
    love:["love","attraction","trust","belonging","connection","vulnerability"],
    separation:["separation","distance","regret","acceptance"],
    longing:["longing","unrequited-love","love","loneliness","regret"],
    betrayal:["betrayal","trust","hurt","deception"],
    loneliness:["loneliness","alienation","identity","anxiety"],
    reunion:["reunion","hope","love","forgiveness","trust","relationship"],
    family:["family","parenthood","care","gratitude","loss"],
    friendship:["friendship","loyalty","solidarity","sharing"],
    hope:["hope","renewal","resilience","future"],
    lifeStruggle:["struggle","labor","resilience","responsibility","hardship"],
    justice:["justice","protest","rights","equality"],
    identity:["identity","belonging","selfhood","independence"],
    spirituality:["spirituality","faith","wisdom","destiny"],
    forgiveness:["forgiveness","acceptance","reconciliation"],
    grief:["grief","loss","mourning"]
  },
  es: {
    love:["amor","atraccion","confianza","pertenencia","vulnerabilidad"],
    separation:["separacion","desamor","aceptacion","arrepentimiento"],
    longing:["anhelo","amor","soledad","arrepentimiento"],
    betrayal:["traicion","confianza","dolor","engano"],
    loneliness:["soledad","alienacion","identidad","ansiedad"],
    reunion:["reencuentro","esperanza","amor","perdon","confianza","relacion"],
    family:["familia","cuidado","gratitud","perdida"],
    friendship:["amistad","lealtad","solidaridad","compartir"],
    hope:["esperanza","renovacion","resiliencia","futuro"],
    lifeStruggle:["lucha","esfuerzo","resiliencia","dificultad"],
    justice:["justicia","protesta","derechos","igualdad"],
    identity:["identidad","pertenencia","independencia"],
    spirituality:["espiritualidad","fe","sabiduria","destino"],
    forgiveness:["perdon","aceptacion","reconciliacion"],
    grief:["duelo","perdida","luto"]
  }
};

function normalize(value, language) {
  let text = String(value || "").toLocaleLowerCase(language === "tr" ? "tr-TR" : language === "es" ? "es-ES" : "en-US");
  text = text.normalize("NFD").replace(/[\u0300-\u036f]/g, "");
  if (language === "tr") text = text.replace(/ı/g, "i");
  return text.replace(/[^a-z0-9\s&+-]/g, " ").replace(/\s+/g, " ").trim();
}

function resolveLanguage(language) {
  const raw = String(language || "").trim().toLocaleLowerCase();
  return LANGUAGE_ALIASES[raw] || null;
}

function detectThemes(text, language) {
  const haystack = normalize(text, language);
  const aliases = THEME_ALIASES[language] || {};
  return Object.entries(aliases)
    .filter(([, terms]) => terms.some(term => {
      const needle = normalize(term, language);
      return needle && haystack.includes(needle);
    }))
    .map(([theme]) => theme);
}

function detectGenre(musicDNA, language) {
  const text = normalize(musicDNA, language);
  // Prefer the most specific matching label so "Melodic Trap" is not reduced
  // to the broader "trap" label, and hybrid descriptions remain deterministic.
  const matches = Object.entries(GENRE_ALIASES).flatMap(([genre, aliases]) =>
    aliases.filter(alias => {
      const needle = normalize(alias, language);
      return needle && (text === needle || (" " + text + " ").includes(" " + needle + " "));
    }).map(alias => ({ genre, length: normalize(alias, language).length }))
  ).sort((a, b) => b.length - a.length);
  return matches.length ? matches[0].genre : null;
}

const GENRE_PROFILE_COMPATIBILITY = {
  melodicTrap: ["melodicTrap", "trap", "rap"],
  modernTrap: ["modernTrap", "trap", "rap"],
  drill: ["drill", "rap", "hiphop"],
  boomBap: ["boomBap", "rap", "hiphop"],
  arabeskRap: ["arabeskRap", "arabesk", "rap"],
  hiphop: ["hiphop", "rap"],
  turkishPop: ["turkishPop", "pop"]
};

function canonicalGenreProfile(profile) {
  const value = normalize(profile, "en");
  const map = {
    melodictrap: "melodicTrap",
    moderntrap: "modernTrap",
    emotionaltrap: "melodicTrap",
    melodicrap: "melodicTrap",
    boombap: "boomBap",
    afrohouse: "afroHouse",
    arabeskrap: "arabeskRap",
    turkishpop: "turkishPop",
    turkishartmusic: "turkishArtMusic",
    hiphop: "hiphop",
    rnb: "rnb"
  };
  return map[value.replace(/\s+/g, "")] || value;
}

function retrieveMultilingualLexicalPacket({
  language, primaryGenre = "", musicDNA = "", requestText = "", region = "", limit = 8
} = {}) {
  const lang = resolveLanguage(language);
  if (!lang || !LIBRARIES[lang]) {
    return { language: null, genre: null, themes: [], records: [], instruction: "Unsupported lyric language. Do not mix language libraries." };
  }

  const library = LIBRARIES[lang];
  const genre = detectGenre(primaryGenre || musicDNA, lang);
  const themes = detectThemes(requestText, lang);
  const request = normalize(requestText, lang);
  const requestedRegion = normalize(region, lang);

  const candidates = library.records.filter(record => {
    if (record.language !== lang) return false;
    if (record.region && record.region !== "general") {
      if (!requestedRegion) return false;
      const recordRegion = normalize(record.region, lang);
      if (!recordRegion.includes(requestedRegion) && !requestedRegion.includes(recordRegion)) return false;
    }
    if (genre && record.genreProfiles.length &&
        !record.genreProfiles.some(profile => {
          const p = canonicalGenreProfile(profile);
          const compatible = GENRE_PROFILE_COMPATIBILITY[genre] || [genre];
          return compatible.includes(p) || (GENRE_ALIASES[genre] || []).some(alias => p === canonicalGenreProfile(alias));
        })) return false;
    return true;
  }).map(record => {
    let score = 0;
    for (const theme of themes) {
      const aliases = (RECORD_THEME_MAP[lang] && RECORD_THEME_MAP[lang][theme]) || [theme];
      if (record.themes.some(tag => aliases.map(alias => normalize(alias, lang)).includes(normalize(tag, lang)))) score += 5;
    }
    const expression = normalize(record.expression, lang);
    const meaning = normalize(record.meaning, lang);
    if (expression && request.includes(expression)) score += 10;
    for (const word of expression.split(" ").filter(w => w.length > 3)) if (request.includes(word)) score += 1;
    for (const word of meaning.split(" ").filter(w => w.length > 4)) if (request.includes(word)) score += 0.25;
    return { record, score };
  }).sort((a,b) => b.score - a.score || a.record.id.localeCompare(b.record.id));

  const max = Math.max(1, Math.min(Number(limit) || 8, 12));
  // Reserve one matching record for each requested theme before filling by score.
  // This prevents a growing folk/idiom library from crowding out a less frequent theme.
  const selectedCandidates = [];
  for (const theme of themes) {
    const aliases = (RECORD_THEME_MAP[lang] && RECORD_THEME_MAP[lang][theme]) || [theme];
    const preferredAlias = normalize(aliases[0] || theme, lang);
    const match = candidates.find(({record}) =>
      record.themes.some(tag => normalize(tag, lang) === preferredAlias)
    ) || candidates.find(({record}) =>
      record.themes.some(tag => aliases.map(alias => normalize(alias, lang)).includes(normalize(tag, lang)))
    );
    if (match && !selectedCandidates.some(item => item.record.id === match.record.id)) {
      selectedCandidates.push(match);
    }
  }
  for (const candidate of candidates) {
    if (selectedCandidates.length >= max) break;
    if (!selectedCandidates.some(item => item.record.id === candidate.record.id)) {
      selectedCandidates.push(candidate);
    }
  }

  const selected = selectedCandidates.slice(0, max).map(({record}) => ({
    id: record.id,
    expression: record.expression,
    meaning: record.meaning,
    themes: record.themes,
    genreProfiles: record.genreProfiles,
    register: record.register,
    region: record.region,
    function: record.function,
    usageGuidance: record.usageGuidance
  }));

  const languageNames = {tr:"Turkish",en:"English",es:"Spanish"};
  const instruction = [
    "Write the lyrics only in " + languageNames[lang] + " unless the user explicitly requests multilingual lyrics.",
    genre ? "Selected primary genre: " + (primaryGenre || musicDNA) + ". Preserve it; lexical hints must not change the genre." : "Preserve the user's selected primary Music DNA.",
    "Use the following expressions only when they fit the narrator, story, emotion, register and melody. They are optional hints, never mandatory tokens.",
    "Prefer natural native phrasing and coherent storytelling over rhyme, keyword insertion or decorative metaphor.",
    "Do not mix regional varieties casually. If no region is selected, prefer broadly understandable language.",
    "Do not copy song lyrics or imitate a living artist's distinctive style.",
    selected.length ? "Optional lexical guidance:\n" + selected.map(x => "- " + x.expression + ": " + x.meaning + " [" + x.usageGuidance + "]").join("\n") : "No matching lexical hints; write naturally using the selected language and genre."
  ].join("\n");

  return { language: lang, genre, themes, records: selected, instruction };
}

module.exports = { LIBRARIES, resolveLanguage, detectThemes, detectGenre, retrieveMultilingualLexicalPacket };
