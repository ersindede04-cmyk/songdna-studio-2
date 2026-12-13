'use strict';

/**
 * Stage290: conservative genre-aware writing-register guidance.
 *
 * Natural, idiomatic language is universal. Poetic intensity is genre-aware.
 * Unknown, ambiguous, or fused profiles deliberately receive no extra
 * instruction so the existing Stage288 prompt remains unchanged.
 */

const REGISTERS = Object.freeze({
  melodic: 'Use the selected melodic profile’s natural expressive range: poetic imagery, metaphor and emotionally resonant phrasing are welcome when they deepen this specific song. Keep every image clear, idiomatic and connected to the narrator and story; do not decorate every line or force ornate language.',
  modernTrap: 'For this Modern Trap / Drill profile, favor direct, contemporary, grounded and rhythmically sharp language. Use concise, believable phrasing and strong natural emphasis; do not add literary ornament or extended metaphor unless the song’s subject genuinely calls for it.',
  afroHouse: 'For this Organic Afro House profile, favor flowing, breathable, rhythmically clear phrases and meaningful, memorable repetition. Keep wording natural and easy to sing; use atmosphere or poetic imagery only when it feels effortless and serves the groove.',
  melodicRap: 'Balance conversational, believable phrasing with selective melodic imagery. Let poetic lines appear where they carry the emotion, while keeping the verse voice natural, specific and easy to deliver.',
  boomBap: 'Favor grounded storytelling, observant details and natural conversational phrasing. Wordplay and imagery are welcome when they clarify the thought; do not sacrifice meaning or believable voice for cleverness.'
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

function classifyProfile(value) {
  const s = normalize(value);
  if (!s) return null;

  if (/organic afro house/.test(s)) return 'afroHouse';
  if (/modern trap|drill/.test(s)) return 'modernTrap';
  if (/melodic rap|melodic trap|emotional trap|cloud rap/.test(s)) return 'melodicRap';
  if (/boom bap|soul hip hop/.test(s)) return 'boomBap';
  if (/melodic pop|emotional pop|turkish pop|arabesk|fant(e|a)zi|t s m|classical turkish/.test(s)) return 'melodic';

  return null;
}

/**
 * @param {{musicDna?: string, musicStyle?: string, genre?: string, fusion?: string, language?: string}} selection
 * @returns {string} One short register instruction, or an empty string for
 * unknown/ambiguous/fusion selections (preserve existing prompt behavior).
 */
function buildGenreAwareNaturalnessGuidance(selection = {}) {
  if (!selection || typeof selection !== 'object' || Array.isArray(selection)) return '';

  // A named fusion is intentionally left to the existing profile prompt.
  if (typeof selection.fusion === 'string' && selection.fusion.trim()) return '';

  const values = [selection.musicDna, selection.musicStyle, selection.genre]
    .filter(value => typeof value === 'string' && value.trim());
  if (!values.length) return '';

  const detected = [...new Set(values.map(classifyProfile).filter(Boolean))];
  if (detected.length !== 1) return '';

  return REGISTERS[detected[0]] || '';
}

module.exports = { buildGenreAwareNaturalnessGuidance, classifyProfile };
