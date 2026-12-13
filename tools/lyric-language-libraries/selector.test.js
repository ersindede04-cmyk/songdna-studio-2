"use strict";
const assert = require("node:assert/strict");
const { detectGenre, detectThemes, retrieveLexicalPacket } = require("./selector");

assert.equal(detectGenre("Turkish Arabesk", "yoksulluk ve adaletsizlik"), "arabesk");
assert.equal(detectGenre("Türk Halk Müziği", "anneme hasret"), "folk");
assert.equal(detectGenre("Türk Sanat Müziği", "hicran"), "tsm");
assert.deepEqual(detectThemes("Gurbette anneme duyduğum özlem ve hasret"), ["hasret"]);
const arabesk = retrieveLexicalPacket({
  musicDNA: "Turkish Arabesk",
  requestText: "Geçim sıkıntısı yüzünden ailesine yetemeyen bir insanın hikâyesi; yoksulluk ve alın teri",
  limit: 5
});
assert.equal(arabesk.genre, "arabesk");
assert.ok(arabesk.records.length > 0 && arabesk.records.length <= 5);
assert.ok(arabesk.records.some(x => x.expression === "ekmek kavgası" || x.expression === "alın teri" || x.expression === "geçim derdi"));
assert.match(arabesk.instruction, /zorunda değilsin/);
const tsm = retrieveLexicalPacket({ musicDNA: "Türk Sanat Müziği", requestText: "kavuşamayan iki insan, hicran ve vuslat" });
assert.equal(tsm.genre, "tsm");
assert.ok(tsm.records.some(x => x.expression === "hicran" || x.expression === "vuslat"));
const folk = retrieveLexicalPacket({ musicDNA: "Türk Halk Müziği", requestText: "gurbette annesinin yolunu gözleyen biri" });
assert.equal(folk.genre, "folk");
assert.ok(folk.records.length > 0);
const noMatch = retrieveLexicalPacket({ musicDNA: "Modern Trap", requestText: "gece ve şehir" });
assert.equal(noMatch.genre, null);
assert.deepEqual(noMatch.records, []);
console.log("lyric-language-libraries: all tests passed");
