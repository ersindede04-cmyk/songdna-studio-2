'use strict';
const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const lexical=require('../tools/lyric-language-libraries/selector.js');
const prompt=fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');

test('traditional folk forms are routed independently from regional identity',()=>{
 const forms=[
  ['Bozlak','bozlak'],['Türkü','turku'],['Zeybek','zeybek'],['Horon','horon'],
  ['Atma türkü','atmaTurku'],['Maya','maya'],['Hoyrat','hoyrat'],['Barak','barak'],
  ['Halay','halay'],['Karşılama','karsilama'],['Roman havası','karsilama']
 ];
 for(const [label,expected] of forms){
  const packet=lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',tradition:label,requestText:'hasret ve gurbet',region:'Ege'});
  assert.equal(packet.genre,'folk',label+' must remain within THM');
  assert.equal(packet.formProfile,expected,label+' form routing');
  assert.ok(packet.records.length>0,label+' must retain relevant shared folk vocabulary');
  assert.match(packet.instruction,/Bölge, müzik formu ve ozan[/]deyiş geleneği ayrı boyutlardır/);
 }
});

test('form labels do not become fake regional dialects or named ozan traditions',()=>{
 const packet=lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',tradition:'Bozlak',requestText:'hasret ve gurbet',region:'Kars'});
 assert.equal(packet.formProfile,'bozlak');
 assert.equal(packet.traditionProfile,null);
 assert.ok(packet.records.every(r=>!r.expression.includes('gari')),'Kars must not inherit Ege dialect');
});

test('named folk traditions remain distinct from folk forms',()=>{
 const karaca=lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',tradition:'Karacaoğlan',requestText:'sevda ve güzellik'});
 assert.equal(karaca.traditionProfile,'karacaoglan');
 const hatayi=lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',tradition:'Şah Hatayi',requestText:'Alevi-Bektaşi deyişi, ikrar ve yol erkânı'});
 assert.equal(hatayi.traditionProfile,'hatayi');
 const zeybek=lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',tradition:'Zeybek',requestText:'yiğitlik ve onur'});
 assert.equal(zeybek.traditionProfile,null);
 assert.equal(zeybek.formProfile,'zeybek');
});

test('TSM, Arabesk and Fantezi remain separate; modern genres do not inherit folk forms',()=>{
 assert.equal(lexical.retrieveLexicalPacket({musicDNA:'Türk Sanat Müziği',requestText:'hicran ve vuslat'}).genre,'tsm');
 assert.equal(lexical.retrieveLexicalPacket({musicDNA:'Türk Arabesk',requestText:'geçim derdi ve yoksulluk'}).genre,'arabesk');
 assert.equal(lexical.retrieveLexicalPacket({musicDNA:'Türk Fantezi',requestText:'ayrılık ve özlem'}).genre,'fantezi');
 const modern=lexical.retrieveLexicalPacket({musicDNA:'Modern Trap / Drill',tradition:'Bozlak',requestText:'hasret ve gurbet'});
 assert.equal(modern.genre,'trap');
 assert.equal(modern.formProfile,null);
 assert.doesNotMatch(modern.instruction,/Bozlak formu|Zeybek formu|Horon formu/);
});

test('Stage288 passes the selected subgenre/form to the existing lexical selector',()=>{
 assert.match(prompt,/c\.subgenre_or_scene/);
 assert.match(prompt,/c\.selectedForm/);
 assert.match(prompt,/library\.retrieveLexicalPacket/);
 assert.match(prompt,/GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE/);
});

test('no new audit engine, Gemini request or API-key edit is introduced',()=>{
 const source=fs.readFileSync(path.join(root,'tools/lyric-language-libraries/selector.js'),'utf8');
 assert.doesNotMatch(source,/fetch\s*\(|XMLHttpRequest|postGemini|\/api\//);
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/postGemini\('\/api\/lyrics',prompt\)/);
 assert.doesNotMatch(app,/stage351.*api.?key/i);
});

test('the selected cultural profile is visible beside the primary Music DNA control',()=>{
 const html=fs.readFileSync(path.join(root,'index.html'),'utf8');
 const generator=html.indexOf('<div class="tab-panel active" id="generatorPanel">');
 const primary=html.indexOf('id="easyPrimaryDnaField"');
 const profile=html.indexOf('id="stage351FolkProfileField"');
 assert.ok(generator>=0 && primary>generator && profile>primary,'profile selector must be inside the visible generator, immediately after primary Music DNA');
 assert.match(html,/stage351-folk-profile-visibility/);
 assert.match(html,/turkish folk\\|anatolian folk/);
 assert.match(html,/Seçtiğin geleneğin söz varlığı Gemini’ye/);
});

test('selected Mahzuni, Hatayi and Alevi-Bektaşi libraries reach Gemini lexical guidance',()=>{
 require('../stage293-lyric-language-libraries.js');
 require('../stage288-complete-prompt-synthesis.js');
 const build=globalThis.buildStage293LexicalGuidance;
 assert.equal(typeof build,'function');
 const mahzuni=build({dna:'Türk Halk Müziği',language:'Turkish',tradition:'Âşık Mahzuni Şerif',userStoryRequest:'emek, geçim ve adalet'});
 assert.match(mahzuni,/Bağlama uygun söz varlığı adayları/);
 assert.match(mahzuni,/alın teri|ekmek kavgası|hak hukuk|gariban/);
 const hatayi=build({dna:'Türk Halk Müziği',language:'Turkish',tradition:'Şah Hatayi',userStoryRequest:'niyaz, hakikat ve yol'});
 assert.match(hatayi,/Bağlama uygun söz varlığı adayları/);
 assert.match(hatayi,/Hakk|Hû|niyaz|erenler|pir/);
 const alevi=build({dna:'Türk Halk Müziği',language:'Turkish',tradition:'Alevi-Bektaşi deyiş / nefes',userStoryRequest:'ikrar, rızalık ve yol'});
 assert.match(alevi,/Bağlama uygun söz varlığı adayları/);
 assert.match(alevi,/ikrar|rızalık|erkân/);
});

test('generic Turkish Folk Music does not inject selected-tradition ritual vocabulary',()=>{
 const packet=lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',requestText:'gurbet ve hasret'});
 assert.equal(packet.traditionProfile,null);
 assert.ok(packet.records.every(x=>!/(ikrar|erkân|rızalık|talip|musahip|cem|semah|Hû|miraçlama)/i.test(x.expression)));
 assert.doesNotMatch(packet.instruction,/ikrar|erkân|rızalık|talip|musahip|miraçlama/i);
});
