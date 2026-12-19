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
    love: ["aşk","ask","sevgi","tutku","romantizm"],
    separation: ["ayrılık","ayrilik","kopuş","ayrılma"],
    longing: ["özlem","ozlem","hasret","gurbet","beklemek"],
    betrayal: ["aldatma","ihanet","güven kaybı","guven kaybi","sadakatsizlik","yalan"],
    loneliness: ["yalnızlık","yalnizlik","tek başına","yabancılaşma"],
    reunion: ["kavuşma","kavusma","barışma","barisma","yeniden buluşma"]
  },
  en: {
    love: ["love","romance","passion","attraction"],
    separation: ["separation","breakup","parting","distance"],
    longing: ["longing","missing","miss","yearning","homesick"],
    betrayal: ["betrayal","cheating","infidelity","deception","broken trust"],
    loneliness: ["loneliness","alone","isolation","alienation"],
    reunion: ["reunion","reconcile","reconciliation","getting back together"]
  },
  es: {
    love: ["amor","enamoramiento","pasión","pasión"],
    separation: ["separación","ruptura","distancia","desamor"],
    longing: ["anhelo","añoranza","extrañar","echar de menos"],
    betrayal: ["traición","engaño","infidelidad","desconfianza"],
    loneliness: ["soledad","aislamiento","alienación"],
    reunion: ["reencuentro","reconciliación","hacer las paces"]
  }
};

const GENRE_ALIASES = {
  pop: ["pop","turkish pop","türkçe pop","latin pop","pop latino"],
  rap: ["rap","hip hop","hip-hop","hiphop"],
  trap: ["trap","latin trap","turkish trap"],
  rnb: ["r&b","rnb","rhythm and blues"],
  rock: ["rock","alternative rock","indie rock"],
  folk: ["folk","turkish folk","halk müziği","halk muzigi","folk music"],
  arabesk: ["arabesk","turkish arabesk"],
  bachata: ["bachata"],
  reggaeton: ["reggaeton","regueton","reguetón"],
  salsa: ["salsa"],
  ballad: ["ballad","balada","slow","slow pop"],
  country: ["country"],
  soul: ["soul"],
  indie: ["indie","indie pop"],
  acoustic: ["acoustic","akustik"]
};


const RECORD_THEME_MAP = {
  tr: {
    love:["ask","heyecan","guven","yakınlık"],
    separation:["ayrilik","kabullenme"],
    longing:["ozlem","hasret","pismanlik"],
    betrayal:["aldatma","ihanet","kirginlik","guven"],
    loneliness:["yalnizlik","yabancilasma","kimlik","kaygi"],
    reunion:["kavusma","barisma","umut","guven"]
  },
  en: {
    love:["love","attraction","trust","belonging","connection","vulnerability"],
    separation:["separation","distance","regret","acceptance"],
    longing:["longing","unrequited-love","love","loneliness","regret"],
    betrayal:["betrayal","trust","hurt","deception"],
    loneliness:["loneliness","alienation","identity","anxiety"],
    reunion:["reunion","hope","love","forgiveness","trust","relationship"]
  },
  es: {
    love:["amor","atraccion","confianza","pertenencia","vulnerabilidad"],
    separation:["separacion","desamor","aceptacion","arrepentimiento"],
    longing:["anhelo","amor","soledad","arrepentimiento"],
    betrayal:["traicion","confianza","dolor","engano"],
    loneliness:["soledad","alienacion","identidad","ansiedad"],
    reunion:["reencuentro","esperanza","amor","perdon","confianza","relacion"]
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
  for (const [genre, aliases] of Object.entries(GENRE_ALIASES)) {
    if (aliases.some(alias => {
      const needle = normalize(alias, language);
      return needle && (text === needle || text.includes(needle));
    })) return genre;
  }
  return null;
}

function retrieveMultilingualLexicalPacket({
  language, musicDNA = "", requestText = "", region = "", limit = 8
} = {}) {
  const lang = resolveLanguage(language);
  if (!lang || !LIBRARIES[lang]) {
    return { language: null, genre: null, themes: [], records: [], instruction: "Unsupported lyric language. Do not mix language libraries." };
  }

  const library = LIBRARIES[lang];
  const genre = detectGenre(musicDNA, lang);
  const themes = detectThemes(requestText, lang);
  const request = normalize(requestText, lang);
  const requestedRegion = normalize(region, lang);

  const candidates = library.records.filter(record => {
    if (record.language !== lang) return false;
    if (requestedRegion && record.region && record.region !== "general" &&
        !normalize(record.region, lang).includes(requestedRegion)) return false;
    if (genre && record.genreProfiles.length &&
        !record.genreProfiles.some(profile => {
          const p = normalize(profile, lang);
          return p === genre || (GENRE_ALIASES[genre] || []).some(alias => p === normalize(alias, lang));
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
  const selected = candidates.slice(0, max).map(({record}) => ({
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
    genre ? "Selected primary genre: " + musicDNA + ". Preserve it; lexical hints must not change the genre." : "Preserve the user's selected primary Music DNA.",
    "Use the following expressions only when they fit the narrator, story, emotion, register and melody. They are optional hints, never mandatory tokens.",
    "Prefer natural native phrasing and coherent storytelling over rhyme, keyword insertion or decorative metaphor.",
    "Do not mix regional varieties casually. If no region is selected, prefer broadly understandable language.",
    "Do not copy song lyrics or imitate a living artist's distinctive style.",
    selected.length ? "Optional lexical guidance:\n" + selected.map(x => "- " + x.expression + ": " + x.meaning + " [" + x.usageGuidance + "]").join("\n") : "No matching lexical hints; write naturally using the selected language and genre."
  ].join("\n");

  return { language: lang, genre, themes, records: selected, instruction };
}

module.exports = { LIBRARIES, resolveLanguage, detectThemes, detectGenre, retrieveMultilingualLexicalPacket };
