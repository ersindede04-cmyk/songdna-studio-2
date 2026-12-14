> **Güncellik notu (2026-12-11):** Bu belge Stage256'a ait ayrıntılı uygulama sözleşmesidir. Kalite ilkelerinin tek güncel ve bağlayıcı kaynağı [MelodiDNA 8.5 Güncel Ana Kalite Standardı](./MELODYDNA-8.5-CURRENT-QUALITY-STANDARD.md) belgesidir. Bu dosya yalnızca Stage256 uygulama ayrıntılarını tamamlar; ana standartla çelişen eski bir ifade varsa ana standart geçerlidir.

# MelodiDNA 8.5 — Stage256 Story Quality Contract

Status: implementation contract for Stage256  
Base: Stage254 source line  
Primary objective: improve story-generation naturalness and originality.  
Deferred: interface redesign and UI translations.

## 1. Non-negotiable product goal

A generated song must feel like a believable human experience expressed with artistic restraint. It must not read like a collection of unrelated poetic images, a generic AI story template, a rhyme exercise, or a catalogue of everyday objects.

Naturalness and originality are the two highest-priority dimensions. More ornate language is not automatically better.

## 2. Naturalness requirements

- Use idiomatic, fluent language in the requested language and register.
- Prefer clear, speakable sentences and natural word order.
- Make character actions, reactions, motives, and consequences psychologically plausible.
- Let emotion emerge through choices, details, dialogue, and consequences; avoid repeatedly naming the emotion.
- Use imagery only when it sharpens the scene or feeling.
- Reject forced rhymes, artificial inversions, translated-sounding phrases, fake proverbs, abstract filler, and decorative wording without narrative purpose. Do not inject unrelated shopping, market-stall, vegetable-chopping, knife/tool or ingredient-list details into an emotional or romantic story merely to simulate realism or fill a rhyme. Food and household actions remain valid when they are genuinely part of the premise and causally connected to the characters.
- Do not add random dramatic twists, mysteries, deaths, secret identities, coincidences, or extra characters merely to make a story appear original.
- Avoid mundane object inventories and scenes that feel like a market-stall list.

## 2A. Everyday routine is not a story by itself

The default is to omit routine daily activity and enter the heart of the story: its human conflict, emotional truth, decisive event or distinctive point of view. A song is not a diary recording a character's day. A factory whistle, shift ending, service bus and trip home should usually not appear at all. Including them merely to make a lyric sound realistic or natural produces banal, flat, diary-like writing. Such details may appear only exceptionally, in very small measure, when they carry indispensable literary meaning, symbolic weight or mark a genuine narrative rupture.

- Everyday settings are allowed, but the generator is not required to include them. Prefer moving directly to the inner conflict, relationship fracture, decision, loss, desire or distinctive event.
- Do not generate factories, shifts, whistles, commutes, service buses, trips home, shopping or household chores as default scenes or event sequences.
- Use such details only when indispensable to the story's artistic meaning, and then with the fewest words possible. They may function as a symbol, quiet contrast or turning point, never as realism filler.
- A chronological account of a workday is not a plot and must not be converted into lyrics.
- Plausibility or conversational naturalness alone does not justify a detail; it must make a clear artistic and emotional contribution.
- If removing a detail does not change the story, character, tension or emotion, remove it.
- Naturalness means selecting necessary, meaningful details, not transcribing mundane activity.

## 2B. Turning an everyday detail into a literary device

A person, profession, object, sound or place from ordinary life may appear in a song, but the lyric does not need to narrate that thing's routine operation. The detail earns its place when it becomes emotionally or narratively connected to the central story.

- A florist may briefly appear as an encounter that makes a loved one's absence felt; there is no need to describe the shop, the florist's work, customers or morning routine.
- An object, place or chance encounter may carry an association with longing, loss, hope, regret, devotion or the narrator's inner conflict.
- The value of the detail lies not in its everyday realism but in the new meaning it gives the central emotion.
- Prefer a concise evocative detail over lengthy explanation. Leave room for the listener to infer rather than explaining everything.
- Streets, flowers, city images and passing people should not be listed as scenery; connect them to one emotional thread and the narrator's inner world.
- Do not force every detail into a metaphor. Some details may remain plain and literal; what matters is their natural, meaningful function in the song.
- Learn the technique, not the wording, from reference songs. Do not imitate or rewrite their distinctive lyrics.
- **Maintain one emotional center:** Identify the song's central feeling or human concern. Every encounter, person, place and image should deepen that center or advance the story; a striking detail must illuminate the main story, not replace it.
- **Move from detail to emotion:** An ordinary person or encounter can briefly open a window into the narrator's inner world. A florist asking about the absent beloved, for example, can make absence tangible without turning the lyric into a description of the florist's occupation. Learn the device, never copy the reference's wording or distinctive imagery.
- **Make place narratively connected:** If a city or neighborhood appears, streets, shores, stops, buildings and passersby must not become a tourist-style inventory. Connect each image to the same emotional thread, memory or change in the narrator.
- **Build a coherent image chain:** Multiple details are welcome, but they must not sit beside one another as unrelated poetic postcards. Each should connect to the next through emotion, association or causality.
- **Suggest rather than explain:** Do not repeatedly tell the listener what to feel. Let a glance, brief question, familiar place or small encounter carry the emotion when it can. Leave interpretive space for the listener.
- **Apply a focus test:** For every verse, ask what aspect of the central story it deepens. If there is no clear answer, do not keep the passage merely because it sounds pretty.

