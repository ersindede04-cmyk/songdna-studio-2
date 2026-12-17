'use strict';
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const root = path.join(__dirname, '..');
const lexical = require('../tools/lyric-language-libraries/selector.js');
const libDir = path.join(root, 'tools', 'lyric-language-libraries');
const files = ["anadolu-halk-ozanlik.json","turk-sanat-muzigi-gufte.json","turk-arabesk-duygu.json","turk-yasayan-gunluk-dil.json","turk-halk-muzigi-soz-varligi.json","turk-halk-karacaoglan-profili.json","turk-halk-alevi-bektasi-deyis.json","turk-halk-mahzuni-toplumsal-dil.json","turk-halk-modern-turku-dili.json","turk-halk-yoresel-agiz-sozvarligi.json","turk-halk-hatayi-soz-varligi.json","turk-halk-pir-sultan-abdal-sozvarligi.json","turk-halk-asik-veysel-soz-varligi.json","turk-halk-abdullah-papur-soz-varligi.json","turk-halk-ozan-arif-soz-varligi.json","turk-arabesk-duygu-ek-kutuphanesi.json","turk-sanat-muzigi-gufte-ek-kutuphanesi.json","turk-modern-pop-sozluk.json","turk-modern-hiphop-rap-sozluk.json","turk-modern-trap-sozluk.json","turk-duygusal-trap-melodic-rap-sozluk.json","turk-modern-rock-sozluk.json","turk-dance-pop-sozluk.json","turk-house-sozluk.json","turk-afro-house-sozluk.json","turk-elektronik-muzik-sozluk.json"];
test('Stage346 source collections contain 535 valid records', () => {
  let total = 0;
  for (const file of files) {
    const data = JSON.parse(fs.readFileSync(path.join(libDir, file), 'utf8'));
    assert.ok(data.records.length > 0, file);
    total += data.records.length;
    const ids = new Set();
    for (const record of data.records) {
      assert.ok(record.id && record.expression && record.meaning && record.usageGuidance, record.id);
      assert.ok((record.themes || record.emotion || []).length > 0, record.id);
      assert.ok(!ids.has(record.id), 'duplicate id: ' + record.id);
      ids.add(record.id);
    }
  }
  assert.equal(total, 535);
});
test('distinct folk-poet profiles retrieve only their own cultural vocabulary', () => {
  const cases = [
    ['Âşık Veysel','insan sevgisi, irfan ve sabır','asikVeysel','gönül gözü'],
    ['Abdullah Papur','gurbet, yoksulluk ve ayrılık','abdullahPapur','gurbet'],
    ['Ozan Arif','memleket, tarih ve destan','ozanArif','destan']
  ];
  for (const [tradition,requestText,expected,expression] of cases) {
    const packet = lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',tradition,requestText});
    assert.equal(packet.traditionProfile,expected,tradition);
    assert.ok(packet.records.some(x=>x.expression===expression),tradition);
  }
  const ordinary = lexical.retrieveLexicalPacket({musicDNA:'Türk Halk Müziği',requestText:'insan sevgisi, memleket ve gurbet'});
  assert.equal(ordinary.traditionProfile,null);
  assert.ok(ordinary.records.every(x=>!['gönül gözü','destan','tarih şuuru'].includes(x.expression)));
});
test('theme detection uses the full genre vocabulary, not only a small fixed emotion list', () => {
  const detected = lexical.detectThemes('Hayat mücadelesi, özgüven ve kendi değerini bilmek');
  assert.ok(detected.some(theme => theme === 'özgüven'));
  const rap = lexical.retrieveLexicalPacket({
    musicDNA: 'Hip-Hop / Rap',
    requestText: 'hayat mücadelesi ve özgüven',
    limit: 5
  });
  assert.ok(rap.records.length > 0);
  assert.ok(rap.records.some(record => ['flow', 'punchline', 'lafı gediğine koymak'].includes(record.expression)));
});
test('primary Music DNA selects its own modern vocabulary family', () => {
  const cases = [
    ['Turkish Pop','aşk ve özlem','pop'],
    ['Hip-Hop / Rap','hayat mücadelesi ve özgüven','rap'],
    ['Modern Trap / Drill','özgürlük ve öfke','trap'],
    ['Emotional Trap / Melodic Rap','yalnızlık ve özlem','melodicTrap'],
    ['Alternative Rock','başkaldırı ve özgürlük','rock'],
    ['Dance Pop','heyecan ve dans','dancePop'],
    ['Deep House','huzur ve yakınlık','house'],
    ['Afro House','birlik ve coşku','afroHouse'],
    ['Electronic Music','umut ve dönüşüm','electronic']
  ];
  for (const [dna, brief, expected] of cases) {
    const result = lexical.retrieveLexicalPacket({musicDNA:dna,requestText:brief,limit:5});
    assert.equal(result.genre, expected, dna);
    assert.ok(result.records.length > 0, dna);
    assert.ok(result.records.length <= 5, dna);
  }
});
test('modern genre packets do not leak ritual or classical diction', () => {
  for (const dna of ['Turkish Pop','Modern Trap','Alternative Rock','Afro House']) {
    const result = lexical.retrieveLexicalPacket({musicDNA:dna,requestText:'aşk, özlem, umut ve hayat mücadelesi'});
    for (const record of result.records) assert.doesNotMatch(record.expression, /ikrar|talip|yol erkânı|miraçlama/i);
  }
});
test('English and hybrid expressions require an explicit code-switch request and remain capped at one', () => {
  const defaultTurkish = lexical.retrieveLexicalPacket({
    musicDNA:'Emotional Trap / Melodic Rap',
    requestText:'yalnızlık ve özlem',
    limit:6
  });
  assert.equal(defaultTurkish.records.filter(x => x.language && x.language !== 'tr').length,0);
  const explicitCodeSwitch = lexical.retrieveLexicalPacket({
    musicDNA:'Modern Trap',
    requestText:'özgüven, vibe, flex; İngilizce code-switch hook kullan',
    limit:6
  });
  const mixed = explicitCodeSwitch.records.filter(x => x.language && x.language !== 'tr');
  assert.ok(mixed.length <= 1);
  assert.ok(mixed.length > 0);
  assert.match(explicitCodeSwitch.instruction,/zorunlu değildir/);
  assert.match(explicitCodeSwitch.instruction,/en fazla bir/);
});
test('traditional collections remain separately routed', () => {
  assert.equal(lexical.detectGenre('Turkish Folk Music',''), 'folk');
  assert.equal(lexical.detectGenre('Turkish Classical Art Music',''), 'tsm');
  assert.equal(lexical.detectGenre('Turkish Arabesk',''), 'arabesk');
  assert.equal(lexical.detectGenre('Modern Trap',''), 'trap');
});
test('lexical candidates must match the requested theme, not just share a generic word', () => {
  const cases = [
    ['Turkish Pop', 'yakınlık ve birlikte yeniden başlamak', 'pop'],
    ['Modern Trap / Drill', 'özgürlük, kişisel sınırlar ve karar', 'trap'],
    ['Emotional Trap / Melodic Rap', 'özlem, hatıra ve söylenememiş sözler', 'melodicTrap'],
    ['Afro House', 'birlik, topluluk ve coşku', 'afroHouse'],
    ['Alternative Rock', 'baskı, başkaldırı ve özgürlük', 'rock']
  ];
  for (const [musicDNA, requestText, expectedGenre] of cases) {
    const result = lexical.retrieveLexicalPacket({ musicDNA, requestText, limit: 5 });
    assert.equal(result.genre, expectedGenre, musicDNA);
    assert.ok(result.records.length > 0, musicDNA);
    assert.ok(result.records.length <= 5, musicDNA);
    for (const record of result.records) {
      assert.ok(record.expression && record.meaning && record.usageGuidance, record.expression);
    }
  }
});
test('unrelated subject matter does not pull lexical candidates through incidental word overlap', () => {
  for (const musicDNA of ['Turkish Pop', 'Modern Trap', 'Afro House', 'Alternative Rock']) {
    const result = lexical.retrieveLexicalPacket({
      musicDNA,
      requestText: 'nötron yıldızlarının kuantum fiziği ve galaksi kümelerinin oluşumu',
      limit: 5
    });
    assert.equal(result.records.length, 0, musicDNA);
  }
});
test('modern genre packets never import classical or ritual-only vocabulary', () => {
  const modernGenres = ['Turkish Pop', 'Modern Trap', 'Hip-Hop / Rap', 'Afro House', 'Electronic Music'];
  const forbidden = /cânân|nigâr|hicran|firak|vuslat|visal|şeb-i hicrân|dil-i nâlân|ikrar|rızalık|erkân|yol eri|yol kardeşi|deyiş|nefes/i;
  for (const musicDNA of modernGenres) {
    const result = lexical.retrieveLexicalPacket({
      musicDNA,
      requestText: 'aşk, özlem, yalnızlık, aidiyet ve umut',
      limit: 6
    });
    for (const record of result.records) assert.doesNotMatch(record.expression, forbidden, musicDNA);
  }
});
test('new genre expressions remain optional and carry context guidance', () => {
  const cases = [
    ['Turkish Pop', 'kendime yeniden dönmek', 'kendime yeniden dönmek'],
    ['Modern Trap', 'özgürlük ve kendi kararını vermek', 'kendi rotam'],
    ['Afro House', 'birlik ve aynı ritmi hissetmek', 'aynı nabızda'],
    ['Emotional Trap', 'özlem ve hatıra', 'aklımın bir köşesinde']
  ];
  for (const [musicDNA, requestText, expression] of cases) {
    const result = lexical.retrieveLexicalPacket({ musicDNA, requestText, limit: 6 });
    assert.ok(result.records.some(record => record.expression === expression), musicDNA + ': ' + expression);
    assert.match(result.instruction, /zorunlu değildir/);
    assert.ok(result.records.every(record => record.usageGuidance), musicDNA);
  }
});
test('browser runtime exposes the same selector API without CommonJS', () => {
  const source = fs.readFileSync(path.join(root,'stage293-lyric-language-libraries.js'),'utf8');
  assert.ok(!source.includes('require(') && !source.includes('module.exports'));
  const context = vm.createContext({});
  vm.runInContext(source,context);
  assert.equal(context.MelodyDNALexicalLibraries.detectGenre('Modern Trap',''),'trap');
  assert.equal(context.MelodyDNALexicalLibraries.detectFolkProfile('Şah Hatayi',''),'hatayi');
  assert.ok(context.MelodyDNALexicalLibraries.retrieveLexicalPacket({musicDNA:'Turkish Pop',requestText:'aşk ve özlem'}).records.length);
});
test('Stage288 still calls the unchanged retrieveLexicalPacket contract', () => {
  const source = fs.readFileSync(path.join(root,'stage288-complete-prompt-synthesis.js'),'utf8');
  assert.ok(source.includes('library.retrieveLexicalPacket'));
  assert.ok(!source.includes('postGemini') && !source.includes('fetch(') && !source.includes('/api/'));
});

