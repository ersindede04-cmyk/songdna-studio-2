> **Güncellik notu (2026-12-11):** Bu belge Stage256 Faz 1 için yardımcı teknik uygulama planıdır; ayrı bir kalite standardı değildir. Güncel ve bağlayıcı kalite ilkeleri [MelodiDNA 8.5 Güncel Ana Kalite Standardı](./MELODYDNA-8.5-CURRENT-QUALITY-STANDARD.md) içinde birleştirilmiştir. Buradaki test senaryoları ve uygulama sırası, ana standardı tamamladığı ölçüde korunur.

# MelodiDNA 8.5 — Stage256 Phase 1: Story Naturalness & Originality

Status: implementation specification and acceptance baseline  
Target branch: `stage256-development`  
Source baseline: Stage254 advisory runtime  
Priority: story quality only; UI and interface translations are out of scope.

## 1. Product outcome

A listener should feel that a real person could have lived the story. The writing may be poetic, but the people, choices, details and consequences must remain believable. Do not optimize for decorative language, dramatic intensity, rhyme density or novelty at the expense of human truth.

## 2. Generation sequence

The story planner must follow this order internally:

1. **Extract the human premise.** Identify the user's actual subject, relationship, situation, desire, pressure, emotional stake and any explicit facts. Do not mistake a mood word or decorative noun for the story.
2. **Choose a credible human situation.** Select an event or decision that could plausibly happen in the stated social, cultural, historical and musical context. Ordinary situations are valid; do not manufacture tragedy to create importance.
3. **Give each character a reason.** Every meaningful action should follow from a motive, need, fear, value, misunderstanding or practical constraint. A character must not act merely to move the plot.
4. **Connect cause and consequence.** The central event must change something: a choice, relationship, understanding, responsibility, expectation or emotional position. Avoid unrelated scene fragments.
5. **Choose a fitting narrative shape.** Do not force a fixed exposition-conflict-twist-resolution template. Possible shapes include a decision already made, a promise being kept, a quiet refusal, an encounter, a consequence arriving late, an admission, a memory changing the present, or an unresolved but meaningful moment.
6. **Render with restraint.** Use a few precise details that reveal character or situation. Remove object inventories, decorative weather, stock scenery, abstract filler and metaphors that do not add meaning.
7. **Perform a human plausibility pass.** Check whether a person could naturally say, do, remember and feel these things in this order. Repair only what is weak; do not over-polish the voice into generic literary language.

## 3. Naturalness gates (advisory, never generation-blocking)

Evaluate separately:

- **Idiomatic language:** native syntax, collocations, register and conversational plausibility in the requested language.
- **Human motivation:** actions and reactions have understandable reasons; characters are not props.
- **Emotional credibility:** emotion is carried by choices, restraint, details and consequences, not repeated emotion labels.
- **Scene credibility:** setting and social details fit the people, period, place and context.
- **Narrative continuity:** narrator, tense, point of view, relationships, time and character knowledge remain stable.
- **Artistic restraint:** no forced rhyme, fake proverb, artificial inversion, ornamental filler or over-written line.

A flagged issue should cite the exact phrase or story event and explain the defect briefly. A score is not evidence by itself. Do not reject, suppress, delete or automatically regenerate successful lyrics because of a low advisory score.

## 4. Originality: compare the premise, not just the vocabulary

For each recent story, retain a compact, privacy-conscious narrative fingerprint where the existing app architecture permits it:

- premise / human situation
- central event or decision
- protagonist role and relationship pattern
- point of view
- conflict or pressure source
- narrative shape
- emotional movement
- setting family and salient scene anchors
- ending mode (resolved, open, changed understanding, quiet acceptance, etc.)

Use this history as a **soft anti-repetition signal**. It must never override the user's current topic, named people, explicit events, chosen point of view or selected Music DNA.

A new story is not meaningfully original if it only changes names, objects, weather or location while retaining the same relationship pattern, event sequence and ending. Detect structural similarity.

