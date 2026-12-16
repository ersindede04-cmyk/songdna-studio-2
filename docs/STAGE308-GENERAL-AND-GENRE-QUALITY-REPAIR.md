# MelodiDNA Stage308 — General and Genre-Specific Lyric Quality Repair

**Base:** Stage307 / 8.5.50 / versionCode 150  
**Proposed target:** Stage308 quality-repair specification  
**Scope:** One consolidated Gemini songwriting instruction with one selected primary-genre preset.  
**Non-goal:** Adding prompt layers, new model calls, new validators, new filters, or automatic full-song rewrites.

## 1. Decision

Stage308 should keep Stage307's human-centred topic diversity and optional-detail policy, while restoring the natural language and editorial clarity associated with the stronger Stage270/Stage276 examples.

The central correction is not to add more rules. It is to remove competing instructions, state priorities once, and give each primary genre a short, distinct writing identity.

The runtime should send **one coherent prompt**. It should contain:
1. The shared writing instruction below.
2. Exactly one preset for the user's selected primary Music DNA.
3. The user's brief, language, form and exclusions.

These are parts of one prompt, not new generation stages or additional Gemini calls. Do not append the full text of every genre preset.

## 2. Shared writing instruction

Use this as the common instruction for lyric generation:

> Follow the user's requested subject, facts, language, point of view, form and exclusions. Preserve the selected primary Music DNA.
>
> Write a distinctive, believable song in natural language. Prefer clear meaning and the way a real person would express the thought over rhyme or decorative poetry. Never change grammar, word order or word choice just to make lines rhyme. An unrhymed line is better than an unnatural one.
>
> Give the song a clear human point of view. When the brief calls for a story, make the character's desire, obstacle, meaningful action and resulting change understandable. Let events and decisions cause the ending; do not announce a conclusion that the song has not earned. Do not force a plot onto a groove-led or mood-led song.
>
> Use concrete details only when they reveal character, clarify what happened, change the relationship or carry necessary emotion. Objects and places are allowed, but not required. Do not replace repeated object imagery with vague abstract words. Avoid reusing the same underlying situation with only different props or nouns.
>
> Make the chorus memorable through one clear, song-specific idea. Repetition must strengthen meaning, emotion or groove. Do not stretch the chorus with explanatory lines or repeat the same thought in several paraphrases.
>
> Fit phrase length, syllable density, stress, breath, cadence and repetition to the selected genre and tempo. Keep every line understandable and naturally singable. Preserve strong, distinctive lines; change only what is genuinely weak.

### Priority order

1. User's brief, facts, language and exclusions.
2. Selected primary Music DNA.
3. Meaning and natural language.
4. Human point of view and coherent development where appropriate.
5. Chorus identity and genre-appropriate form.
6. Prosody, rhyme and polish.

A lower priority must never damage a higher one. Do not repeat the same priority in multiple paragraphs.

## 3. Genre-specific writing presets

Select **one** preset based on the primary Music DNA. These are lyric-writing behaviours, not instructions to change the instrumental arrangement or override the user's selections.

### A. Organic Rap

> Write natural, rhythmically grounded rap with a warm, organic Boom Bap / Soul Hip-Hop character. Use a believable conversational voice, clear thought progression, grounded observations and a natural rap cadence. Let internal rhythm and rhyme support the thought; never bend Turkish or another selected language to complete a rhyme. Keep the delivery human and dry rather than automatically turning it into a highly sung melodic-trap performance. Do not import Drill aggression, trap ad-lib density or cloud-rap abstraction unless the user explicitly selects those elements.

**Repair target:** Preserve Organic Rap's own voice and groove; do not let it collapse into generic Melodic Rap, Modern Trap or Drill. Avoid confusing musical identity with lyrical quality: the lyric should still be judged for meaning, naturalness and originality.

### B. Boom Bap / Soul Hip-Hop

> Use grounded storytelling, lived-in observations, reflective confidence and a natural, swung rap cadence. Let the narrator's perspective and the progression of thought carry the verse. Use soulful warmth without turning every line into nostalgia or moral commentary. Keep the hook direct and memorable; do not force dense rhyme chains.

**Difference from Organic Rap:** Boom Bap / Soul Hip-Hop may lean more explicitly into reflective, sample-led storytelling; Organic Rap's defining requirement is the natural organic rhythmic voice. Do not treat the two presets as interchangeable.

### C. Organic Afro House

> Use short, breathable, rhythm-aware phrases and a compact central vocal motif. Let repetition, response and small emotional shifts create movement. Keep the words immediate and natural; do not write long explanatory verses or force a multi-scene plot. Make repetition meaningful and easy to perform over the groove.

**Repair target:** Replace abstract corporate-sounding phrases and long explanatory lines with concise human language. Keep the genre's groove-led structure.

### D. Melodic Trap

> Use a contemporary conversational voice with a clear melodic refrain. Keep verses intimate and rhythmically controlled; let the chorus open emotionally and become easy to remember. Use imagery selectively and only when it sounds natural. Avoid turning every line into a metaphor or making the whole song uniformly dramatic.

**Repair target:** Keep the natural character interaction and emotional accessibility seen in stronger examples; remove rhyme-led odd phrases and strengthen the hook.

### E. Emotional Trap / Melodic Rap

> Build an intimate emotional perspective with a clear inner conflict or emotional shift. Use natural, direct verse phrasing and a more open melodic chorus. Let the narrator's realisation emerge from what happened rather than explaining the same feeling repeatedly. Keep the ending emotionally earned and avoid stock images of shadows, wounds, silence or darkness unless the specific song makes them necessary.

