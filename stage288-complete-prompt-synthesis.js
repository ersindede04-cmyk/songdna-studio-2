/* Stage292: one compact songwriting core plus one primary-DNA writing lens.
 * Legacy Stage270-285 builders remain in the inherited app source for history and
 * regression coverage, but the active lyric prompt no longer stacks them.
 */
(function (root) {
  'use strict';

  const CORE = [
    'Follow the user’s brief, selected language, facts, point of view, exclusions and requested form.',
    'Write in idiomatic, believable language with clear meaning; keep people, actions, references and story logic coherent.',
    'Let the selected primary Music DNA shape register, poetic intensity, phrase density, stress, repetition and section delivery; do not borrow another genre’s template.',
    'Make the central hook specific and memorable, and fit natural word stress, breath and singability to the groove.',
    'Avoid defaulting to familiar plot templates or stock imagery; let the situation grow from this song’s actual brief.',
    'Meaning and natural speech come before rhyme. Keep strong lines and change only what genuinely needs fixing.'
  ].join(' ');

  const LENSES = Object.freeze({
    afroHouse: 'Use short, breathable, groove-led phrases and a small memorable motif. Repeat only when meaning or energy develops; call-and-response belongs only when it fits the selected voices.',
    amapiano: 'Use relaxed, cyclical phrases and a compact vocal motif that leaves space for the log-drum groove. Let repetition build movement; do not impose dense pop verses.',
    modernTrap: 'Use contemporary, direct, conversational phrasing and sharp rhythmic emphasis. Keep lines concise and credible; do not force ornate metaphors, bravado or punchlines.',
    melodicTrap: 'Keep verses conversational and rhythmically shaped; let the refrain open into selective melodic imagery. Balance emotional detail with natural speech; avoid generic heartbreak slogans.',
    rap: 'Use an individual conversational voice, varied cadence and purposeful internal rhythm. Ground the verse in meaningful observations; let wordplay serve the thought, not become a rhyme display.',
    boomBap: 'Use grounded observations, lived detail and conversational rap cadence; allow narrative density when it suits the brief. Let wordplay serve meaning, not become a rhyme display.',
    arabeskRap: 'Keep the emotional expression direct and melodic while allowing contemporary rhythmic verses. Ground intensity in a specific human conflict; avoid ornate excess and generic rap bravado.',
    melodic: 'Use expressive melodic phrasing; imagery and metaphor are welcome when they clarify the feeling. Let the chorus carry one emotionally resonant, singable thought; do not decorate every line.',
    pop: 'Use accessible melodic phrasing and a clear emotional progression. Imagery and metaphor are welcome when they deepen the feeling; keep the refrain natural, singable and specific.',
    arabesk: 'Use emotionally direct, expressive, melodic language. Ground intensity in a specific human conflict rather than stacks of pain, fate, tears or darkness clichés.',
    turkishClassical: 'Respect the specified makam, usûl, repertoire language and vocal form; use measured, dignified phrasing. Never invent archaic diction, makam or usûl, and do not drift into pop or folk.',
    turkishFolk: 'Respect the selected regional identity and natural oral phrasing; use dialect only when requested and accurate. Keep traditional diction distinct from modern pop/trap; do not invent folklore or props.',
    traditional: 'Respect the selected tradition’s documented language, vocal practice and form. Keep phrasing idiomatic; do not invent dialect, ritual words, archaic language or cultural claims.',
    electronicDance: 'Let groove and repetition shape concise vocal motifs; a full narrative is optional. Repetition must build lift, tension or release, not fill space.',
    dancehall: 'Use relaxed, syncopated conversational phrasing and natural rhythmic repetition. Avoid caricatured patois or imported slang unless specifically requested.',
    rock: 'Use a distinct, direct voice and a refrain that earns its force from the song’s central tension. Allow rawness and rhythmic freedom without turning every line into a slogan.',
    indianPopular: 'Let the selected Indian film/pop idiom and vocal phrasing shape melodic expression. Use the chosen language naturally; do not invent regional terms or classical forms unless specified.',
    regionalDance: 'Let the selected regional groove and natural vocal phrasing guide cadence. Avoid invented language, dialect, ritual wording and generalized cultural stereotypes.',
    latin: 'Use natural phrasing in the selected language and respect the tradition’s documented rhythmic and vocal character. Do not invent dialect or folkloric expressions.'
  });

  function normalize(value) {
    return String(value || '')
      .normalize('NFKC')
      .toLocaleLowerCase('en-US')
      .replace(/[‐‑‒–—]/g, '-')
      .replace(/[^\p{L}\p{N}]+/gu, ' ')
      .trim()
      .replace(/\s+/g, ' ');
  }

  function classifyPrimaryMusicDna(value) {
    const p = normalize(value);
    if (!p) return null;

    // Specific hybrids are checked before broad genre families.
    if (/turkish arabesk rap|arabesk rap/.test(p)) return 'arabeskRap';
    if (/organic afro|syncopated afro|evolving afro|afro house|african dance|vocal afro|turkish afro house/.test(p)) return 'afroHouse';
    if (/amapiano|log drum/.test(p)) return 'amapiano';
    if (/melodic trap|emotional trap|cloud rap/.test(p)) return 'melodicTrap';
    if (/modern trap|dark trap|uk drill|turkish drill|\bdrill\b/.test(p)) return 'modernTrap';
    if (/boom bap|soul hip hop/.test(p)) return 'boomBap';
    if (/melodic rap|organic rap|dark rap|turkish rap|hip hop|hiphop|turkish r b|r b/.test(p)) return 'rap';
    if (/turkish makam|turkish classical|classical turkish|turkish art music|\btsm\b|makam|usul/.test(p)) return 'turkishClassical';
    if (/zeybek|karadeniz|turkish folk|anatolian folk|\bthm\b|traditional turkish folk/.test(p)) return 'turkishFolk';
    if (/folk music|folk iso polyphony|baul|pansori|urtiin duu|maloya|gnawa|gamelan|morin khuur|canto a tenore|ahellil|bomba|plena|son jarocho|samba de roda|balkan brass|flamenco|mugham|hindustani vocal|carnatic|western classical/.test(p)) return 'traditional';
    if (/traditional turkish arabesk|modern arabesk|arabesk|fantezi|fantazi/.test(p)) return 'arabesk';
    if (/bollywood|desi rhythm|indian emotional/.test(p)) return 'indianPopular';
    if (/dancehall|reggae/.test(p)) return 'dancehall';
    if (/detroit techno|uk garage|uk jungle|drum and bass|\bdnb\b|techno|trance|edm|electronic dance|electronic pop|house/.test(p)) return 'electronicDance';
    if (/highlife|soukou|soukous|mbalax|ra[iı]|rai/.test(p)) return 'regionalDance';
    if (/cuban son|latin pop|puerto rican|son jarocho|bomba|plena/.test(p)) return 'latin';
    if (/rock|metal|punk|alternative|indie/.test(p)) return 'rock';
    if (/melodic pop|turkish pop|turkish slow|slow pop|emotional pop|dance pop|contemporary pop|global pop|us pop|uk pop|k pop|j pop|latin pop/.test(p)) return 'pop';

    return null;
  }

  function buildStage292GenreAwareQualityGuidance(selection) {
    const c = selection && typeof selection === 'object' && !Array.isArray(selection) ? selection : {};
    if (typeof c.fusion === 'string' && c.fusion.trim()) return '';

    const primary = ['primaryMusicDna', 'musicDNA', 'dna', 'style']
      .map(key => c[key])
      .find(value => typeof value === 'string' && value.trim());
    const lens = primary ? classifyPrimaryMusicDna(primary) : null;
    return lens ? LENSES[lens] || '' : '';
  }

  function buildStage293LexicalGuidance(c) {
    const library = root.MelodyDNALexicalLibraries;
    if (!library || typeof library.retrieveLexicalPacket !== 'function') return '';
    const language = String(c.language || '').trim().toLocaleLowerCase('tr-TR');
    if (language && !(/turkish|türkçe|turkce|^tr$/.test(language))) return '';

    const primary = ['primaryMusicDna', 'musicDNA', 'dna', 'style']
      .map(key => c[key])
      .find(value => typeof value === 'string' && value.trim()) || '';
    const requestText = [
      c.userStoryRequest, c.theme, c.songTheme, c.creativeTopic, c.storyEvent,
      c.currentTopic, c.selectedTopicTemplate, c.broadTheme,\n      c.autoStorySeed && (c.autoStorySeed.storyBrief || c.autoStorySeed.topic),\n      c.localWords, c.notes
    ].filter(value => typeof value === 'string' && value.trim()).join(' ');
    const tradition = c.tradition || c.selectedTradition || '';
    const region = c.region || c.selectedRegion || c.regionalIdentity || '';
    const packet = library.retrieveLexicalPacket({
      musicDNA: primary,
      requestText,
      tradition,
      region,
      limit: 5
    });
    return packet && packet.records && packet.records.length
      ? 'GENRE-SPECIFIC TURKISH LEXICAL GUIDANCE\n' + packet.instruction
      : '';
  }

  function buildStage288CompletePromptSynthesis(context, automaticStoryMode) {
    const c = context && typeof context === 'object' ? context : {};
    const lens = buildStage292GenreAwareQualityGuidance(c);
    const base = lens
      ? 'MELODYDNA — COMPACT SONGWRITING CORE\n' + CORE + '\n\nPRIMARY MUSIC DNA — ' + lens
      : 'MELODYDNA — COMPACT SONGWRITING CORE\n' + CORE;
    const lexical = buildStage293LexicalGuidance(c);
    return lexical ? base + '\n\n' + lexical : base;
  }

  root.buildStage288CompletePromptSynthesis = buildStage288CompletePromptSynthesis;
  root.buildStage293LexicalGuidance = buildStage293LexicalGuidance;
  root.buildStage285BestGenreGuidance = buildStage288CompletePromptSynthesis;
  root.buildStage292GenreAwareQualityGuidance = buildStage292GenreAwareQualityGuidance;
  root.classifyStage292PrimaryMusicDna = classifyPrimaryMusicDna;
  root.MelodyDNAStage288 = {
    buildCompletePromptSynthesis: buildStage288CompletePromptSynthesis,
    includedSources: ['Stage292 compact core', 'one primary Music DNA lens']
  };
  root.MelodyDNAStage292 = {
    buildGenreAwareQualityGuidance: buildStage292GenreAwareQualityGuidance,
    classifyPrimaryMusicDna
  };
})(globalThis);
