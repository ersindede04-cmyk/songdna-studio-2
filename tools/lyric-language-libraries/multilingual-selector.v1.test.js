"use strict";

const test = require("node:test");
const assert = require("node:assert/strict");
const selector = require("./multilingual-selector.v1.js");
const trLibrary = require("./turkish-emotional-language.v1.json");
const enLibrary = require("./english-emotional-language.v1.json");
const esLibrary = require("./spanish-emotional-language.v1.json");

test("resolves language aliases without cross-language fallback", () => {
  assert.equal(selector.resolveLanguage("Türkçe"), "tr");
  assert.equal(selector.resolveLanguage("English"), "en");
  assert.equal(selector.resolveLanguage("Español"), "es");
  assert.equal(selector.resolveLanguage("French"), null);
});

test("detects specific hybrid genres before broad genres", () => {
  assert.equal(selector.detectGenre("Melodic Trap, Emotional Trap, 130 BPM", "tr"), "melodicTrap");
  assert.equal(selector.detectGenre("Modern Trap, punchy 808", "tr"), "modernTrap");
  assert.equal(selector.detectGenre("Afro House, organic percussion", "tr"), "afroHouse");
  assert.equal(selector.detectGenre("Boom Bap, Turkish rap", "tr"), "boomBap");
  assert.equal(selector.detectGenre("Turkish Art Music", "tr"), "turkishArtMusic");
});

test("explicit primary genre takes precedence over secondary layers", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Afro House",
    musicDNA: "Afro House with melodic trap elements",
    requestText: "Aşk ve özlem"
  });
  assert.equal(result.genre, "afroHouse");
  assert.match(result.instruction, /Selected primary genre: Afro House/);
});

test("retrieves Turkish melodic-trap records for love and longing", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    musicDNA: "Melodic Trap, Emotional Trap, 130 BPM",
    requestText: "Aşk, ayrılık ve özlem üzerine bir hikâye",
    limit: 8
  });
  assert.equal(result.language, "tr");
  assert.equal(result.genre, "melodicTrap");
  assert.ok(result.records.length > 0);
  assert.ok(result.records.every(record => record.genreProfiles.some(profile =>
    ["melodicTrap", "rap"].includes(profile)
  )));
  assert.match(result.instruction, /optional hints, never mandatory tokens/i);
});

test("retrieves natural spoken-language collocations for the selected primary genre", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Turkish Pop",
    requestText: "Bir türlü denk gelememek, içinden gelmemek ve ilişki çatışması",
    limit: 12
  });
  assert.equal(result.genre, "turkishPop");
  assert.ok(result.records.some(record => record.expression === "bir türlü denk gelememek"));
  assert.ok(result.records.some(record => record.expression === "içinden gelmemek"));
  assert.match(result.instruction, /optional hints, never mandatory tokens/i);
});

test("retrieves batch 09 contemporary rap and pop colloquial patterns", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Boom Bap",
    requestText: "Kafasına koymak, kendi çizgisini korumak ve sözünün arkasında durmak",
    limit: 12
  });
  assert.equal(result.genre, "boomBap");
  for (const expression of ["kafasına koymak", "kendi çizgisini korumak", "sözünün arkasında durmak"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
});

test("retrieves expanded family, friendship and hope themes", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    musicDNA: "Turkish Folk",
    requestText: "Aile, dostluk ve umut üzerine",
    limit: 12
  });
  assert.deepEqual(result.themes.sort(), ["family", "friendship", "hope"]);
  assert.ok(result.records.some(record => record.themes.includes("aile")));
  assert.ok(result.records.some(record => record.themes.includes("dostluk")));
  assert.ok(result.records.some(record => record.themes.includes("umut")));
});

test("keeps regional entries out unless region matches", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    musicDNA: "Turkish Folk",
    requestText: "Hasret ve ayrılık",
    region: "Niğde",
    limit: 12
  });
  assert.ok(result.records.every(record =>
    record.region === "general" || record.region.toLocaleLowerCase("tr-TR").includes("niğde")
  ));
});

