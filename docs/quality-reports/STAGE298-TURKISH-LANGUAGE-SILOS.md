# Turkish lyric language silos — Stage298

This change adds curated vocabulary data; it does not yet change generation routing or runtime loading. Runtime integration must be a separate, regression-tested step.

## Added silos
- `turk-yasayan-gunluk-dil.json`: 30 shared contemporary idioms and conversational expressions.
- `turk-halk-muzigi-soz-varligi.json`: 40 folk, Anatolian minstrel, and Alevi-Bektashi concept records.
- `turk-arabesk-duygu-ek-kutuphanesi.json`: 25 Arabesk emotional/social expressions.
- `turk-sanat-muzigi-gufte-ek-kutuphanesi.json`: 20 classical and bridge-register expressions.

Each record carries a meaning, emotional associations, tradition/register, provenance, source references and usage guidance. These are contextual retrieval candidates, never a word-stuffing list or rhyme bank.

## Research basis
- TDK Türkiye Türkçesi Ağız Araştırmaları Veri Tabanı (regional speech research and publications): https://agiz.tdk.gov.tr/
- TDK, Yeni Derleme Sözlüğü Üzerine, Ağız Çalıştayı Bildirileri (2024): https://tdk.gov.tr/wp-content/uploads/2024/10/Agiz-Calistayi-Bildirileri-3.10.2024-TDK.pdf
- TDK, Türkiye Türkçesi Ağız Araştırmaları Çalıştayı Bildirileri (Derleme Sözlüğü history and scope): https://tdk.gov.tr/wp-content/uploads/2022/12/son-989-Turkiye-Turkcesi-Agiz-Arastirmalari-Calistayi-Bildirileri.pdf
- Özgür, “Karacaoğlan’ın Şiirlerinde Deyimlerin Varlığı” (2022): https://dergipark.org.tr/tr/pub/ankarad/article/1220475
- Yıldız, “Alevi-Bektaşi Metinlerinde Söz Varlığı: Yol Örneği” (2023): https://dergipark.org.tr/en/pub/tkhcbva/article/1266019
- Özdemir, “Alevi-Bektaşi Yolunda İkrar Kavramının Kuramsal Çerçevesi” (2022): https://dergipark.org.tr/tr/pub/kulturder/article/1067909
- Korkmaz, “Türk Musiki Tarihinin Kaynağı Olarak Güfte Mecmuaları” (doctoral thesis, 2021): https://avesis.istanbul.edu.tr/tezler/3e3d8d02-6800-4abe-ae51-2e839f4e6406/turk-musiki-tarihinin-kaynagi-olarak-gufte-mecmualari
- TDK Turkish Dictionary portal: https://sozluk.gov.tr/

## Editorial and cultural safeguards
1. Distinguish contemporary standard Turkish, traditional poetic register, and geographically attested dialect forms.
2. Never invent a regional pronunciation or apply one generic “Black Sea accent”. Build separate regional datasets only after checking local linguistic publications and native-speaker usage.
3. Alevi-Bektashi terms are culturally situated. Do not treat ritual concepts as decorative rhymes; preserve their meanings and context.
4. Classical diction is optional and sparse. A modern Turkish classical-style lyric may be better served by clear contemporary wording.
5. Arabesk is not synonymous with romantic heartbreak; include social injustice, labor, class inequality, dignity, anger, resilience and recovery.
6. No record is mandatory. The model should retrieve by theme, emotion, tradition, narrator and setting, then use only what sounds natural.
7. Do not copy protected lyrics or imitate a living artist. Learn broad linguistic traits and historical traditions; produce original wording.
8. A dictionary entry is not evidence that an expression belongs to every region or every genre. Provenance labels must remain visible.

## Next engineering step
Add a loader/retrieval adapter that selects records by primary Music DNA, lyric language, theme, emotional arc and region. Apply a low token budget and a strict anti-stuffing rule. Add tests for:
- no dialect contamination in non-regional songs;
- no classical vocabulary forced into everyday folk lyrics;
- no ritual terminology outside relevant Alevi-Bektashi contexts;
- no automatic table/cup/tea/kitchen story bias;
- no forced rhyme or grammar distortion;
- preserved story coherence and existing generation routes.
