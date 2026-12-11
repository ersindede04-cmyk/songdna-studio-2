# Stage264 — Evidence-Based Human Songwriter Method

**Product:** MelodiDNA  
**Base:** `stage263-songwriter-craft`  
**Target:** Stage264 research-to-runtime design  
**Architecture constraint:** one existing lyrics-generation Gemini call; preserve Stage258 causal story authority, Stage263 unified writer, two-output contract, Render Stage252 and Android identity `com.songdna.studio`.

## 1. Purpose and epistemic boundary

This document translates songwriting craft sources and peer-reviewed research into an implementable creative method. It does not claim that science can guarantee a hit song, that a checklist creates human genius, or that any AI has surpassed all other systems. The testable goal is narrower and meaningful: improve the rate at which MelodiDNA produces lyrics that independent listeners judge coherent, natural, distinctive, emotionally credible, memorable and singable.

Evidence classes must remain distinct:

1. **Peer-reviewed empirical findings** — can support cautious design hypotheses, not universal rules.
2. **Professional songwriting pedagogy and industry craft guidance** — useful practice, not controlled causal proof.
3. **MelodiDNA user samples** — direct product evidence, but small and context-dependent.
4. **Engineering tests** — prove wiring, compatibility and deterministic constraints, not literary quality.

No research finding may be presented as proof that a particular prompt rule will improve every genre or language.

## 2. Research findings translated into design decisions

### 2.1 Narrative progression, not a mandatory plot template

Alberhasky and Durkee (2024) analysed two lyric datasets (12,280 songs and a 2,823-song greatest-hits subset). They found a common narrative arc: scene-setting, plot progression and a middle region of heightened cognitive tension. They also reported genre differences: some genres set scenes in more detail, while others progress faster and carry more internal conflict.

**Design decision**
- Keep Stage258's causal human-story reasoning and Stage263's freedom of form.
- For narrative songs, check whether the listener can infer the situation, what changes, and why it matters.
- For portraits, confessions, vignettes, dialogue, dance tracks and non-linear songs, do not invent a conventional conflict or forced resolution.
- Let Music DNA and genre influence density, pacing, scene detail and conflict intensity; do not apply one universal verse/chorus story shape.
- Verse 2 must earn its place by adding a new angle, fact, consequence, memory, action or emotional interpretation—not merely a new metaphor for Verse 1.

**Evidence:** Alberhasky & Durkee, *Songs tell a story: The Arc of narrative for music*, PLOS ONE 19(5), 2024, DOI 10.1371/journal.pone.0303188.

### 2.2 Sensory specificity and the emotional meaning of a small moment

Berklee's lyric-writing materials teach sensory writing as a way to locate a listener in a particular who/what/when/where. One small moment can carry a larger message: the verse gives the listener an experience; the chorus reveals why that experience matters. Berklee also warns against contorting natural language merely to obtain end rhymes.

**Design decision**
- Begin with a human truth, not an inventory of sensory words.
- Select one or two precise details only when they reveal character, relationship, place, memory or consequence.
- Make each chosen detail do narrative or emotional work. Do not add smell/taste/touch/sound merely to satisfy a sensory quota.
- Use concrete scene language where it helps the verse; allow the chorus to express the larger emotional meaning in direct, memorable language.
- Keep natural spoken language ahead of rhyme. Rhyme is a musical resource, not permission to break syntax or meaning.

**Evidence:** Berklee Online, Andrea Stolpe, *How to Use Sensory Language in Song Lyrics*; *Song Lyrics: Writing with Small Moments*; *How to Write Song Lyrics*.

### 2.3 Prosody: one emotional intention across words and music

Berklee defines prosody as the relationship in which the song's elements support its central idea and emotion. Its teaching materials also emphasise preserving the natural shape of language when setting words to melody. BMI's story-song guidance similarly notes that melody and rhythmic complexity should not distract from the lyric's narrative information and that music should fit the emotion elicited by the words.

**Design decision**
- Preserve primary Music DNA, tempo, groove, vocal role and language.
- Check stress placement, syllable density, breath length, phrase length, phrase space and singable consonant/vowel flow against the requested groove.
- Do not pretend to hear a melody or validate actual vocal delivery when the model receives text-only input. Mark such judgments as text-predicted fit.
- Do not impose a single syllable count across languages or genres. Respect natural word stress and genre conventions.
- If the lyric's emotional meaning and the requested Music DNA conflict, preserve the user's chosen DNA and resolve the conflict through phrasing and arrangement guidance—not by silently changing the genre.

