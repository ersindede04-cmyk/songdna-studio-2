# MelodiDNA — Foreign-Language Song Evaluation Benchmark

**Evaluation date:** 2026-12-13  
**Scope:** Seven generated song samples in seven languages  
**Repository change type:** Documentation only; no application, prompt, backend, Android, or Render changes.

## 1. Executive summary

This benchmark consolidates the foreign-language song evaluations discussed in the December 2026 test conversation. It covers English, Spanish, Azerbaijani Turkish, Kurdish Kurmanji, Bengali, Russian, and French.

The seven-song descriptive mean is **7.19/10** (rounded to **7.2**), with a median of **7.3**, minimum **6.6**, maximum **7.8**, and range **1.2**. The population standard deviation is **0.41** (sample standard deviation **0.44**).

These are small-sample, human-assigned editorial ratings—not a statistically representative language benchmark. There is only one song per language, the same evaluator supplied the ratings, and the assessment is based on lyrics and written Music DNA prompts rather than audio recordings or native-speaker panels. Therefore, differences between languages must not be interpreted as evidence that MelodiDNA is inherently better or worse in a particular language.

## 2. Evaluation dimensions

Each song was reviewed on the same eight dimensions, each scored from 0 to 10:

1. Story and coherence
2. Target-language naturalness
3. Originality
4. Emotional impact
5. Rhythm and vocal flow (text-based estimate)
6. Chorus strength
7. Memorability
8. Music DNA fit (based on lyrics and style prompt)

The overall score is the arithmetic mean of the eight dimensions. Scores are editorial judgments. Rhythm/vocal flow and Music DNA fit cannot be fully validated without listening to the generated audio.

## 3. Song-level results

| Language | Sample / working identifier | Story | Naturalness | Originality | Emotion | Flow | Chorus | Memory | DNA fit | Recomputed mean |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| English | “The Lock Stays Shut” | 7.6 | 8.0 | 7.0 | 7.2 | 7.4 | 6.8 | 6.7 | 7.3 | **7.3** |
| Spanish | “El mapa de los días” | 8.4 | 8.1 | 7.3 | 8.2 | 7.4 | 7.6 | 7.7 | 7.5 | **7.8** |
| Azerbaijani Turkish | Road / discovery narrative (title not recorded) | 7.1 | 5.8* | 6.7 | 6.6 | 6.8 | 6.1 | 6.0 | 7.4 | **6.6** |
| Kurdish Kurmanji | Two people from different worlds (title not recorded) | 7.5 | 6.5* | 6.8 | 7.3 | 7.0 | 6.8 | 6.7 | 7.4 | **7.0** |
| Bengali | Unexpected meeting at a traffic light (title not recorded) | 8.2 | 7.2* | 7.8 | 7.8 | 7.0 | 7.2 | 7.0 | 7.2 | **7.4** |
| Russian | Couple supporting each other through a difficult period (title not recorded) | 7.2 | 6.5* | 6.2 | 7.2 | 6.8 | 6.5 | 6.4 | 7.0 | **6.7** |
| French | “Le temps des bacs à sable” | 8.2 | 7.8* | 7.0 | 8.0 | 7.2 | 7.3 | 7.2 | 7.5 | **7.5** |

\* Naturalness ratings for Azerbaijani Turkish, Kurmanji, Bengali, Russian, and French are provisional editorial estimates and have not been validated by independent native speakers or language specialists.

### Arithmetic consistency note

The earlier conversational Bengali headline score was stated as **7.3**. The eight recorded dimension scores average **7.425**, which rounds to **7.4** under conventional one-decimal rounding. This report uses the reproducible dimension mean (**7.4**) in aggregate calculations and preserves this correction transparently.

The Russian score was also recalculated from its eight dimensions: **6.725**, rounded to **6.7**. The Azerbaijani score is **6.5625**, rounded to **6.6**; the English score is **7.25**, rounded to **7.3**; Spanish is **7.775**, rounded to **7.8**; and Kurmanji is **7.0**.

## 4. Descriptive statistics

### 4.1 Overall scores

| Statistic | Result |
|---|---:|
| Number of songs | 7 |
| Number of represented languages | 7 |
| Mean of recomputed song scores | **7.19** |
| Median | **7.30** |
| Minimum | **6.6** |
| Maximum | **7.8** |
| Range | **1.2** |
| Population standard deviation | **0.41** |
| Sample standard deviation | **0.44** |

The mean is calculated from the seven one-decimal song scores shown above. Because there is one observation per language, these statistics describe this set of samples only; they do not estimate language-level performance.

### 4.2 Mean by evaluation dimension

The following values are the arithmetic means of the seven dimension scores, before rounding:

| Dimension | Mean |
|---|---:|
| Story and coherence | **7.74** |
| Target-language naturalness | **7.13** |
| Originality | **6.97** |
| Emotional impact | **7.47** |
| Rhythm and vocal flow | **7.09** |
| Chorus strength | **6.90** |
| Memorability | **6.81** |
| Music DNA fit | **7.33** |

**Highest average dimensions:** Story/coherence (7.74), emotional impact (7.47), and Music DNA fit (7.33).  
**Lowest average dimensions:** Memorability (6.81), chorus strength (6.90), and originality (6.97).

These averages are descriptive and should not be mistaken for objective measurements. In particular, the language-naturalness average combines ratings with different confidence levels; five of the seven require native-speaker validation.

## 5. Per-language observations

### English — “The Lock Stays Shut” (7.3)

A grounded mystery built around a key and a locked cellar door. The English phrasing was assessed as comparatively natural, but the chorus had a weaker hook and some images were semantically unclear. The story premise was distinct from the recurring success or long-distance romance templates seen in other tests.

