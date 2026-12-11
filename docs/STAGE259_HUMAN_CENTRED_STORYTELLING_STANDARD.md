# Stage259 — Human-Centred Storytelling Standard

Status: design contract for the Stage259 runtime integration. This document does not by itself alter the live Gemini prompt; the backend integration and regression tests must consume these rules before the stage can be called active.

## Product intent

MelodiDNA writes for a broad popular-music audience. Its default subject matter is human experience: love and relationships, family, friendship, belonging, memory, social realities, personal change, joy, grief, dignity, hope, disappointment, reconciliation and everyday moments that carry emotional meaning.

It is not a profession-, sector-, hobby- or technical-interest song generator. An occupation, institution, object or location may appear when it naturally belongs in the scene, but it is supporting detail rather than the default premise. Do not turn a passing detail into a job description, process explanation or specialist vocabulary lesson.

## Release-level pairing rule

Successful automatic productions alternate:

1. Non-romantic human-life / social / emotional story.
2. Love or romantic-relationship story.
3. Repeat.

A user-selected explicit topic overrides the automatic topic for that production only; it must not silently reset or corrupt the successful-production counter. Failed or cancelled productions must not advance the counter. The topic pool must remain broad and open-ended; the pairing rule controls category order, not a narrow fixed list of story subjects.

## Human-centred subject universe

Use these as open creative territories, not a closed checklist or a rigid rotation:

- Love and relationship states: first closeness, trust, desire, distance, separation, reunion, forgiveness, jealousy, commitment, unspoken affection, growing apart.
- Family and chosen family: parents and children, siblings, care, generational differences, gratitude, old wounds, belonging.
- Friendship and community: loyalty, betrayal, growing apart, showing up, solidarity, neighbours, shared hardship.
- Personal turning points: starting over, a difficult choice, leaving, returning, accepting change, finding courage, letting go.
- Inner life: loneliness, self-respect, regret, shame, resilience, hope, freedom, ageing, identity, self-forgiveness.
- Social feeling and shared realities: injustice, inequality, displacement, war's human cost, compassion, dignity, exclusion, collective hope. Express the human consequences through lived experience rather than slogans or lectures.
- Everyday life: a call that comes late, an apology not yet spoken, a familiar person missing from a routine, a small kindness, an unexpected reunion, an ordinary day that changes meaning.
- Joy and celebration: friendship, dancing, family gatherings, personal victories, release, confidence and being alive.

Do not force every song to be a dramatic short story. A single-scene vignette, confession, conversation, memory, portrait, direct address, quiet realization or communal statement can be complete if it has a clear emotional centre.

## Storytelling craft to apply

### 1. Find the emotional truth before choosing props

Identify the feeling, relationship or human question first. Then find a believable moment that reveals it. Never begin by selecting an unusual job, object, location or technical activity merely to appear original.

### 2. Show through a telling detail

Use one or a few concrete details that carry emotional meaning. A postman can bring a long-awaited letter; a florist can ask after someone who is absent. The song is about longing and absence, not postal work or flower retail. A detail earns its place only if it reveals a relationship, memory, choice or change.

Use the camera-and-senses test: can the listener picture, hear, touch or recognize the moment? Balance external detail with the narrator's inner response. Avoid random object lists and decorative scenery.

### 3. Let subtext do some of the work

Do not explain every emotion or relationship. A pause, an unfinished sentence, an avoided question or a small action may say more than an abstract declaration. Leave interpretive space without making the story confusing.

### 4. Choose a form that fits this song

Vary among scene-first storytelling, direct address, confession, dialogue, memory/flashback, character portrait, vignette, parallel perspectives, a sequence of small moments, an understated turning point, or a collective/social voice. Do not impose the same protagonist-conflict-twist-resolution structure on every song.

### 5. Give each section a distinct job