**Evidence:** Berklee Online, Pat Pattison, *Prosody in Music and Songwriting* and *Songwriting Handbook*; BMI, Jason Blume, *Tips for Writing a Great Story Song*.

### 2.4 Metaphor must be interpretable and emotionally grounded

Psycholinguistic research finds that readers can retrieve conceptual metaphors during poetry interpretation. This supports metaphor as a meaningful cognitive resource, but it does not imply that more metaphors or more obscure images make a lyric better. Research on metaphor and music emotion also treats metaphor as one possible mediator between language, context and aesthetic response.

**Design decision**
- Use metaphor when it sharpens a feeling, reveals a character's mental model or connects details in the same image world.
- Prefer a fresh, comprehensible image over an obscure line whose meaning requires the writer to explain it.
- Keep the image chain coherent; do not stack unrelated poetic pictures.
- Allow plain, direct lines to carry emotional truth. Not every line needs a metaphor.

**Evidence:** Rasse, Onysko & Citron, *Conceptual metaphors in poetry interpretation: a psycholinguistic approach*, Language and Cognition 12(2), 2020, DOI 10.1017/langcog.2019.47; Zyga, *Conceptual metaphors in lyrics, vocal realization and music*, Crossroads 31, 2020, DOI 10.15290/CR.2020.31.4.03.

### 2.5 Music, memory and personal emotional association

A 2025 study in *Memory & Cognition* reports temporal and emotional alignment between song cues and autobiographical memories they evoke. This does not mean a lyric should force nostalgia. It suggests that particular, emotionally congruent cues can be more evocative than generic declarations.

**Design decision**
- When a story includes memory, choose one precise cue that plausibly belongs to that person's past.
- Do not invent autobiographical facts for the user. For fictional writing, make the memory internally consistent with the character.
- Let a remembered phrase, gesture, sound or object acquire changed meaning when it returns.
- Avoid generic nostalgia words unless the story gives them a specific personal referent.

**Evidence:** Tanberg, Yeung & Fernandes, *Evidence of temporal and emotional alignment between song cues and their evoked autobiographical memories*, Memory & Cognition 53, 2025, DOI 10.3758/s13421-025-01717-w.

### 2.6 Creativity must be evaluated from more than one viewpoint

A 2025 exploratory study of 63 lyric writers (35 musical experts and 28 novices) compared self-ratings, six expert raters and computational creativity measures. Expert judgments and computational evaluations were correlated, while writers' states and behaviours were more predictive of self-assessment and computational ratings than of expert ratings.

**Design decision**
- Do not let the model award itself the final creativity score.
- Keep model-based checks as diagnostic signals, not the truth.
- Use independent human listeners or expert raters for the quality benchmark, with lyrics anonymised and stage/version hidden where practical.
- Ask raters to score separate dimensions and provide line-level reasons, not a single vague “good/bad” verdict.
- Use user feedback as an additional signal, not a substitute for independent evaluation.

**Evidence:** Schiavio, Kempf, Bailes & Benedek, *An Exploratory Analysis of Self, Other, and Computational Measures of Creativity in Song Lyric Writing*, Music and Science, 2025, DOI 10.1177/20592043251364625.

## 3. The Stage264 integrated creative method

This is an internal sequence of attention within the existing generation call—not a visible planning report, not a rigid template, and not a second model request.

### Phase A — Understand the human intention
Identify the user's real subject, emotional question, requested outcome, perspective, relationships, facts and exclusions. Separate the literal topic from the human meaning underneath it. Do not replace a requested subject with a more dramatic one.

### Phase B — Find the song's distinctive angle
Choose the most revealing point of view, contradiction, relationship dynamic, moment or question. Ask: why is THIS person's version of this subject worth hearing? Avoid generic premises and occupational labels as substitutes for human identity.

### Phase C — Build only the necessary human reality
Establish who is present, what each person wants or fears, what they know, and what action or omission matters. Use a causal sequence only when the song needs one. A small gesture, remembered phrase or unresolved silence may be enough. Never manufacture tragedy, conflict, twist or closure to satisfy a checklist.