test('Stage346 editorial refinements remove awkward fragments and preserve natural phrasing', () => {
  const expected = [
    ['turk-modern-pop-sozluk.json','stage343-modern-pop-sozluk-005','kendime yeniden dönmek'],
    ['turk-modern-pop-sozluk.json','stage343-modern-pop-sozluk-007','birlikte yeniden başlamak'],
    ['turk-afro-house-sozluk.json','stage343-turk-afro-house-sozl-004','ritme bırak kendini'],
    ['turk-afro-house-sozluk.json','stage343-turk-afro-house-sozl-005','kalabalıkta aynı duyguda buluşmak'],
    ['turk-afro-house-sozluk.json','stage343-turk-afro-house-sozl-007','tempo yavaşça yükseliyor'],
    ['turk-arabesk-duygu.json','research-exp-arabesk-duygu-006','güvenimin kırıldığı an'],
    ['turk-modern-hiphop-rap-sozluk.json','stage343-modern-hiphop-rap--002','sonucunu ben üstlendim'],
    ['turk-elektronik-muzik-sozluk.json','stage343-turk-elektronik-muzi-005','bir an sonsuz gibi'],
    ['turk-elektronik-muzik-sozluk.json','stage343-turk-elektronik-muzi-008','başka bir hâle gelmek']
  ];
  for (const [file,id,expression] of expected) {
    const data = JSON.parse(fs.readFileSync(path.join(libDir,file),'utf8'));
    const record = data.records.find(item => item.id === id);
    assert.ok(record, id);
    assert.equal(record.expression, expression, id);
    assert.ok(record.meaning && record.usageGuidance, id);
  }
});
test('Stage343 modern genre packets retrieve relevant vocabulary without traditional-register leakage', () => {
  const cases = [
    ['Turkish Pop','kimlik ve özsaygı','pop','kendime yeniden dönmek'],
    ['Modern Trap','özgürlük ve baskı','trap',null],
    ['Emotional Trap / Melodic Rap','özlem ve ayrılık','melodicTrap',null],
    ['Afro House','birlik, dans ve coşku','afroHouse','kalabalıkta aynı duyguda buluşmak'],
    ['Electronic Music','anı, zaman ve özlem','electronic','yansıyan anılar']
  ];
  for (const [dna,brief,genre,expectedExpression] of cases) {
    const result = lexical.retrieveLexicalPacket({musicDNA:dna,requestText:brief,limit:5});
    assert.equal(result.genre,genre,dna);
    assert.ok(result.records.length > 0,dna);
    if (expectedExpression) assert.ok(result.records.some(record => record.expression === expectedExpression),dna);
    for (const record of result.records) {
      assert.doesNotMatch(record.expression,/ikrar vermek|yol erkânı|talip|miraçlama|dil-i nâlân|şeb-i hicrân|bezm-i yârân|sîne-i pür-hûn/i,dna);
    }
  }
});
