"use strict";
const assert = require("node:assert/strict");
const { detectGenre, detectThemes, retrieveLexicalPacket } = require("./selector");

assert.equal(detectGenre("Turkish Arabesk", "yoksulluk ve adaletsizlik"), "arabesk");
assert.equal(detectGenre("Türk Halk Müziği", "anneme hasret"), "folk");
assert.equal(detectGenre("Türk Sanat Müziği", "hicran"), "tsm");
assert.equal(detectGenre("Türk Fantezi", "ayrılık"), "fantezi");
assert.ok(detectThemes("Gurbette anneme duyduğum özlem ve hasret").includes("hasret"));
assert.ok(detectThemes("Gurbette anneme duyduğum özlem ve hasret").includes("aile"));
assert.ok(!detectThemes("Alevi-Bektaşi deyişinde ikrar ve yol erkânı").includes("hayat_mucadelesi"));
assert.ok(detectThemes("İşsizlik ve geçim derdi").includes("hayat_mucadelesi"));
assert.ok(detectThemes("Hak arıyorum").includes("adalet"));
const arabesk = retrieveLexicalPacket({
  musicDNA: "Turkish Arabesk",
  requestText: "Geçim sıkıntısı yüzünden ailesine yetemeyen bir insanın hikâyesi; yoksulluk ve alın teri",
  limit: 5
});
assert.equal(arabesk.genre, "arabesk");
assert.ok(arabesk.records.length > 0 && arabesk.records.length <= 5);
assert.ok(arabesk.records.some(x => x.expression === "ekmek kavgası" || x.expression === "alın teri" || x.expression === "geçim derdi"));
assert.match(arabesk.instruction, /zorunda değilsin/);
const tsmInflected = retrieveLexicalPacket({ musicDNA: "Türk Sanat Müziği", requestText: "kavuşamayan iki insanın hicranı ve vuslatı" });
assert.ok(tsmInflected.records.some(x => x.expression === "hicran"), "hicranı should match the curated hicran root");
assert.ok(tsmInflected.records.some(x => x.expression === "vuslat"), "vuslatı should match the curated vuslat root");
const genericOverlap = retrieveLexicalPacket({ musicDNA: "Türk Sanat Müziği", requestText: "kendi yolunu seçen birinin gece planı" });
assert.ok(!genericOverlap.records.some(x => ["kendi", "gece"].includes(x.expression)), "generic word overlap must not retrieve records");
const unrelatedInflection = retrieveLexicalPacket({ musicDNA: "Türk Sanat Müziği", requestText: "nötron yıldızlarının kuantum fiziği" });
assert.deepEqual(unrelatedInflection.records, [], "unrelated inflected wording must not retrieve lexical hints");
const tsm = retrieveLexicalPacket({ musicDNA: "Türk Sanat Müziği", requestText: "kavuşamayan iki insan, hicran ve vuslat" });
assert.equal(tsm.genre, "tsm");
assert.ok(tsm.records.some(x => x.expression === "hicran" || x.expression === "vuslat"));
const folk = retrieveLexicalPacket({ musicDNA: "Türk Halk Müziği", requestText: "gurbette annesinin yolunu gözleyen biri" });
assert.equal(folk.genre, "folk");
assert.ok(folk.records.length > 0);
assert.ok(folk.records.every(x => !/ikrar|yol erkânı|miraçlama|mersiye|muhabbet \(deyiş/i.test(x.expression)));
const deyiş = retrieveLexicalPacket({ musicDNA: "Türk Halk Müziği", requestText: "Alevi-Bektaşi deyişinde ikrar ve yol erkânı", tradition: "deyiş" });
assert.ok(deyiş.records.some(x => /ikrar/.test(x.expression)));
const fantezi = retrieveLexicalPacket({ musicDNA: "Türk Fantezi", requestText: "duygulu ama akılda kalıcı bir ayrılık hikâyesi" });
assert.equal(fantezi.genre, "fantezi");
assert.match(fantezi.instruction, /popun anlaşılır/i);
const modernTrap = retrieveLexicalPacket({ musicDNA: "Modern Trap", requestText: "gece ve şehir" });
assert.equal(modernTrap.genre, "trap");
assert.ok(modernTrap.records.some(x => x.expression === "geceye karışmak"));
const noTheme = retrieveLexicalPacket({ musicDNA: "Turkish Arabesk", requestText: "Arabesk üret" });
assert.deepEqual(noTheme.records, []);

const karaca = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Karacaoğlan",requestText:"Karacaoğlan geleneğinde sevda ve güzellik"});
assert.equal(karaca.traditionProfile,"karacaoglan");
assert.ok(karaca.records.some(x=>x.expression==="yâr" || x.expression==="sevdalanmak"));
const hatayi = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Şah Hatayi",requestText:"Alevi-Bektaşi deyişi, ikrar ve yol erkânı"});
assert.equal(hatayi.traditionProfile,"hatayi");
assert.ok(hatayi.records.some(x=>x.expression==="ikrar"));
const pirSultan = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Pir Sultan Abdal",requestText:"adalet, zulme karşı durmak ve halkın sesi"});
assert.equal(pirSultan.traditionProfile,"pirSultan");
assert.ok(pirSultan.records.some(x=>x.expression==="zulme karşı durmak" || x.expression==="halkın sesi"));
const mahzuni = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Âşık Mahzuni Şerif",requestText:"adalet, emek ve yoksulluk"});
assert.equal(mahzuni.traditionProfile,"mahzuni");
assert.ok(mahzuni.records.some(x=>x.expression==="alın teri" || x.expression==="hak hukuk"));
const veysel = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Âşık Veysel",requestText:"insan sevgisi, irfan ve sabır"});
assert.equal(veysel.traditionProfile,"asikVeysel");
assert.ok(veysel.records.some(x=>x.expression==="gönül gözü"));
const papur = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Abdullah Papur",requestText:"gurbet, yoksulluk ve ayrılık"});
assert.equal(papur.traditionProfile,"abdullahPapur");
assert.ok(papur.records.some(x=>x.expression==="gurbet"));
const ozanArif = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Ozan Arif",requestText:"memleket, tarih ve destan"});
assert.equal(ozanArif.traditionProfile,"ozanArif");
assert.ok(ozanArif.records.some(x=>x.expression==="destan"));
const modernTurku = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",tradition:"Modern Türkü",requestText:"aidiyet ve kendi yolunu çizmek"});
assert.equal(modernTurku.traditionProfile,"modernTurku");
assert.ok(modernTurku.records.length>0);
const regional = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",region:"Ege",requestText:"Ege yöresinde gündelik konuşma"});
assert.equal(regional.traditionProfile,"regional");
assert.ok(regional.records.some(x=>x.expression==="gari"));
const ordinaryFolk = retrieveLexicalPacket({musicDNA:"Türk Halk Müziği",requestText:"gurbette annesinin yolunu gözleyen biri"});
assert.equal(ordinaryFolk.traditionProfile,null);
assert.ok(ordinaryFolk.records.every(x=>!/(ikrar|talip|yol erkânı|miraçlama|cem \/ meydan)/i.test(x.expression)));

console.log("lyric-language-libraries: all tests passed");