### Phase D — Discover selective detail
Select a small number of concrete details that make the experience specific. Each must reveal, connect, foreshadow, contrast or pay off something. Keep details in one coherent world. A detail can be deliberately left behind, but it must not accidentally promise a story thread that disappears.

### Phase E — Design section functions
Choose a form suited to the idea and genre. Decide what the opening establishes, what the next section changes, what the chorus makes emotionally clear, whether a bridge adds a necessary shift, and what the final section leaves with the listener. A section may deepen rather than advance plot. Repetition is allowed when it gains meaning or musical force.

### Phase F — Write with a living voice
Use language the narrator could plausibly think, say or sing. Keep syntax complete enough to be understood on first hearing. Use direct address only when the relationship calls for it. Let subtext and omission work; do not explain every feeling. Balance plain speech with selective imagery.

### Phase G — Shape hook, title and musical phrasing
The chorus hook should condense the song's own emotional truth—not a generic slogan. The title should arise from the song's identity. Check natural stress, breath, phrase length, syllable density and vowel/consonant flow for the chosen Music DNA. Do not infer actual melody performance from text alone.

### Phase H — Perform an adversarial edit
Read the whole lyric as a listener who has never seen the prompt. Ask:
- What happened, or what emotional moment am I witnessing?
- Who is speaking to whom, and are references clear?
- Does each section add or deepen something?
- Which detail returns with new meaning?
- Is any line only present for rhyme, length or decorative effect?
- Is the metaphor clear enough to feel rather than decode?
- Does the chorus belong to this song alone?
- Does the ending earn its emotional effect?
- Can the words be spoken naturally in the target language?
- Does the phrasing respect the selected Music DNA?

Remove or rebuild lines that fail. Preserve the strongest original lines. Do not print this internal review, a score or an explanation in the product output.

## 4. Non-negotiable creative hierarchy

When goals conflict, resolve them in this order:

1. User intent, facts, relationships, requested language and exclusions.
2. Human credibility and semantic clarity.
3. Story or emotional progression appropriate to the chosen form.
4. Distinctive voice, image coherence and emotional truth.
5. Native-language naturalness and idiom.
6. Musical phrasing, prosody and selected Music DNA.
7. Rhyme, ornament and formal cleverness.

A lower item must never damage a higher item. Perfect rhyme is not a goal if it distorts meaning. “Poetic” is not a defence for a broken sentence.

## 5. Architecture and implementation constraints

- Integrate the method into the existing Stage263 unified writer; consolidate wording rather than stacking another long prompt layer.
- Keep the existing `POST /api/lyrics` path and one Gemini generation call.
- No separate story-planning call, extra rewrite call, score gate or automatic full-song rewrite.
- Do not change Render Stage252, backend deployment, secrets, API routes or Android application ID.
- Preserve the two-output contract: Suno Styles and Lyrics only.
- Preserve user-supplied story authority and primary Music DNA.
- Keep LYRICMIND and independent audit as post-generation tools; neither may block initial lyric production.
- Selected-section user-requested editing remains a separate, explicit user action if supported by the current UI.
- Update all distributed runtime mirrors from one canonical source and test byte identity.
- The prompt must remain concise enough that each instruction has a clear purpose. Remove redundant synonyms and competing imperatives.

## 6. Validation plan — quality is not proven by CI

### A. Engineering checks
- Assert the Stage264 method is wired into the actual production lyric prompt.
- Assert the existing Gemini request count and route are unchanged.
- Assert no quality score blocks first-draft delivery.
- Assert user brief, language, Music DNA, exclusions and two-output contract remain intact.
- Assert all runtime mirrors are byte-identical.
- Run syntax, prompt-wiring, regression and Android build checks.
- Confirm Render Stage252 configuration and Android package identity are unchanged.