**Repair target:** Preserve introspection and melodic expression while reducing cliché, abstraction and unresolved endings.

### F. Modern Trap / Drill

> Use concise, current, direct language with strong rhythmic emphasis and a credible narrator. Let confidence or tension come from the character's actions and choices, not forced bravado, threats or random hard-sounding words. Keep lines punchy and understandable. Make the hook compact and rhythmically decisive.

**Repair target:** Maintain energy and edge without sacrificing grammar, meaning or natural phrasing. Do not make every line aggressive.

### G. Melodic Rap / Hip-Hop / R&B

> Keep verses conversational and rhythmically articulate, with a distinct melodic chorus. Let the narrator's point of view and the relationship or conflict develop from verse to verse. Use internal rhythm naturally; do not make every line a dense rhyme exercise. Give the hook one memorable phrase that belongs to this song.

**Repair target:** Reduce awkward lines and paraphrased repetition; improve verse-to-hook contrast and the chorus's central idea.

### H. Turkish Pop

> Write contemporary, idiomatic Turkish with a clear emotional direction and accessible melodic phrasing. Use natural sentence order and familiar, precise words. Make the chorus immediately understandable and memorable, with a strong melodic idea. Folk or makam colour belongs only when the user selects it; do not let it leak into the default pop identity.

**Repair target:** Natural Turkish and semantic clarity come before decorative poetry. Avoid malformed compounds, forced inversions and lines that sound written only to rhyme.

## 4. Language-specific application

- The shared priority is universal; the actual vocabulary, grammar, idiom and prosody must come from the selected song language.
- For Turkish, use contemporary spoken Turkish without flattening the writing into childish or overly plain sentences.
- Do not translate English metaphors or syntax literally into Turkish.
- Do not assume a Turkish lyric rule applies to other languages.
- Do not add a separate language model call or a new language-validation stage.

## 5. What must be preserved

- Stage307's human-centred topic diversity.
- Objects and settings remain optional, not banned.
- Stage302/303 story concepts remain available as guidance, not a compulsory plot.
- User-selected primary Music DNA and main song language remain authoritative.
- Secondary styles remain selectable layers only; they must not replace the primary genre.
- All supported content languages remain supported.
- Existing generation route and request count remain unchanged.
- Existing output remains Suno Styles + Lyrics.
- A low editorial score does not block first generation.
- No automatic full-song rewrite is introduced.
- No change to Android application ID, Render settings or backend configuration is part of this quality specification.

## 6. Genre-specific failure-to-repair map

| Genre | Main observed risk | Stage308 repair |
|---|---|---|
| Organic Rap | Loses its own identity; sounds like generic melodic trap or drill | Explicit organic rap voice, natural cadence, no automatic trap/drill behaviour |
| Boom Bap / Soul Hip-Hop | Repeated reflective clichés; weak progression | Grounded observation, narrator perspective, natural swung cadence |
| Organic Afro House | Long explanatory lines and abstract wording | Breathable phrases, meaningful motif and groove-led development |
| Melodic Trap | Rhyme-led odd wording and weak hook | Conversational verse, open melodic chorus, selective imagery |
| Emotional Trap / Melodic Rap | Cliché imagery and unresolved emotional arc | Earned realisation, specific inner conflict, less repeated explanation |
| Modern Trap / Drill | Forced aggression and broken phrasing | Credible directness, concise lines, action-based confidence |
| Melodic Rap / Hip-Hop / R&B | Awkward phrasing, repeated ideas, weak chorus contrast | Conversational verse, distinct melodic hook, clear progression |
| Turkish Pop | Unnatural Turkish and malformed poetic phrases | Idiomatic Turkish, clear syntax, accessible memorable chorus |

## 7. Acceptance tests

These are evaluation checks for the existing output, not a new runtime filter. A failed check should inform the next prompt revision; it must not block initial generation.

1. **Natural-language check:** Read each line as ordinary speech. If the wording sounds unnatural or its meaning is unclear, it needs revision.
2. **Rhyme check:** Remove the end rhyme mentally. If the line's meaning collapses, the rhyme is controlling the writing.
3. **Story check:** For story-led songs, can a listener explain who wants what, what gets in the way, what changes and why the ending follows? Do not require this checklist for groove-led songs.
4. **Specificity check:** Does at least one meaningful human choice, behaviour or relationship distinguish the song? Do not manufacture props or occupational settings to create specificity.
5. **Chorus check:** Can the listener identify the central hook after one reading? Does each repeated line add musical or emotional value?
6. **Genre check:** Would the lyric's phrasing and delivery still make sense for the selected primary Music DNA? Does it avoid drifting into a neighbouring genre?
7. **Originality check:** Is this a genuinely different human situation or point of view, rather than a familiar plot with different objects?

## 8. Controlled validation plan

Use the existing Stage276 and Stage307 test examples as the baseline. For each primary genre, create matched pairs with the same brief, language, form and Music DNA. Compare the existing prompt against the Stage308 consolidated prompt.

Score the same dimensions consistently:
- Natural language and semantic clarity.
- Story coherence / emotional progression (where appropriate).
- Originality and character specificity.
- Chorus / hook.
- Primary-genre fit and singability.

Do not claim improvement from prompt wording alone. Improvement is established only when matched outputs show better editorial results without reducing genre identity or topic diversity. Keep text quality scoring separate from audio or Suno performance claims.

## 9. Implementation boundary

This document defines the Stage308 quality target. It does not claim that the runtime prompt composer, APK, backend or Render deployment has been changed. Before changing runtime code, locate and inspect the actual prompt-composer source and all mirrored copies; then update the one prompt path and its existing tests without introducing another call or validation layer.
