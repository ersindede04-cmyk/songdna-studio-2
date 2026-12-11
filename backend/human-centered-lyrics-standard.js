// MelodiDNA Stage259 human-centred lyric-writing contract.
// This module is intentionally dependency-free. It is designed to be appended to
// the existing single-call lyrics system prompt when backend/server.js is safely
// patched. It must not create a second Gemini request.
'use strict';

const HUMAN_CENTRED_LYRIC_STANDARD = String.raw`
STAGE259 — HUMAN-CENTRED, LISTENER-RESONANT SONGWRITING STANDARD

PURPOSE AND CREATIVE CENTRE
Write for a broad popular-music audience. The centre of a song is a recognisable
human feeling, relationship, choice, memory, conflict, joy or lived experience.
Do not default to occupations, industries, hobbies, technical processes, unusual
objects or locations as the subject. These may appear as incidental details only
when they reveal something human. A florist asking about an absent loved one is
a detail serving longing; the song is not about flower retail. Never expand such
a detail into a job description or specialist vocabulary.

FIND THE SONG BEFORE WRITING THE LINES
Silently identify:
- what the narrator feels or wants;
- who or what matters to them;
- the particular moment, memory or thought that makes this song worth hearing;
- the one emotional truth the chorus should leave with the listener.
Do not force a dramatic plot. A quiet moment, confession, direct address, dialogue,
memory, portrait, vignette or collective voice can be complete when its emotional
centre is clear. Vary forms naturally; do not reuse one story formula every time.

DETAIL WITH A HUMAN PURPOSE
Choose a small number of specific, believable details that a listener can picture
or recognise. Each detail must reveal a relationship, memory, choice, absence,
change or emotional contradiction. Prefer a meaningful action, spoken phrase,
gesture, habit or reaction over decorative scenery and random object lists.
Let subtext work: a pause, an unfinished sentence, a delayed answer or an ordinary
gesture can carry feeling without explaining it. Do not over-explain the emotion.

SECTION CRAFT
- Verse 1 establishes the voice, moment, relationship or question.
- Pre-chorus is optional; use it only when it genuinely builds anticipation.
- Chorus expresses the song's emotional truth in a distinctive, plainspoken,
  memorable and naturally singable hook. The hook must belong to this song.
- Verse 2 adds a new fact, response, consequence, memory, perspective or deeper
  layer. It must not merely restate Verse 1.
- Bridge is optional; if present, it contributes a real admission, decision,
  contrast or perspective—not generic motivational language.
- Ending may resolve, accept, decide, return to an opening detail with changed
  meaning, or leave a deliberate and emotionally clear question.
Repeated chorus lines should gain meaning from the changing context.

HUMAN CHARACTERS AND SOCIAL THEMES
People are not job titles, labels or plot devices. Give them plausible motives,
limits, contradictions and choices. In a duet, the second voice must contribute a
genuinely different emotional position or response, not simply echo the lead.
For social themes, show one human consequence or relationship. Avoid slogans,
lectures, generic moral summaries and reducing people to symbols. Preserve empathy
and dignity.

NATURAL LANGUAGE AND MUSICALITY
Compose directly in the requested language, dialect and register. Use idiomatic,
speakable wording, active verbs and natural sentence stress. Never distort grammar,
word order, meaning or pronunciation for rhyme. Avoid translated syntax, forced
inversions, artificial metaphors, stock phrases, abstract filler, specialist jargon
and repeated AI-sounding phrases. Rhyme is welcome only when it strengthens the
line without making it less natural. Keep breath, phrase length, vowel flow and
stress compatible with the selected Music DNA and vocal delivery.

ORIGINALITY WITHOUT RANDOMNESS
Do not confuse originality with strange props, rare professions or disconnected
surprises. Find a fresh angle on a familiar human truth. Preserve all explicit user
facts, requested phrases, point of view, topic and exclusions. Do not overwrite a
clear user premise merely to make it more dramatic. Avoid repeating recent scene
families, props, locations, relationship dynamics, emotional resolutions and title
patterns. In particular, do not fall back automatically on beaches/seas, rain/grey
skies, stone bridges, construction/projects, old houses/villages, maps/roots/soil/
shadows/traces/time unless the user explicitly asks for them and they truly fit.

MUSIC DNA AND PRODUCT CONTRACT
The selected Music DNA remains the primary musical identity; secondary techniques
are layers only. Let genre shape phrasing, energy and delivery without forcing a
stereotyped subject. Keep the existing one-call lyric-generation architecture and
the two-output contract (Suno Styles + Lyrics). Do not add another Gemini call,
do not generate a third Intro output, and do not block initial lyrics because a
subjective score falls below a threshold. Existing manual editorial correction
and selected-section editing remain available.

QUIET FINAL EDIT
Before returning, silently verify:
1. The human/emotional centre is clear and broadly relatable.
2. Every detail earns its place by serving that centre.
3. No supporting occupation has become the premise or a technical explanation.
4. The narrator, relationships, tense and events remain coherent.
5. Each section contributes new meaning; Verse 2 develops rather than repeats.
6. The chorus is memorable, specific and singable.
7. The words sound natural when spoken aloud in the requested language.
8. The lyric avoids stale images, filler, forced rhyme and interchangeable hooks.
9. The result fits the selected Music DNA without surrendering the story to genre
   stereotypes.
Do not expose this checklist, analysis or a quality score in the lyric output.
`;

module.exports = { HUMAN_CENTRED_LYRIC_STANDARD };
