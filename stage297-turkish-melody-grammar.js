/* Stage297: Turkish tradition-specific melody/prosody writing guidance.
 * This adapts lyrics to documented musical grammar without changing production DNA.
 */
(function (root) {
  'use strict';

  function normalize(value) {
    return String(value || '').normalize('NFKC').toLocaleLowerCase('tr-TR')
      .replace(/[‐‑‒–—]/g, '-').replace(/[^0-9a-zçğıöşüâîû]+/gi, ' ').trim().replace(/\s+/g, ' ');
  }

  function first(c, keys) {
    for (const key of keys) {
      const value = c[key];
      if (typeof value === 'string' && value.trim()) return value.trim();
    }
    return '';
  }

  function classify(c) {
    const dna = normalize(first(c, ['primaryMusicDna', 'musicDNA', 'dna', 'style']));
    const language = normalize(c.language || '');
    if (!dna || /arabesk rap/.test(dna)) return null;
    if (language && !/(^tr$|turkish|turkce|türkçe)/.test(language)) return null;
    if (/turkish classical|classical turkish|turkish art music|turkish makam|türk sanat müzi|turk sanat muz|\btsm\b|makam|usul/.test(dna)) return 'tsm';
    if (/turkish arabesk|arabesk|fantezi|fantazi/.test(dna)) return /fantezi|fantazi/.test(dna) ? 'fantazi' : 'arabesk';
    if (/turkish folk|anatolian folk|traditional turkish folk|türk halk müzi|turk halk muz|regional folk|bozlak|uzun hava|long hava|anadolu türkü|anadolu turku|ozan|aşık|asik|\bthm\b|zeybek|karadeniz|turkish alevi|alevi bektasi|deyiş|deyis|nefes/.test(dna)) return 'folk';
    return null;
  }

  const GUIDANCE = Object.freeze({
    folk: [
      'MELODY-GRAMMAR — TURKISH FOLK SONG: Write as a singable folk text, not as modern pop lyrics wearing folk vocabulary. Let the selected subtradition, region and user brief determine the voice; never blend regional dialects or invent local words.',
      'Phrase archetypes (choose only what suits the selected tradition): a compact call answered by a longer descending phrase; a short recurring melodic cell whose final word changes meaning; a strophic line with a clear cadence; or a question-and-response exchange between lead and refrain. These are writing shapes, not mandatory song forms.',
      'Keep oral phrasing memorable and easy to carry in one breath. Align natural Turkish stress and meaningful word endings with phrase accents. Use repetition only as a genuine folk refrain or response. Do not force identical syllable counts, rhyme, archaic diction, dialect suffixes, or stereotyped rural imagery.',
      'If a specific regional form, makam, usûl, meter or vocal practice is supplied, follow that specification. Otherwise do not assign one by guess. Preserve the selected folk identity and any explicit regional speech from the first line.'
    ].join(' '),
    tsm: [
      'MELODY-GRAMMAR — TURKISH CLASSICAL ART MUSIC (GÜFTE): Treat the text as a güfte designed to sit naturally on a composed melodic line. If the user specifies a makam, respect its stated seyir and emotional character; never invent or casually substitute a makam. If no makam is named, keep the guidance general and do not claim a makam identity.',
      'Phrase archetypes (select only when compatible with the requested form): a measured opening thought with a balanced cadence; a more expansive middle/meyan-like emotional rise when the form calls for it; and a resolved return or refrain. Do not impose beste, ağır semai, yürük semai, şarkı or gazel form unless selected or clearly requested.',
      'Prioritize güfte–beste prosody: natural Turkish word stress, semantic emphasis, vowel openness, consonant clusters, breath and phrase closure must sit comfortably on the imagined melody. Vary line length when the form allows. Do not force aruz, archaic Ottoman vocabulary, mazmun, inverted syntax or rhyme simply to sound classical. Use refined, intelligible Turkish; let poetic diction arise from the thought.'
    ].join(' '),
    arabesk: [
      'MELODY-GRAMMAR — TURKISH ARABESK: Shape the lyric for an expressive vocal arc. Let the verse begin in a believable speaking register, allow the emotional pressure to rise through a specific event or admission, then give the refrain one clear thought that can be opened melodically. A sustained vowel or melisma belongs on a meaningful emotional word, never on a grammatically weak suffix or filler.',
      'Phrase archetypes (choose selectively): a restrained descending verse phrase followed by a rising refrain; a repeated hook whose second appearance carries a changed or intensified meaning; or a long emotional release answered by a shorter, grounded line. Do not make every line a lament or every section peak at maximum intensity.',
      'Keep the pain, pride, longing, anger or resilience specific to this narrator and situation. Avoid stacking fate, tears, darkness, wounds and suffering clichés. Preserve idiomatic Turkish, clear references and singable vowel flow; do not distort grammar for a dramatic high note.'
    ].join(' '),
    fantazi: [
      'MELODY-GRAMMAR — TURKISH FANTEZI: Balance the accessible, memorable refrain and clear contemporary Turkish of melodic popular song with measured Arabesk emotional depth. Let verses remain conversational and the refrain open into a more sustained melodic phrase. Use ornamented emotional language sparingly; do not drift into generic pop slogans or exaggerated classical diction.'
    ].join(' ')
  });

  function buildStage297TurkishMelodyGuidance(context) {
    const c = context && typeof context === 'object' ? context : {};
    const family = classify(c);
    if (!family) return '';
    const details = [];
    const makam = first(c, ['selectedMakam', 'makam']);
    const usul = first(c, ['selectedUsul', 'usul']);
    const form = first(c, ['selectedForm', 'musicalForm', 'vocalForm', 'form']);
    const region = first(c, ['selectedRegion', 'region', 'regionalIdentity']);
    const tradition = first(c, ['selectedTradition', 'tradition']);
    const pattern = first(c, ['melodicPattern', 'selectedMelodicPattern', 'ezgiKalibi']);
    if (makam) details.push('USER-SPECIFIED MAKAM: ' + makam + '. Respect this exact choice; do not replace it.');
    if (usul) details.push('USER-SPECIFIED USÛL: ' + usul + '. Fit phrase lengths and accents to this choice without changing it.');
    if (form) details.push('USER-SPECIFIED FORM: ' + form + '. Preserve its structure.');
    if (region) details.push('SELECTED REGION: ' + region + '. Use only accurate, requested regional speech and musical traits.');
    if (tradition) details.push('SELECTED TRADITION: ' + tradition + '. Keep its vocabulary and performance practice distinct.');
    if (pattern) details.push('USER-SPECIFIED MELODIC PATTERN: ' + pattern + '. Shape syllable, stress and phrase closure around this pattern.');
    return 'STAGE297 — TRADITION-SPECIFIC MELODIC WRITING\n' + GUIDANCE[family] +
      (details.length ? '\nEXPLICIT MUSICAL SELECTIONS\n' + details.join('\n') : '') +
      '\nSCOPE: This layer guides lyric craft and the descriptive Suno Styles text only. It does not change selected Music DNA, BPM, instruments, arrangement, production settings, vocal selections, language, user controls or output count. Do not claim an actual melody/audio performance has been generated or validated. The musical patterns above are optional compositional archetypes, never a fixed template.';
  }

  const STYLE_GUIDANCE = Object.freeze({
    folk: 'STAGE297 MELODIC IDENTITY FOR SUNO STYLE: Preserve the selected Turkish folk subtradition and its regional identity. Shape the melody around one memorable folk motif, a natural answering phrase and a clear cadence; use call-and-response or a recurring refrain only when the selected form supports it. Keep the melodic contour singable and orally memorable. Follow only the selected regional rhythm, makam or form; do not invent a meter, regional accent or instrument.',
    tsm: 'STAGE297 MELODIC IDENTITY FOR SUNO STYLE: Preserve Turkish Classical Art Music identity. Follow the selected makam seyir, usûl and form only when explicitly specified; never assign or substitute them by mood. Favor measured melodic phrases, balanced cadences and tradition-appropriate ornamentation; a meyan-like expansion is optional only when the selected form supports it. Keep the ensemble and vocal identity classical rather than generic pop.',
    arabesk: 'STAGE297 MELODIC IDENTITY FOR SUNO STYLE: Preserve Turkish Arabesk melodic identity. Shape a restrained, speech-near verse into a rising, emotionally open refrain, with expressive melodic turns, meaningful sustained vowels and a resolving descending phrase. Use melisma selectively on meaningful words. Do not replace the selected Arabesk identity with generic pop or trap, and do not force every section to peak.',
    fantazi: 'STAGE297 MELODIC IDENTITY FOR SUNO STYLE: Balance a memorable contemporary melodic hook with measured Turkish Arabesk-inflected turns. Keep the verse clear and accessible, let the refrain open melodically, and retain a distinct Fantezi identity without turning it into generic pop or full Arabesk.'
  });

  function buildStage297TurkishMelodyStyleGuidance(context) {
    const family = classify(context && typeof context === 'object' ? context : {});
    return family ? STYLE_GUIDANCE[family] : '';
  }

  root.buildStage297TurkishMelodyGuidance = buildStage297TurkishMelodyGuidance;
  const previousBuilder = root.buildStage285BestGenreGuidance;
  if (typeof previousBuilder === 'function' && !previousBuilder.__stage297Wrapped) {
    const wrappedBuilder = function (context, automaticStoryMode) {
      const existing = previousBuilder(context, automaticStoryMode);
      const tradition = buildStage297TurkishMelodyGuidance(context);
      return [existing, tradition].filter(Boolean).join('\n\n');
    };
    wrappedBuilder.__stage297Wrapped = true;
    root.buildStage285BestGenreGuidance = wrappedBuilder;
  }
  root.buildStage297TurkishMelodyStyleGuidance = buildStage297TurkishMelodyStyleGuidance;
  const previousStyleBuilder = root.buildGeminiStylePrompt;
  if (typeof previousStyleBuilder === 'function' && !previousStyleBuilder.__stage297Wrapped) {
    const wrappedStyleBuilder = function (context, baseStyle, exclude) {
      const existing = previousStyleBuilder(context, baseStyle, exclude);
      const melody = buildStage297TurkishMelodyStyleGuidance(context);
      return [existing, melody].filter(Boolean).join('\n\n');
    };
    wrappedStyleBuilder.__stage297Wrapped = true;
    root.buildGeminiStylePrompt = wrappedStyleBuilder;
  }
  root.MelodyDNAStage297 = { buildTurkishMelodyGuidance: buildStage297TurkishMelodyGuidance, buildTurkishMelodyStyleGuidance: buildStage297TurkishMelodyStyleGuidance, classify };
})(typeof window !== 'undefined' ? window : (typeof globalThis !== 'undefined' ? globalThis : this));