### B. Controlled lyric evaluation
- Freeze the Stage263 baseline before testing.
- Use six new, unique prompts with a balanced spread: romance, family/relationship, friendship/community, personal turning point, reflective/identity theme and a genre-specific high-energy track. Avoid repeating the same narrative premise.
- Generate Stage263 and Stage264 outputs with the same prompt, language, Music DNA and model settings. Keep first drafts separate from any LYRICMIND edits.
- Randomise and anonymise outputs so raters do not know which version produced them.
- Use the same rubric and at least two independent raters where feasible. Keep disagreements visible; do not silently average away major differences.
- Score each dimension independently: story/semantic coherence; naturalness and idiom; originality; emotional credibility; artistry and imagery; section progression; hook/title identity; singability/text-based prosody; Music DNA fit.
- Require a short evidence note for every score below 7 or above 9. Do not inflate scores.
- Report per-dimension means, per-song scores, rater agreement and concrete failure patterns. Six samples are a directional pilot, not statistical proof of general superiority.
- Only claim improvement when the same rubric, comparable prompts and blinded evaluation show a repeatable advantage. If Stage264 regresses in any core dimension, diagnose and revise rather than hiding it in an overall average.

### C. Human listening test
Text-only review cannot verify melody, vocal delivery or actual singability. When Suno renders are available, conduct a separate listening pass for stress, breath, phrase flow, intelligibility, emotional fit and hook recall. Keep this result distinct from text-predicted Music Fit.

## 7. Known limitations

- The narrative-arc study is descriptive and does not prove that every good song follows one arc.
- Berklee and BMI articles are professional craft guidance, not controlled experimental proof.
- The metaphor study involved English-language participants; Turkish-language transfer must be tested rather than assumed.
- Autobiographical-memory findings do not justify inventing personal memories or forcing nostalgia.
- Computational creativity measures can assist diagnosis but cannot replace listeners.
- Six samples cannot establish universal superiority or performance across all 28 content languages and 53 Music DNA profiles.

## 8. References

1. Alberhasky, M. & Durkee, P. K. (2024). “Songs tell a story: The Arc of narrative for music.” *PLOS ONE*, 19(5), e0303188. https://doi.org/10.1371/journal.pone.0303188
2. Schiavio, A., Kempf, A., Bailes, F. & Benedek, M. (2025). “An Exploratory Analysis of Self, Other, and Computational Measures of Creativity in Song Lyric Writing.” *Music and Science*. https://doi.org/10.1177/20592043251364625
3. Tanberg, P., Yeung, R. C. & Fernandes, M. A. (2025). “Evidence of temporal and emotional alignment between song cues and their evoked autobiographical memories.” *Memory & Cognition*, 53, 2394–2405. https://doi.org/10.3758/s13421-025-01717-w
4. Rasse, C., Onysko, A. & Citron, F. M. M. (2020). “Conceptual metaphors in poetry interpretation: a psycholinguistic approach.” *Language and Cognition*, 12(2), 310–342. https://doi.org/10.1017/langcog.2019.47
5. Zyga, M. (2020). “Conceptual metaphors in lyrics, vocal realization and music – reinforcement or modification of emotional potential.” *Crossroads: A Journal of English Studies*, 31, 44–65. https://doi.org/10.15290/CR.2020.31.4.03
6. Stolpe, A. (Berklee Online). “How to Use Sensory Language in Song Lyrics.” https://online.berklee.edu/takenote/how-to-use-sensory-language-in-lyrics/
7. Stolpe, A. (Berklee Online). “Song Lyrics: Writing with Small Moments.” https://online.berklee.edu/takenote/small-moments-write-the-song/
8. Stolpe, A. (Berklee Online). “How to Write Song Lyrics.” https://online.berklee.edu/takenote/how-to-write-song-lyrics/
9. Pattison, P. (Berklee Online). “Prosody in Music and Songwriting.” https://online.berklee.edu/takenote/prosody-in-music-and-songwriting/
10. Chase, E. (Berklee Online). “Direct Address in Songwriting.” https://online.berklee.edu/takenote/direct-address-in-songwriting-writing-lyrics-that-feel-like-conversations/
11. Blume, J. (BMI, 2023). “Tips for Writing a Great Story Song.” https://www.bmi.com/advice/tips-for-writing-a-great-story-song
12. Blume, J. (BMI, 2015). “The Art of Rewriting Songs.” https://www.bmi.com/advice/the_art_of_rewriting_songs
13. BMI Creative Team (2018). “What are the most important things songwriters can do to improve their songs?” https://www.bmi.com/advice/what-are-the-most-important-things-songwriters-can-do-to-improve-their-song