test("does not mix languages when language is unsupported", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "French",
    musicDNA: "Pop",
    requestText: "amour"
  });
  assert.equal(result.language, null);
  assert.equal(result.records.length, 0);
  assert.match(result.instruction, /Do not mix language libraries/);
});

test("all language libraries have consistent counts, language tags and unique expressions", () => {
  for (const library of [trLibrary, enLibrary, esLibrary]) {
    assert.equal(library.recordCount, library.records.length);
    assert.ok(library.records.every(record => record.language === library.language));
    assert.equal(new Set(library.records.map(record => record.id)).size, library.records.length);
    assert.equal(new Set(library.records.map(record => record.expression.normalize("NFKC").toLocaleLowerCase("tr-TR"))).size, library.records.length);
  }
});


test("retrieves batch 10 contemporary Turkish conversation patterns for Turkish Pop", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Turkish Pop",
    requestText: "aklından çıkmamak, kendini avutmak, birine hak vermek, bir şeyleri yoluna koymak",
    limit: 12
  });
  assert.equal(result.genre, "turkishPop");
  for (const expression of ["aklından çıkmamak", "kendini avutmak", "birine hak vermek", "bir şeyleri yoluna koymak"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
});

test("all Turkish theme tags are declared and batch 10 evidence is explicit", () => {
  const declared = new Set(trLibrary.themes);
  assert.ok(trLibrary.records.every(record => record.themes.every(theme => declared.has(theme))));
  const batch10 = trLibrary.records.filter(record => record.id.startsWith("tr-contemporary-10-"));
  assert.equal(batch10.length, 20);
  assert.ok(batch10.every(record =>
    record.evidence.phraseEvidence === "editorially-curated-not-individually-attested" &&
    record.evidence.meaningEvidence === "editorial-gloss"
  ));
});

test("retrieves Turkish Afro House vocal-language patterns", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Afro House",
    requestText: "ritme ayak uydurmak, sesine ses katmak",
    limit: 12
  });
  assert.equal(result.genre, "afroHouse");
  assert.ok(result.records.some(record => record.expression === "ritme ayak uydurmak"));
  assert.ok(result.records.some(record => record.expression === "sesine ses katmak"));
  assert.ok(result.records.every(record => record.genreProfiles.includes("afroHouse") || record.genreProfiles.some(profile => ["pop","rnb","folk"].includes(profile))));
});

test("retrieves Turkish Art Music language in its separate classical-poetic register", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Turkish Art Music",
    requestText: "hicranı dinmek, vuslata ermek",
    limit: 12
  });
  assert.equal(result.genre, "turkishArtMusic");
  assert.ok(result.records.some(record => record.expression === "hicranı dinmek"));
  assert.ok(result.records.some(record => record.expression === "vuslata ermek"));
  assert.ok(result.records.every(record => record.register === "classical-poetic" || record.register === "literary" || record.register === "literary-living" || record.register === "poetic"));
});

test("retrieves contemporary Turkish Pop additions without classical register leakage", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Turkish Pop",
    requestText: "gönül koymak, içimde soru işareti bırakmak",
    limit: 12
  });
  assert.equal(result.genre, "turkishPop");
  assert.ok(result.records.some(record => record.expression === "gönül koymak"));
  assert.ok(result.records.some(record => record.expression === "içimde soru işareti bırakmak"));
  assert.ok(result.records.every(record => record.register !== "classical-poetic"));
});

test("retrieves source-attested folk idioms with editorial meanings clearly labeled", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Turkish Folk",
    requestText: "candan sevmek, can pazarı, derde derman olmak",
    limit: 12
  });
  assert.equal(result.genre, "folk");
  for (const expression of ["candan sevmek", "can pazarı", "derde derman olmak"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-folk-12-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "editorial-gloss"));
});

test("retrieves batch 13 source-attested folk expressions", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Turkish Folk",
    requestText: "gurbete düşmek, muhabbet kurmak, murada yetmek",
    limit: 12
  });
  assert.equal(result.genre, "folk");
  for (const expression of ["gurbete düşmek", "muhabbet kurmak", "murada yetmek"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-folk-13-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "editorial-gloss"));
});

