/* Stage288: preserve and compose the strongest existing Gemini songwriting prompts.
 * Stage290 adds one short, deterministic writing-register instruction based on the
 * selected primary Music DNA. No API route, extra Gemini request, or output contract change.
 * Historical prompt functions are reused verbatim, not paraphrased.
 */
(function (root) {
  'use strict';

  const stage279 = root.buildStage279HybridLyricWritingGuidance;
  const stage278 = root.buildStage278LyricWritingGuidance;
  const stage283 = root.buildStage283HybridGenreGuidance;
  const stage285 = root.buildStage285BestGenreGuidance;

  const STAGE290_REGISTERS = Object.freeze({
    melodic: 'Use the selected melodic profile’s natural expressive range: poetic imagery, metaphor and emotionally resonant phrasing are welcome when they deepen this specific song. Keep every image clear, idiomatic and connected to the narrator and story; do not decorate every line or force ornate language.',
    modernTrap: 'For this Modern Trap / Drill profile, favor direct, contemporary, grounded and rhythmically sharp language. Use concise, believable phrasing and strong natural emphasis; do not add literary ornament or extended metaphor unless the song’s subject genuinely calls for it.',
    afroHouse: 'For this Organic Afro House profile, favor flowing, breathable, rhythmically clear phrases and meaningful, memorable repetition. Keep wording natural and easy to sing; use atmosphere or poetic imagery only when it feels effortless and serves the groove.',
    melodicRap: 'Balance conversational, believable phrasing with selective melodic imagery. Let poetic lines appear where they carry the emotion, while keeping the verse voice natural, specific and easy to deliver.',
    boomBap: 'Favor grounded storytelling, observant details and natural conversational phrasing. Wordplay and imagery are welcome when they clarify the thought; do not sacrifice meaning or believable voice for cleverness.'
  });

  function normalizeStage290Profile(value) {
    return String(value || '')
      .normalize('NFKC')
      .toLocaleLowerCase('en-US')
      .replace(/[‐‑‒–—]/g, '-')
      .replace(/[^\p{L}\p{N}]+/gu, ' ')
      .trim()
      .replace(/\s+/g, ' ');
  }

  function classifyStage290GenreProfile(value) {
    const profile = normalizeStage290Profile(value);
    if (!profile) return null;
    if (/organic afro house/.test(profile)) return 'afroHouse';
    // Preserve melodic identity before the broader Drill token is considered.
    if (/melodic rap|melodic trap|emotional trap|cloud rap/.test(profile)) return 'melodicRap';
    if (/modern trap|drill/.test(profile)) return 'modernTrap';
    if (/boom bap|soul hip hop/.test(profile)) return 'boomBap';
    if (/melodic pop|emotional pop|turkish pop|arabesk|fantezi|fantazi|t s m|turkish classical art music|classical turkish/.test(profile)) return 'melodic';
    return null;
  }

  function buildStage290GenreAwareNaturalnessGuidance(selection) {
    const c = selection && typeof selection === 'object' && !Array.isArray(selection) ? selection : {};
    if (typeof c.fusion === 'string' && c.fusion.trim()) return '';

    // The primary Music DNA is authoritative. Never infer its register from a
    // secondary style when the selected primary profile is unknown.
    const primary = ['primaryMusicDna', 'musicDna', 'dna']
      .map(key => c[key])
      .find(value => typeof value === 'string' && value.trim());

    if (primary) {
      const primaryRegister = classifyStage290GenreProfile(primary);
      if (!primaryRegister) return '';
      const secondary = ['musicStyle', 'style', 'genre']
        .map(key => c[key])
        .filter(value => typeof value === 'string' && value.trim())
        .map(classifyStage290GenreProfile)
        .filter(Boolean);
      if (secondary.some(register => register !== primaryRegister)) return '';
      return STAGE290_REGISTERS[primaryRegister] || '';
    }

    const fallback = ['musicStyle', 'style', 'genre']
      .map(key => c[key])
      .filter(value => typeof value === 'string' && value.trim())
      .map(classifyStage290GenreProfile)
      .filter(Boolean);
    const distinct = [...new Set(fallback)];
    return distinct.length === 1 ? (STAGE290_REGISTERS[distinct[0]] || '') : '';
  }

  function buildStage288CompletePromptSynthesis(context, automaticStoryMode) {
    const c = context || {};
    const sections = [];

    // Stage279 calls Stage278 internally. This preserves the complete Stage278 core
    // and its Organic Afro House-specific wording without rebuilding or shortening it.
    if (typeof stage279 === 'function') {
      sections.push(stage279(c, !!automaticStoryMode));
    } else if (typeof stage278 === 'function') {
      sections.push(stage278(c, !!automaticStoryMode));
    }

    // Stage283 carries the Stage281/282 language, hook, section-purpose and
    // selected-genre instructions, including its exact Stage277+278 Afro profile.
    if (typeof stage283 === 'function') {
      sections.push(stage283(c, !!automaticStoryMode));
    }

    // Stage285 selects the strongest directly evaluated profile for the primary DNA.
    if (typeof stage285 === 'function') {
      sections.push(stage285(c, !!automaticStoryMode));
    }

    // Stage290 is a single prompt-only instruction. It does not call Gemini,
    // change Styles, or alter the existing Lyrics request contract.
    const naturalness = buildStage290GenreAwareNaturalnessGuidance(c);
    if (naturalness) sections.push('STAGE290 — GENRE-AWARE NATURALNESS\n' + naturalness);

    return sections.filter(section => typeof section === 'string' && section.trim()).join('\n\n');
  }

  root.buildStage288CompletePromptSynthesis = buildStage288CompletePromptSynthesis;
  root.buildStage285BestGenreGuidance = buildStage288CompletePromptSynthesis;
  root.buildStage290GenreAwareNaturalnessGuidance = buildStage290GenreAwareNaturalnessGuidance;
  root.classifyStage290GenreProfile = classifyStage290GenreProfile;
  root.MelodyDNAStage288 = {
    buildCompletePromptSynthesis: buildStage288CompletePromptSynthesis,
    includedSources: ['Stage278', 'Stage279', 'Stage281', 'Stage282', 'Stage283', 'Stage285', 'Stage290']
  };
  root.MelodyDNAStage290 = {
    buildGenreAwareNaturalnessGuidance: buildStage290GenreAwareNaturalnessGuidance,
    classifyGenreProfile: classifyStage290GenreProfile
  };
})(globalThis);