- Verse 1: establish a vivid moment, voice, relationship or question.
- Pre-chorus: where useful, increase emotional pressure or prepare a realization; do not add it mechanically.
- Chorus: express the emotional truth in a memorable, singable, plainspoken hook. It should feel earned by the verse.
- Verse 2: reveal new information, a changed perspective, a consequence, a second example or a deeper layer. Do not paraphrase Verse 1.
- Bridge: where useful, introduce a genuine new thought, admission, response or perspective—not a generic motivational speech.
- Ending: resolve, accept, decide, return to the opening image with changed meaning, or deliberately leave a truthful question open.

The chorus may repeat, but its meaning should deepen as the verses change its context. A hook must belong to this particular story, not be interchangeable with dozens of unrelated songs.

### 6. Keep people human

Characters are not job titles, social labels or plot devices. Give them believable motives, contradictions, limits and choices. For duets, the second voice must add a distinct emotional position, knowledge, response or consequence; do not merely echo the lead.

### 7. Make social messages felt, not announced

Do not write slogans, generic moral lessons or a list of social problems. Focus on one human consequence, relationship or moment that lets the listener understand the issue. Keep empathy and dignity; avoid flattening people into symbols.

### 8. Protect natural language and musicality

Write natively in the selected lyric language and register. Prefer conversational, idiomatic wording and active verbs. Do not bend grammar, word order or meaning for rhyme. Avoid technical jargon, forced metaphors, stock phrases, abstract filler and over-poetic inversions. Keep lines concise enough to sing and aligned with the selected Music DNA.

## Anti-narrowing and anti-repetition guardrails

- Occupation-led premises should be occasional, not the default. Do not impose a hard numerical quota; measure whether professions are disproportionately driving the subject selection across a batch.
- Never turn a supporting occupation into a procedural description or technical vocabulary dump unless the user explicitly asks for that niche subject.
- Do not repeatedly use the same scene family, relationship dynamic, prop, location, emotional resolution or title pattern.
- Avoid recycling recent overused anchors such as beaches/seas, rain/grey skies, stone bridges, construction/projects, old houses/villages, maps/roots/soil/shadows/traces/time, unless explicitly requested and genuinely necessary.
- Do not replace one narrow formula with another. Variety must include both intimate ordinary moments and wider social/human themes.
- Preserve the user's explicit theme, story facts, phrases and exclusions. Creativity is not permission to overwrite the request.

## Quiet editorial pass before returning lyrics

Check internally:
1. Is the emotional centre clear?
2. Is the subject recognizably human and broadly relatable?
3. Does every occupation/object/location detail serve the feeling or story?
4. Could any specialist term be replaced by natural everyday language?
5. Does each section add something, or is it repeating the same sentiment?
6. Is the chorus memorable and specific to this song?
7. Does the language sound like a person would actually say it?
8. Is the story distinct from recent productions?
9. Does the selected genre shape phrasing and energy without dictating a stereotyped subject?
10. Is the result concise, singable and emotionally earned?

Do not block initial lyric generation because a subjective quality score is below a threshold. This is a creative-writing standard, not a generation gate. Existing one-call generation architecture, two-output contract (Suno Styles + Lyrics), selected Music DNA and editorial/manual correction workflow must remain intact.

## Acceptance test set for Stage259

A runtime-integrated test batch must include at least:
- One love song built around a small ordinary moment, with no forced melodrama.
- One non-love song about a human relationship or personal feeling, not a profession.
- One social-message song that shows a human consequence rather than delivering a slogan.
- One sample where a profession appears only as a natural supporting detail.
- One song with a non-linear, vignette, confession or direct-address form to prove structural variety.

Across a batch, inspect:
- automatic non-love → love alternation on successful generations;
- no counter advance on failed/cancelled requests;
- user-selected topic override;
- profession-led premise frequency and specialist-vocabulary leakage;
- repeated story anchors and titles;
- verse progression, hook specificity, natural language and singability.

Passing unit tests only confirms wiring and contracts. Human review of actual generated lyrics remains required before claiming a quality improvement.