## 3. Originality and diversity requirements

- Each new story should have its own premise, point of view, character situation, central event, and emotional movement.
- Do not recycle the same scene family, setting, conflict, character role, reveal, or ending across successive outputs.
- Treat recent narrative history as a soft anti-repetition signal, never as an instruction that overrides the user's current topic, explicit details, or chosen Music DNA.
- Avoid repeating the same stock scene and plot structure. Do not ban sea, rain, forests, mountains, rivers, seasons or nature imagery as word categories; use them whenever they genuinely serve the story. Flag disconnected market-shopping, ingredient and food-preparation details when they function only as filler.
- Do not simply replace nouns while preserving the same underlying plot.
- Vary narrative form when it naturally fits: a decision, a missed opportunity, a quiet reconciliation, a promise kept or broken, an unexpected responsibility, a memory with present consequences, an encounter, a personal turning point, or another plausible human situation.
- Do not force every song into a fixed beginning-conflict-twist-resolution template.

## 4. Story coherence

- Preserve the user's stated subject, named people, relationships, events, point of view, and intended emotional territory.
- Establish a clear situation and a reason for the central event.
- Keep time, place, narrator, tense, relationships, and character knowledge consistent.
- Ensure that actions cause believable consequences.
- The chorus should deepen, reframe, or emotionally crystallize the story rather than introduce an unrelated subject.
- A story may remain unresolved when that is more truthful than a neat ending.

## 5. Refined artistic language

- Aim for elegant, memorable, emotionally resonant writing without becoming artificial or obscure.
- Prefer a precise detail over several generic adjectives.
- Avoid clichéd declarations and familiar AI-sounding phrases.
- Do not use rhyme as the reason for a word or event to exist.
- Keep the story's vocabulary and social world compatible with its language, setting, period, and selected musical tradition.

## 6. Music-DNA compatibility

- Preserve the selected primary Music DNA.
- Match diction, syllable density, stress, phrasing, and emotional intensity to the selected groove and vocal delivery.
- Traditional contexts must not be casually modernized; modern styles must not be forced into traditional diction.
- Music fit is a constraint on delivery, not permission to distort the story.

## 7. Independent quality evaluation

Evaluate each dimension independently; do not let one high score inflate another:

1. Naturalness of language
2. Originality of premise and scene
3. Causal and character coherence
4. Emotional credibility and subtext
5. Artistic precision and cliché control
6. Singability and Music-DNA fit

Return evidence-based scores and short issue descriptions. Do not inflate scores. A low score must not block or delete an otherwise successfully generated song. Quality review is advisory and must not become a hidden generation gate.

## 8. Editing safety

- Do not automatically rewrite the entire song after generation.
- Preserve the user's story, characters, events, narrator, language, and all unselected sections.
- Prefer a minimal, targeted repair to a specific weak line or selected passage.
- Keep the existing manual section-selection and Gemini-assisted edit workflow.
- If no meaningful defect is found, leave the text unchanged.

## 9. Stage256 acceptance tests

A Stage256 build is not considered story-quality complete until tests demonstrate:

- Natural, idiomatic output without forced syntax or rhyme.
- Distinct premises and plot structures across repeated generations with the same broad theme.
- Recent-story guidance reduces motif reuse without overriding a newly selected user topic.
- Character motives and event consequences remain plausible.
- No accidental switch of narrator, relationship, tense, or story subject.
- The chorus remains connected to the verses.
- Selected Music DNA remains primary and compatible with diction and phrasing.
- Low quality scores do not suppress successful lyric generation.
- Auditing does not rewrite lyrics.
- A targeted edit changes only the selected passage and preserves the rest.
- Existing lyric and style generation contracts, app identity, package ID, and backend compatibility remain intact.

## 10. Scope discipline

Stage256 prioritizes story naturalness and originality above new features. Do not spend this stage on UI redesign or the 14-language interface translation work unless a change is strictly required to keep the existing build functioning.

Preserve the working Android source baseline applicable to the selected build workflow. For Render, Stage252 is the sole approved backend reference and compatibility baseline. Do not change production Render services or credentials as part of story-quality work without a separately verified, explicitly approved scope.