### Spanish — “El mapa de los días” (7.8)

An intimate everyday-life story about a couple finding meaning in ordinary shared routines. It was the strongest overall sample in this set, with balanced story, language, and emotional scores. Familiar romantic imagery and a few abstract phrases limited originality. The positive naturalness assessment is still based on one sample, not a Spanish native-speaker panel.

### Azerbaijani Turkish — road / discovery narrative (6.6)

A person travels outward and gradually turns the journey into an inward search. The central idea is understandable, but several expressions appeared to be direct transfers from Turkey Turkish or non-idiomatic constructions. The main improvement area is target-language naturalness, followed by chorus memorability and more concrete story detail. The language score is provisional.

### Kurdish Kurmanji — two people from different worlds (7.0)

The song explores two people who speak different languages but try to understand one another through silence and emotion. The central “ez / tu / em” (“I / you / we”) contrast gives the chorus a clear conceptual anchor. The story remains abstract and relies on familiar “eyes / heart / silence” imagery. Kurmanji grammar, idiom, and regional naturalness require native-speaker review; the naturalness score is provisional.

### Bengali — unexpected meeting at a traffic light (7.4 recalculated)

Two former partners unexpectedly see each other in adjacent cars at a traffic signal, recognize one another, and leave in different directions without speaking. This is one of the most concrete and distinctive story premises in the set. Some lines appear overly abstract or semantically awkward, and the chorus could have a sharper hook. The naturalness score is provisional pending review by a Bengali native speaker.

### Russian — couple supporting each other through a difficult period (6.7)

The song presents a couple in a difficult urban period, relying on each other for support. Its emotional intention is clear, but it falls back on familiar images such as grey concrete, snow, ash, smoke, burning bridges, and survival. Some lines are unnatural or unclear, and a technical-sounding word (“алгоритм”) disrupts the intimate register. Story specificity, natural Russian phrasing, originality, and chorus memorability are the main improvement areas. The naturalness score is provisional.

### French — “Le temps des bacs à sable” (7.5)\n\nA childhood-to-adulthood story built from tangible memories: scraped knees, shared snacks, bicycles, whispered secrets, rusted football goals, and an old school bus ticket. The progression is emotionally coherent and the question of what was gained or lost by growing up gives the chorus a relatable center. Some expressions are unclear or non-idiomatic (including “On a troqué les rêves contre le dur”), and the chorus remains more explanatory than hook-driven. The French naturalness score is provisional and should be checked by native speakers.\n\n## 6. Cross-language findings

1. **The shared quality framework is usable across languages, but naturalness is language-specific.** Story coherence, originality, emotional impact, chorus strength, and memorability can be reviewed with common criteria. Idiom, grammar, stress, register, and lyric conventions must be judged within each target language.
2. **Concrete scenes tend to create more distinctive stories.** The Bengali traffic-light encounter and Spanish everyday-life narrative provide identifiable situations. Abstract journeys, silence, inner emptiness, and generalized struggle can become interchangeable if not anchored in specific events.
3. **Chorus strength and memorability are recurring improvement areas.** Both have the lowest dimension means in this seven-song set. A clear central idea is not automatically a memorable melodic hook.
4. **Naturalness must not be sacrificed for poetic appearance or rhyme.** Awkward grammar, unclear metaphors, and technical filler weaken the listener's trust in the narrator.
5. **Genre expression should remain genre-aware.** Natural language is universal; poetic density, metaphor, sentence length, and directness should continue to follow the selected Music DNA rather than a single literary style.
6. **Do not add a new generation pass based on this small sample.** These results identify review targets, not proof that the prompt architecture should change. Preserve the current successful generation approach until controlled tests show a reliable improvement.

## 7. Limitations and statistical interpretation

- Sample size: seven songs total, one per language.
- Sampling: convenience sample from conversational tests, not random or balanced sampling.
- Evaluator: one conversational evaluator; no independent raters, blind scoring, or inter-rater reliability.
- Language validation: no native-speaker panel; five naturalness scores are explicitly provisional.
- Audio: no audio files were evaluated. Vocal delivery, actual rhythmic fit, melody, production quality, and listener recall were not measured.
- Independence: the eight dimensions are related editorial judgments, not independent experimental variables.
- Statistical power: with one song per language, no meaningful inferential comparison between languages is possible. No p-values, confidence intervals, or causal claims are warranted.

Accordingly, this is a **descriptive pilot benchmark**, not evidence of statistically significant language differences or a validated model-wide quality score.

## 8. Recommended next validation round

1. Generate at least 5–10 songs per language across multiple Music DNA profiles and distinct story types.
2. Have at least two native speakers independently rate language naturalness, grammar, idiom, and cultural register.
3. Keep the same eight dimensions and scoring anchors across samples.
4. Evaluate audio separately for vocal flow, prosody, melody fit, and memorability.
5. Track both per-song scores and per-language distributions; report mean, median, standard deviation, range, and sample size.
6. Use matched prompts or controlled A/B tests before attributing improvements to a prompt or code change.
7. Keep the editorial audit non-blocking; do not prevent lyric generation because a score is low.

## 9. Baseline decision

This document records the current seven-language pilot and its limitations. It does **not** authorize changes to app code, Gemini call count, prompt layering, production configuration, or Render. The established MelodiDNA standard remains:

- Natural, idiomatic language in the selected target language.
- Coherent, human, and distinctive stories.
- Meaning before rhyme.
- A memorable chorus with a clear central hook.
- Genre-appropriate artistic expression without forced poetry.
- Primary Music DNA preserved.

---
**Data provenance:** Scores and qualitative observations were consolidated from the seven song evaluations in the conversation dated 2026-12-13. Missing song titles are labeled descriptively rather than invented.