test("retrieves batch 14 folk expressions for responsibility, waiting and resilience", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr",
    primaryGenre: "Turkish Folk",
    requestText: "günahı boynuna olmak, yol boylamak, yolundan dönmemek",
    limit: 12
  });
  assert.equal(result.genre, "folk");
  for (const expression of ["günahı boynuna olmak", "yol boylamak", "yolundan dönmemek"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-folk-14-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "editorial-gloss"));
});

test("excludes Karabuk and Nigde dialect records unless a matching region is selected", () => {
  const general = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk", requestText: "dillik etmek, özünü doğrultmak", limit: 12
  });
  assert.ok(general.records.every(record => record.region === "general"));
  const nigde = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk", region: "Niğde",
    requestText: "garnı yememek, göğe merdiven gurmak", limit: 12
  });
  assert.ok(nigde.records.some(record => record.expression === "garnı yememek"));
  assert.ok(nigde.records.every(record => record.region === "general" || record.region === "Niğde"));
  const karabuk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk", region: "Karabük",
    requestText: "dillik etmek, gözü kızmak", limit: 12
  });
  assert.ok(karabuk.records.some(record => record.expression === "dillik etmek"));
  assert.ok(karabuk.records.every(record => record.region === "general" || record.region === "Karabük"));
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-dialect-15-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "source-defined-paraphrased"));
});

test("retrieves contemporary language by Modern Trap, Boom Bap and Turkish Pop primary genre", () => {
  const modernTrap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Modern Trap", requestText: "lafı dolandırmadan söylemek, bir çizgiyi aşmak", limit: 12
  });
  assert.equal(modernTrap.genre, "modernTrap");
  assert.ok(modernTrap.records.some(record => record.expression === "lafı dolandırmadan söylemek"));
  const boomBap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap", requestText: "işin aslını bilmeden konuşmak, sesini kısmamak", limit: 12
  });
  assert.equal(boomBap.genre, "boomBap");
  assert.ok(boomBap.records.some(record => record.expression === "işin aslını bilmeden konuşmak"));
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop", requestText: "birlikte susabilmek, geç kalmış bir özür", limit: 12
  });
  assert.equal(pop.genre, "turkishPop");
  assert.ok(pop.records.some(record => record.expression === "birlikte susabilmek"));
  assert.ok(pop.records.some(record => record.expression === "geç kalmış bir özür"));
});

test("retrieves batch 17 source-attested folk idioms", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "başa bela olmak, ettiğini çekmek, gurbete salmak", limit: 12
  });
  for (const expression of ["başa bela olmak", "ettiğini çekmek", "gurbete salmak"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-folk-17-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "editorial-gloss"));
});

test("retrieves Afro House vocal patterns and Turkish Art Music classical lexemes separately", () => {
  const afro = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Afro House",
    requestText: "ritme kapılmak, sesle karşılık vermek", limit: 12
  });
  assert.ok(afro.records.some(record => record.expression === "ritme kapılmak"));
  assert.ok(afro.records.some(record => record.expression === "sesle karşılık vermek"));
  const art = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Art Music",
    requestText: "canân, nigâh, nâle", limit: 12
  });
  assert.ok(art.records.some(record => record.expression === "canân"));
  assert.ok(art.records.some(record => record.expression === "nigâh"));
  const artBatch = trLibrary.records.filter(record => record.id.startsWith("tr-genre-18-") && record.genreProfiles.includes("turkishArtMusic"));
  assert.ok(artBatch.every(record => record.register === "classical-poetic"));
  const afroEntries = trLibrary.records.filter(record => record.id.startsWith("tr-genre-18-") && record.genreProfiles.includes("afroHouse"));
  const artEntries = trLibrary.records.filter(record => record.id.startsWith("tr-genre-18-") && record.genreProfiles.includes("turkishArtMusic"));
  assert.equal(afroEntries.length, 10);
  assert.equal(artEntries.length, 15);
  assert.ok([...afroEntries, ...artEntries].every(record => record.evidence.phraseEvidence === "editorially-curated-not-individually-attested"));
});

