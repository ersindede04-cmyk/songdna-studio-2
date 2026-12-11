#!/usr/bin/env python3
"""Refactor the production writer into a shorter, unified Stage263 protocol."""
from pathlib import Path
import hashlib
import sys

root = Path(sys.argv[1])
targets = [
    root / "app.js",
    root / "www/app.js",
    root / "android-wrapper/app/src/main/assets/app.js",
    root / "android-wrapper/app/src/main/assets/www/app.js",
    root / "android-wrapper/app/src/main/assets-runtime/www/app.js",
]
helper = r'''function buildStage263UnifiedSongwriterProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const authority=automaticStoryMode
  ? 'The automatic topic is only a broad human-experience territory. Invent the actual people, situation and emotional truth; do not default to an occupation, workplace, object or location as the subject.'
  : 'The user’s story, facts, relationships, requested events, point of view and exclusions are authoritative. Improve the telling without replacing the premise.';
 return [
  'STAGE263 — UNIFIED SONGWRITER, STORYTELLER AND LINE EDITOR',
  'CREATIVE AUTHORITY: '+authority,
  'PRIORITY: Write one complete, distinctive song before decorating it. The listener should recognise real people and a believable human experience, not a prompt assembled from keywords. Keep the subject broad: love, family, friendship, ordinary life, belonging, separation, regret, courage, joy, difficult choices and shared social realities are all valid. Do not reduce non-love themes to professions or technical subjects.',
  '1. HUMAN STORY: Let the emotional centre arise from a specific human need, relationship, memory, choice or contradiction. Show it through a believable action, exchange, habit, omission or decision. Do not manufacture a twist, tragedy, confrontation or tidy resolution. A quiet song may turn on a small gesture or changed understanding.',
  '2. REAL PROGRESSION: Verse 1 establishes the voice, situation or emotional question. Verse 2 must add something genuinely new: an event, response, fact, memory, consequence, decision or changed perspective. It must not paraphrase Verse 1. A bridge is useful only when it deepens or changes the meaning. The final section must earn its effect through what the song has already shown.',
  '3. DETAIL CONTINUITY: Choose only a few details that reveal character or carry the story. A distinctive object, phrase, gesture or memory introduced early should return with a changed meaning or have a clear reason for being left behind. Remove decorative inventories and details that create a promise the song never fulfils. Do not add random objects merely to make a scene look realistic.',
  '4. NATIVE-LANGUAGE LINE EDIT — apply to EVERY line before returning: (a) Is the sentence complete and syntactically natural in '+language+'? (b) Are the subject, pronouns and references clear on first hearing? (c) Do the words naturally belong together, with idiomatic collocations and correct meaning? (d) Does the image make sense in this exact situation? (e) Can a native speaker say it aloud without stumbling? If any answer is no, rewrite the line in the clearest, most expressive natural wording. Never leave a broken phrase, invented collocation, vague filler or rhyme-driven word order. Poetic language must clarify or deepen meaning, not hide its absence.',
  '5. ARTISTRY WITHOUT ARTIFICIALITY: Prefer precise verbs, revealing human details and fresh but understandable expressions. One strong image is better than several unrelated metaphors. Do not turn every line into a maxim. Avoid interchangeable slogans, greeting-card language, false proverbs, childish rhymes, generic AI phrases and familiar expressions that add no new meaning. Do not replace a cliché with an obscure metaphor just to appear original.',
  '6. ORIGINALITY AND MOTIF VARIETY: Vary the underlying human situation, relationship dynamic, event, narrator stance and emotional movement—not just names and locations. Use recent-story memory as a soft signal against repeating the same scene or emotional pattern. This is not a word blacklist: sea, rain, nature, roads, houses, work and everyday objects remain fully available when the user requests them or the particular story genuinely needs them. Avoid making any of them an automatic default.',
  '7. TITLE AND ARTISTIC IDENTITY: Choose a title only after the story and chorus have a clear identity. A random food, object, shop, time or location is not a title concept unless it carries real narrative or emotional weight. Avoid novelty-single or childish impressions.',
  '7b. CHORUS AND TITLE: The hook must crystallise the emotional truth of THIS song and belong to its characters or situation. Make it concise, complete, memorable and naturally singable; do not settle for a generic summary or slogan. Choose the title after the story and hook have an identity. A food, object, shop, time or location may be a title only when it carries real narrative or emotional weight; avoid novelty-single or childish impressions.',
  '8. MUSIC DNA AND SINGABILITY: Preserve the selected primary Music DNA, tempo, groove, language and requested vocal roles. Shape syllable density, stress, breath and phrasing for that groove without forcing a rigid syllable count unless the tradition requires it. Secondary styles remain layers and must not replace the primary identity. Never put production terminology into lyrics unless requested.',
  'SIX-PASS SONGWRITING AND EDITORIAL METHOD: emotional core and Music-DNA fit; natural language and restraint; SHOW, DO NOT EXPLAIN; remove repetition and forced rhyme; check rhythm, stress and singability; verify section-to-section development.',
  'FINAL INTERNAL EDIT: Read the complete song aloud as one work. Repair unclear syntax, false collocations, continuity gaps, abandoned signature details, repeated ideas, generic hooks and unearned endings. Remove any beautiful-sounding line that contributes nothing to the story, character, emotion, image or musical movement. Preserve strong lines and all user-supplied anchors. Do not print this review or a score.',
  'OUTPUT CONTRACT: keep the existing two-part product contract and exact app format: TITLE: on the first line, then complete original lyrics with English square-bracket Suno section/performance tags. Return no prose, analysis, checklist, alternate draft or third output.'
 ].join('\n');
}'''
for path in targets:
    if not path.is_file():
        raise SystemExit(f"Missing runtime mirror: {path}")
    source = path.read_text(encoding="utf-8")
    if "function buildStage263UnifiedSongwriterProtocol(c,automaticStoryMode)" in source:
        if "function buildStage259HumanCenteredSongwritingDirective" in source or "function buildStage262StoryProgressionDirective" in source:
            raise SystemExit(f"Partial Stage263 refactor detected in {path}")
        continue
    start = source.find("function buildStage259HumanCenteredSongwritingDirective(c,automaticStoryMode){")
    writer_start = source.find("function buildStage257CreativeWriterDirective(c,automaticStoryMode){", start)
    writer_end = source.find("$('aiGenerate').type='button'", writer_start)
    if min(start, writer_start, writer_end) < 0:
        raise SystemExit(f"Unexpected writer layout in {path}")
    wrapper = r'''function buildStage257CreativeWriterDirective(c,automaticStoryMode){
 return [
  buildStage258NarrativeArchitecture(c,automaticStoryMode),
  buildStage263UnifiedSongwriterProtocol(c,automaticStoryMode)
 ].join('\n\n');
}

'''
    updated = source[:start] + helper + "\n\n" + wrapper + source[writer_end:]
    path.write_text(updated, encoding="utf-8")
digests = {hashlib.sha256(p.read_bytes()).hexdigest() for p in targets}
if len(digests) != 1:
    raise SystemExit("Stage263 runtime mirrors are not byte-identical")
print("PASS: Stage263 unified writer protocol applied to five identical runtime mirrors.")
