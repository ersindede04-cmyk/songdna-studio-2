"use strict";

/**
 * Small, deterministic retrieval layer for the three Turkish lyric lexicons.
 * It does not call Gemini, alter the shared writing core, or force expressions.
 */

const LIBRARIES = {
  folk: require("./anadolu-halk-ozanlik.json"),
  tsm: require("./turk-sanat-muzigi-gufte.json"),
  arabesk: require("./turk-arabesk-duygu.json")
};

const ALIASES = {
  folk: ["folk", "halk", "turk halk muzigi", "türk halk müziği", "ozan", "ozanlik", "aşık", "asik", "deyiş", "deyis", "nefes", "alevi-bektasi", "zeybek", "karadeniz", "thm", "anadolu halk"],
  tsm: ["tsm", "turk sanat muzigi", "türk sanat müziği", "gufte", "güfte", "klasik turk musikisi", "klasik türk musikisi", "turkish classical art music", "turkish makam", "makam"],
  arabesk: ["arabesk", "turk arabesk", "türk arabesk"],
  fantezi: ["fantezi", "fantazi"]
};

const THEME_TERMS = {
  hasret: ["hasret", "özlem", "ozlem", "gurbet", "ayrılık", "ayrilik", "kavuş", "kavus"],
  terkedilme: ["terk", "bırak", "birak", "vefasız", "vefasiz", "yalnız", "yalniz"],
  yoksulluk: ["yoksul", "fakir", "geçim", "gecim", "ekmek", "alın teri", "alin teri", "emek"],
  adalet: ["adalet", "haksız", "haksiz", "hak", "hakkını", "kul hakkı", "eşitsiz", "esitsiz", "gariban", "zulüm", "zulum"],
  ask: ["aşk", "ask", "sevgi", "sevgili", "gönül", "gonul", "sevda"],
  aile: ["anne", "baba", "aile", "evlat", "çocuk", "cocuk", "yuva"],
  dostluk: ["dost", "arkadaş", "arkadas", "vefa", "dayanışma", "dayanisma"],
  kader: ["kader", "felek", "alın yazısı", "alin yazisi", "talih", "nasip"],
  kirginlik: ["kırgın", "kirgin", "sitem", "incin", "güven", "guven"],
  hayat_mucadelesi: ["hayat mücadelesi", "hayat mucadelesi", "geçim", "gecim", "iş", "işsizlik", "borç", "borc"]
};

const STOP = new Set(["ve", "ile", "bir", "bu", "şu", "su", "için", "icin", "anlat", "üret", "uret", "yaz", "şarkı", "sarki", "türk", "turk", "doğal", "dogal", "dilinde"]);