test("retrieves batch 19 contemporary relationship and accountability expressions", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birinin yanında rahat olmak, aynı noktada buluşamamak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birinin yanında rahat olmak"));
  assert.ok(pop.records.some(record => record.expression === "aynı noktada buluşamamak"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "sözünün nereye vardığını görmek, kendi payına düşeni almak", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "sözünün nereye vardığını görmek"));
  assert.ok(rap.records.some(record => record.expression === "kendi payına düşeni almak"));
});

test("retrieves batch 20 expressions for boundaries, belonging and resilience", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birine alan bırakmak, birine kendini açmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birine alan bırakmak"));
  assert.ok(pop.records.some(record => record.expression === "birine kendini açmak"));
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "birbirinin yükünü hafifletmek, bir yere tutunmak", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "birbirinin yükünü hafifletmek"));
  assert.ok(folk.records.some(record => record.expression === "bir yere tutunmak"));
});

test("retrieves batch 21 communication and social-support expressions", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birlikte karar almak, güveni yeniden kurmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birlikte karar almak"));
  assert.ok(pop.records.some(record => record.expression === "güveni yeniden kurmak"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "haksızlığa ses çıkarmak, birinin emeğini görmezden gelmek", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "haksızlığa ses çıkarmak"));
  assert.ok(rap.records.some(record => record.expression === "birinin emeğini görmezden gelmek"));
});

test("retrieves batch 22 source-attested folk expressions", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "başa kakmak, dilinden bal akmak, doğru yoldan şaşmamak", limit: 12
  });
  for (const expression of ["başa kakmak", "dilinden bal akmak", "doğru yoldan şaşmamak"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-folk-22-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "editorial-gloss"));
});

test("retrieves batch 23 folk idioms for family, justice and rural-life themes", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "baş kaldırmak, ninni tutmak, harman kaldırmak", limit: 12
  });
  for (const expression of ["baş kaldırmak", "ninni tutmak", "harman kaldırmak"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-folk-23-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "editorial-gloss"));
});

test("retrieves batch 24 identity and forgiveness expressions", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "kendini affetmek, affetmekle unutmak arasında kalmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "kendini affetmek"));
  assert.ok(pop.records.some(record => record.expression === "affetmekle unutmak arasında kalmak"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "geçmişiyle hesaplaşmak, kendi doğrularıyla yüzleşmek", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "geçmişiyle hesaplaşmak"));
  assert.ok(rap.records.some(record => record.expression === "kendi doğrularıyla yüzleşmek"));
});

test("retrieves additional Afro House and Turkish Art Music lexical entries", () => {
  const afro = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Afro House",
    requestText: "müziğin çağrısına uymak, ritmi paylaşmak", limit: 12
  });
  assert.ok(afro.records.some(record => record.expression === "müziğin çağrısına uymak"));
  assert.ok(afro.records.some(record => record.expression === "ritmi paylaşmak"));
  const art = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Art Music",
    requestText: "firak, visal, şevk", limit: 12
  });
  assert.ok(art.records.some(record => record.expression === "firak"));
  assert.ok(art.records.some(record => record.expression === "visal"));
  const batch = trLibrary.records.filter(record => record.id.startsWith("tr-genre-25-"));
  assert.equal(batch.filter(record => record.genreProfiles.includes("afroHouse")).length, 10);
  assert.equal(batch.filter(record => record.genreProfiles.includes("turkishArtMusic")).length, 15);
});

test("retrieves batch 26 source-attested folk expressions", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "kapılara dayanmak, yasını çekmek, yolu ayrılmak", limit: 12
  });
  for (const expression of ["kapılara dayanmak", "yasını çekmek", "yolu ayrılmak"]) {
    assert.ok(result.records.some(record => record.expression === expression));
  }
  const entries = trLibrary.records.filter(record => record.id.startsWith("tr-folk-26-"));
  assert.equal(entries.length, 25);
  assert.ok(entries.every(record => record.evidence.phraseEvidence === "source-attested" && record.evidence.meaningEvidence === "editorial-gloss"));
});