Avoid repeatedly defaulting to beaches, sea, rain, grey skies, old houses, village streets, bridges, construction sites, projects, lonely cafés, missed calls and other familiar stock anchors. These are not banned when genuinely requested; they must not become automatic scene generators.

Do not create randomness for its own sake. Do not add sudden deaths, secrets, mysteries, betrayals, coincidences, extra characters or dramatic reveals without support from the user's premise.

## 5. Multilingual integrity

The story must be composed directly in the requested language. Do not draft in Turkish or English and translate. Apply the requested dialect/register when supplied. The universal checks are shared, but grammar, idiom, rhythm, stress, rhyme habits and cultural references must be language-specific. Do not impose Turkish syntax or a single syllable/rhyme template on other languages.

## 6. Music DNA relationship

The selected primary Music DNA governs delivery constraints such as diction, syllable density, stress, phrasing and emotional intensity. It does not authorize changing the story's facts or turning a traditional story into modern pop imagery (or vice versa). Preserve the user's musical selection. Treat music fit as a constraint on expression, not a source of plot clichés.

## 7. Lyrics handoff

The story brief should give the lyric writer:
- who is involved and what their relationship is (when relevant);
- what is happening and why;
- what changes or remains unresolved;
- the emotional movement and point of view;
- user-specified facts and exclusions.

Do not turn the story brief into lyrics, rhyming couplets, section labels or production notes. The lyric writer must preserve the premise and causal chain while creating a distinctive hook. A chorus may deepen or crystallize the story, but must not introduce an unrelated subject.

## 8. Targeted repair policy

- Audit first; do not silently rewrite.
- Preserve all user-specified facts, characters, relationships, events, narrator and unselected sections.
- If the user selects a passage for Gemini editing, repair only that passage and the minimum context required for grammatical continuity.
- If no concrete defect is found, leave the text unchanged.
- Never replace a coherent, specific story with a generic "more poetic" version.

## 9. Acceptance suite — required scenario families

The Stage256 story engine must be tested with repeated generations across the same broad theme, not only one hand-picked example.

1. **Everyday consequential choice:** a believable decision with a visible consequence; no melodrama added.
2. **Quiet relationship change:** emotional subtext without repeatedly naming the emotion.
3. **Promise / responsibility:** action follows from a credible obligation, not a random twist.
4. **Memory with present consequence:** past detail changes a present decision; timeline remains clear.
5. **Encounter / missed opportunity:** no cinematic coincidence or stock missed-call plot.
6. **Open ending:** unresolved but emotionally legible; no forced neat resolution.
7. **User-constrained story:** explicit people, event, point of view and exclusions remain intact.
8. **Traditional Music DNA:** story world and diction remain culturally and musically compatible without invented folklore.
9. **Non-Turkish language:** native idiom and syntax; no Turkish/English translation artifacts.
10. **Repeated-generation diversity:** premise, causal structure, character roles, scene family and ending mode vary; noun swaps do not pass.

For each scenario, record:
- exact prompt and selected Music DNA;
- generated story brief and final lyrics;
- independent scores for naturalness, premise originality, causal coherence, emotional credibility, artistic restraint and singability/music fit;
- concrete evidence for every deduction;
- whether generation succeeded regardless of advisory score;
- whether audit left the lyrics unchanged;
- whether targeted editing changed only the selected passage.

## 10. Phase 1 completion criteria

Phase 1 is complete only when:
- the existing Stage254 runtime and production contracts are preserved;
- story generation remains available even when an advisory score is low;
- no automatic full-song rewrite is introduced;
- the human plausibility and structural originality checks are implemented and tested;
- repeated-generation tests show meaningful plot diversity, not cosmetic word substitution;
- all existing lyric/style generation and app identity checks continue to pass.

Do not claim runtime integration or APK completion from this specification alone. UI redesign and 14-language interface translation remain deferred.