function normalize(value) {
  return String(value || "")
    .toLocaleLowerCase("tr-TR")
    .normalize("NFD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/ı/g, "i")
    .replace(/[^a-z0-9\s-]/g, " ")
    .replace(/\s+/g, " ")
    .trim();
}

function detectGenre(musicDNA, requestText) {
  const primary = normalize(musicDNA);
  const text = primary || normalize(requestText);
  for (const genre of ["fantezi", "arabesk", "tsm", "folk"]) {
    if (ALIASES[genre].some(alias => text.includes(normalize(alias)))) return genre;
  }
  return null;
}

function containsTerm(text, term) {
  const needle = normalize(term);
  if (!needle) return false;
  return needle.length <= 3 ? text.split(" ").includes(needle) : text.includes(needle);
}

function detectThemes(requestText) {
  const text = normalize(requestText);
  const themes = [];
  for (const [theme, terms] of Object.entries(THEME_TERMS)) {
    if (terms.some(term => containsTerm(text, term))) themes.push(theme);
  }
  return themes;
}

function scoreRecord(record, themes, requestText, requestedTradition) {
  const haystack = normalize([
    record.expression,
    record.meaning,
    ...(record.themes || [])
  ].join(" "));
  let score = 0;
  for (const theme of themes) {
    if ((record.themes || []).some(t => normalize(t).replace(/-/g, "_") === theme)) score += 4;
    if ((THEME_TERMS[theme] || []).some(term => haystack.includes(normalize(term)))) score += 1;
  }
  const request = normalize(requestText);
  if (request.includes(normalize(record.expression))) score += 8;
  if (requestedTradition && (record.traditions || []).some(t => normalize(t).includes(requestedTradition))) score += 3;
  return score;
}

function retrieveLexicalPacket({ musicDNA = "", requestText = "", region = "", tradition = "", limit = 6 } = {}) {
  const genre = detectGenre(musicDNA, requestText);
  if (!genre) return {
    genre: null,
    themes: detectThemes(requestText),
    records: [],
    instruction: "No dedicated Turkish lexical collection matched. Keep the existing shared naturalness and selected-genre guidance unchanged."
  };

  const themes = detectThemes(requestText);
  const collection = LIBRARIES[genre === "fantezi" ? "arabesk" : genre];
  const normalizedRegion = normalize(region);
  const inferredTradition = /deyiş|deyis|nefes|alevi.bektasi/i.test([musicDNA, requestText].join(" ")) ? "deyiş" : "";
  const requestedTradition = normalize(tradition || inferredTradition);
  const candidates = collection.records
    .filter(record => !record.region || !normalizedRegion || normalize(record.region).includes(normalizedRegion))
    .filter(record => {
      const tags = (record.traditions || []).map(normalize);
      const specialized = tags.some(tag => ["deyis", "nefes", "alevi-bektasi"].includes(tag));
      if (!requestedTradition) return !specialized;
      const matchesSelected = tags.some(tag => tag.includes(requestedTradition));
      const compatibleGeneralFolk = genre === "folk" && !specialized && tags.some(tag => tag === "folk" || tag === "ozan");
      return matchesSelected || compatibleGeneralFolk;
    })
    .map(record => ({ record, score: scoreRecord(record, themes, requestText, requestedTradition) }))
    .filter(item => item.score > 0)
    .sort((a, b) => b.score - a.score || a.record.id.localeCompare(b.record.id));

  const selected = candidates.slice(0, Math.max(1, Math.min(Number(limit) || 6, 8))).map(x => x.record);
  const packet = selected.map(record => ({
    expression: record.expression,
    meaning: record.meaning,
    usageGuidance: record.usageGuidance,
    provenance: record.provenance
  }));

  const genreInstruction = {
    folk: "Halk dili sade ve yaşayan kalsın; yöresel ağızları karıştırma. Deyiş/nefes terimlerini yalnızca açıkça seçilmiş ve bağlama uygun Alevi-Bektaşi geleneğinde kullan.",
    tsm: "Klasik veya çağdaş güfte dilini seçilen kayda göre ayarla; Türkçe vurgu ve güfte–beste prozodisini gözet, aruzu her güfteye zorlama.",
    arabesk: "İstenen temayı somut bir insan hikâyesiyle anlat; soyut dert kelimelerini yığma. Yoksulluk ve adaletsizlik gibi toplumsal temaları yalnızca brief destekliyorsa işle.",
    fantezi: "Popun anlaşılır ve akılda kalıcı nakaratını, ölçülü Arabesk duygusuyla birleştir; eski kelimeleri ve hazır kalıpları zorlamadan kaçın."
  }[genre];

  return {
    genre,
    themes,
    records: packet,
    instruction: [
      genreInstruction,
      "Aşağıdaki ifadeler yalnızca anlamları ve hikâyeye uydukları yerde kullanılabilecek seçeneklerdir; hepsini kullanmak zorunda değilsin.",
      "Kaynak ifadeleri belirli bir sanatçıya mal etme; mevcut şarkı sözlerini kopyalama.",
      packet.length ? "İlgili söz varlığı: " + packet.map(x => x.expression + " — " + x.meaning).join("; ") : ""
    ].filter(Boolean).join("\n")
  };
}

module.exports = { LIBRARIES, detectGenre, detectThemes, retrieveLexicalPacket };