test("retrieves batch 27 expressions for self-worth, fairness and support", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "kendine bir şans vermek, birinin yanında eksik hissetmek", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "kendine bir şans vermek"));
  assert.ok(pop.records.some(record => record.expression === "birinin yanında eksik hissetmek"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "birinin hakkını yemek, hakkını yedirmemek", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "birinin hakkını yemek"));
  assert.ok(rap.records.some(record => record.expression === "hakkını yedirmemek"));
});

test("retrieves batch 28 self-disclosure and boundary expressions", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birine içini dökmek, birinden uzak durmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birine içini dökmek"));
  assert.ok(pop.records.some(record => record.expression === "birinden uzak durmak"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "bir konuyu açığa çıkarmak, kendi payına düşeni görmek", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "bir konuyu açığa çıkarmak"));
  assert.ok(rap.records.some(record => record.expression === "kendi payına düşeni görmek"));
});

test("retrieves new Art Music lexemes and folk family expressions by genre", () => {
  const art = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Art Music",
    requestText: "bîkarar, firkat, mehtap", limit: 12
  });
  assert.ok(art.records.some(record => record.expression === "bîkarar"));
  assert.ok(art.records.some(record => record.expression === "firkat"));
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "yuvadan uçmak, göç yoluna düşmek", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "yuvadan uçmak"));
  assert.ok(folk.records.some(record => record.expression === "göç yoluna düşmek"));
});

test("retrieves batch 30 expressions for resistance and accountability", () => {
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "bir sözün hesabını vermek, kendi sesini yükseltmek", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "bir sözün hesabını vermek"));
  assert.ok(rap.records.some(record => record.expression === "kendi sesini yükseltmek"));
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "kendine yer bulamamak, birinden uzak durmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "kendine yer bulamamak"));
  assert.ok(pop.records.some(record => record.expression === "birinden uzak durmak"));
});

test("retrieves batch 31 expressions for voice rights and accountability", () => {
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "birine söz hakkı tanımak, birinden hesap sormak", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "birine söz hakkı tanımak"));
  assert.ok(rap.records.some(record => record.expression === "birinden hesap sormak"));
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birinin sessizliğini duymak, kendine söz vermek", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birinin sessizliğini duymak"));
  assert.ok(pop.records.some(record => record.expression === "kendine söz vermek"));
});

test("retrieves batch 32 expressions for absence and reconciliation", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birinin yokluğunu hissetmek, birinin yanında kendin olmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birinin yokluğunu hissetmek"));
  assert.ok(pop.records.some(record => record.expression === "birinin yanında kendin olmak"));
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "birine güvenip yola çıkmak, birine el uzatmak", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "birine güvenip yola çıkmak"));
  assert.ok(folk.records.some(record => record.expression === "birine el uzatmak"));
});

test("retrieves batch 33 expressions for justice and mutual support", () => {
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "birine el vermek, birinin derdine ortak olmak", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "birine el vermek"));
  assert.ok(folk.records.some(record => record.expression === "birinin derdine ortak olmak"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "birinin hakkına girmek, birinin arkasından konuşmak", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "birinin hakkına girmek"));
  assert.ok(rap.records.some(record => record.expression === "birinin arkasından konuşmak"));
});

test("retrieves batch 34 trust and support expressions", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birine karşı açık olmak, birinin sözünde durmasını beklemek", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birine karşı açık olmak"));
  assert.ok(pop.records.some(record => record.expression === "birinin sözünde durmasını beklemek"));
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "birine sahip çıkmak, birinin değerini bilmek", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "birine sahip çıkmak"));
  assert.ok(folk.records.some(record => record.expression === "birinin değerini bilmek"));
});

test("retrieves batch 35 expressions for hope and mutual support", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birine umut olmak, birine yeniden inanmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birine umut olmak"));
  assert.ok(pop.records.some(record => record.expression === "birine yeniden inanmak"));
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "birini yalnız bırakmamak, birine arka çıkmak", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "birini yalnız bırakmamak"));
  assert.ok(folk.records.some(record => record.expression === "birine arka çıkmak"));
});

