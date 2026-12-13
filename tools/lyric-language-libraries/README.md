# Turkish Lyric Language Libraries

Three separate starter collections share one record schema and one small deterministic selector:

- `anadolu-halk-ozanlik.json`
- `turk-sanat-muzigi-gufte.json`
- `turk-arabesk-duygu.json`

Fantezi intentionally has no fourth large dictionary in v1.0: it can use a restrained blend of Pop and Arabesk guidance later.

## Status and scope

This is a curated starter lexicon, not a complete or fully corpus-validated dictionary. The collections distinguish:
- `source-attested`: expression documented in a cited scholarly source as appearing in a poet's work. This means attested use, not that the poet invented the expression.
- `general-language`: common Turkish expression or established literary vocabulary, not attributed to a particular artist.
- `curated-guidance`: editorially composed retrieval cue, not a quotation or traditional fixed idiom.

No existing song lyrics are included. Example phrases and guidance are not intended to imitate any individual living artist.

## Retrieval

The browser bundle is reproducibly generated from the three JSON collections and shared selector:

```bash
python scripts/build-stage293-lexical-runtime.py .
```

The generator validates required record fields, unique IDs and provenance labels before writing `stage293-lyric-language-libraries.js`.

`selector.js` exports:
- `detectGenre(musicDNA, requestText)`
- `detectThemes(requestText)`
- `retrieveLexicalPacket({ musicDNA, requestText, region, tradition, limit })`

The selector returns at most 8 records (default 6) and a concise genre instruction. It returns no packet for unrelated Music DNA. Region and tradition filters are optional. If no region is selected, it does not invent dialect markers.

## Integration contract

At the existing lyrics-generation call site, call `retrieveLexicalPacket` in-process and append only its `instruction` to the already assembled prompt. Do not add another Gemini request. Do not append all JSON collections. Do not duplicate the shared naturalness core or primary Music DNA lens. The expressions are optional retrieval hints, never mandatory tokens.

Recommended shape:

```js
const lexicalPacket = retrieveLexicalPacket({
  musicDNA: selectedMusicDNA,
  requestText: userTopicAndRequest,
  region: selectedRegion || "",
  tradition: selectedTradition || ""
});
const finalPrompt = existingPrompt + "\n\n" + lexicalPacket.instruction;
```

This package is deliberately isolated under `tools/` until the actual production call site and module conventions are inspected. It does not change generation, scoring, review, UI, Android, or deployment behavior by itself.

## Example user commands

**Arabesk**
> Türk Arabesk DNA'sında; geçim sıkıntısı yüzünden ailesine yetemeyen bir insanın hikâyesini anlat. Yaşayan, doğal Türkçe kullan. “ekmek kavgası”, “alın teri” ve “emeğinin karşılığını alamamak” ifadelerini yalnızca doğal durdukları yerde geçir. Güçlü ve akılda kalıcı bir nakarat yaz.

**Halk müziği**
> Anadolu halk müziği ve âşık geleneğinde; gurbette yaşayan bir insanın annesine duyduğu özlemi anlat. Sade, yaşayan halk dili kullan. “hâl hatır sormak” ve “yolunu gözlemek” ifadelerini hikâyeye uygunsa geçir. Yapay yöresel şive kullanma.

**Türk sanat müziği**
> Türk sanat müziği güfte anlayışında, klasik ama anlaşılır bir dille kavuşamayan iki insanı anlat. “hicran”, “vuslat” ve “sitem” kelimelerini anlamlarına uygun biçimde kullan; eski kelimeleri sırf süs için çoğaltma. Güfte akışını, vurgu ve hece uyumunu gözet.

**Deyiş / nefes**
> Alevi-Bektaşi deyiş geleneğinde, yol kardeşliği ve insan sevgisini anlatan özgün bir deyiş yaz. Bu geleneğin kavramlarını yalnızca anlamları doğru yerde kullan; inanç ve erkân terimlerini dekor olarak ekleme. Mevcut bir deyişi taklit etme veya sözlerini kullanma.

**Fantezi**
> Türk fantezi DNA'sında; pop kadar akılda kalıcı ama arabesk kadar duygulu bir ayrılık hikâyesi yaz. Güncel ve doğal Türkçe kullan; ağır eski kelimeleri ve hazır arabesk kalıplarını zorlamadan kaçın.

## Sources and research notes

1. Uğur Özgür (2022), “Karacaoğlan’ın Şiirlerinde Deyimlerin Varlığı”, *ANKARAD* 3(6), 401–415. DOI: 10.53838/ankarad.1220475. Supports the listed Karacaoğlan-attested idiom records. It documents usage in poems; it does not prove authorship or coinage.\n2. Cafer Özdemir & Ahmet Dağlı (2015), “Halk Şairlerinin Diliyle Deyimler”, *Dede Korkut Türk Dili ve Edebiyatı Araştırmaları Dergisi* 4(8), 101–110. Supports the distinction between communal/anonymous idioms and poets’ use or adaptation of them.
3. Nagehan Kıroğlan & Faruk Çolak (2025), “Karacaoğlan Şiirlerinde Atasözlerinin İşlevleri Üzerine Bir İnceleme”, *Milli Kültür Araştırmaları Dergisi* 9(2). Supports the role of inherited proverbial language in folk poetry.
4. Mehmet Sait Halim Gençoğlu (2018), “Türk Mûsikîsi’nde Güfte–Beste Münâsebeti”, *Konservatoriya* 4(42). Supports attention to prosody, aruz, phonetic and grammatical rules in lyric–melody fit.
5. Halil Bunsuz (2025), “Arabesk Müzik Kültüründe Nasihat”, *Akademik Dil ve Edebiyat Dergisi* 9(3). Examines Arabesk themes including abandonment, melancholy, inequality and also justice, loyalty, compassion, hope and social advice.
6. Martin Stokes (1992), *The Arabesk Debate: Music and Musicians in Modern Turkey*, Oxford University Press. Context for Arabesk's social and urban emotional narratives.\n7. Ali Rıza Özdemir (2022), “Alevi-Bektaşi Yolunda İkrar Kavramının Kuramsal Çerçevesi”, *Kültür Araştırmaları Dergisi* 12, DOI: 10.46250/kulturder.1067909.\n8. Ufuk Yıldız (2023), “Alevi-Bektaşi Metinlerinde Söz Varlığı: Yol Örneği”, *Türk Kültürü ve Hacı Bektaş Veli Araştırma Dergisi* 108.\n9. Zeynep Oktay & Ulaş Özdemir (2025, online; journal issue May 2026), “Deyiş in Transmission: Alevi Poetry and Music as Religious Tradition”, *New Perspectives on Turkey* 74, DOI: 10.1017/npt.2025.10045. Supports deyiş/nefes context, oral transmission, common quatrain form, syllabic meter, mersiye and miraçlama distinctions.\n10. Türk Dil Kurumu, *Güncel Türkçe Sözlük*, “taylak”: halk ağzında at veya deve yavrusu. Included as a contextual rural word, not attributed to a poet or region.

The initial collections intentionally favor a small number of interpretable records over a large undifferentiated word dump. Expand only with source-backed additions and observed generation/test needs.