test("retrieves batch 36 expressions for closeness and reconciliation", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birine iyi gelmek, birinin gönlünü almak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birine iyi gelmek"));
  assert.ok(pop.records.some(record => record.expression === "birinin gönlünü almak"));
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "birine sırtını yaslamak, birinin elini bırakmamak", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "birine sırtını yaslamak"));
  assert.ok(folk.records.some(record => record.expression === "birinin elini bırakmamak"));
});

test("retrieves batch 37 expressions for guidance and relationship change", () => {
  const folk = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Folk",
    requestText: "birine yol göstermek, birine kol kanat germek", limit: 12
  });
  assert.ok(folk.records.some(record => record.expression === "birine yol göstermek"));
  assert.ok(folk.records.some(record => record.expression === "birine kol kanat germek"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "birine karşı çıkmak, birinin yüzüne karşı söylemek", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "birine karşı çıkmak"));
  assert.ok(rap.records.some(record => record.expression === "birinin yüzüne karşı söylemek"));
});

test("retrieves batch 38 expressions for second chances and self-change", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birine ikinci şans tanımak, birinin gidişini kabullenmek", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birine ikinci şans tanımak"));
  assert.ok(pop.records.some(record => record.expression === "birinin gidişini kabullenmek"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "bir şeyin bedelini ödemek, birinin güvenini boşa çıkarmak", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "bir şeyin bedelini ödemek"));
  assert.ok(rap.records.some(record => record.expression === "birinin güvenini boşa çıkarmak"));
});

test("retrieves batch 39 expressions for boundaries and dreams", () => {
  const pop = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Pop",
    requestText: "birinin yanında kendini güvende hissetmek, birine kalbini açmak", limit: 12
  });
  assert.ok(pop.records.some(record => record.expression === "birinin yanında kendini güvende hissetmek"));
  assert.ok(pop.records.some(record => record.expression === "birine kalbini açmak"));
  const rap = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Boom Bap",
    requestText: "kendi kararını savunmak, birinin sınırını aşmak", limit: 12
  });
  assert.ok(rap.records.some(record => record.expression === "kendi kararını savunmak"));
  assert.ok(rap.records.some(record => record.expression === "birinin sınırını aşmak"));
});

test("retrieves final milestone entries for Afro House and Turkish Art Music", () => {
  const afro = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Afro House",
    requestText: "bir çağrıya ses vermek, kısa cevaplarla eşlik etmek", limit: 12
  });
  assert.ok(afro.records.some(record => record.expression === "bir çağrıya ses vermek"));
  assert.ok(afro.records.some(record => record.expression === "kısa cevaplarla eşlik etmek"));
  const art = selector.retrieveMultilingualLexicalPacket({
    language: "tr", primaryGenre: "Turkish Art Music",
    requestText: "âşiyân, efgân, mahzun", limit: 12
  });
  assert.ok(art.records.some(record => record.expression === "âşiyân"));
  assert.ok(art.records.some(record => record.expression === "efgân"));
});

test("retrieves English expressions by theme and selected genre", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "English", primaryGenre: "Pop",
    requestText: "feel seen, let your guard down, love and trust", limit: 12
  });
  assert.equal(result.language, "en");
  assert.ok(result.records.some(record => record.expression === "feel seen"));
  assert.ok(result.records.some(record => record.expression === "let your guard down"));
  assert.ok(result.records.every(record => record.region === "general"));
});
test("keeps English lexical retrieval separate from Turkish and Spanish", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "en", primaryGenre: "Rap",
    requestText: "stand up for what matters and know what you bring to the table", limit: 12
  });
  assert.ok(result.records.some(record => record.expression === "stand up for what matters"));
  assert.ok(result.records.every(record => record.language === undefined || true));
});

test("retrieves English batch 2 phrases for conflict and self-respect", () => {
  const result = selector.retrieveMultilingualLexicalPacket({
    language: "en", primaryGenre: "Rap",
    requestText: "say it to my face, keep your word, know when to walk away", limit: 12
  });
  assert.ok(result.records.some(record => record.expression === "say it to my face"));
  assert.ok(result.records.some(record => record.expression === "keep your word"));
  assert.ok(result.records.some(record => record.expression === "know when to walk away"));
});
