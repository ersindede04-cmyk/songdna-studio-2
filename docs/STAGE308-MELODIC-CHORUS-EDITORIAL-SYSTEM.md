# MelodiDNA Stage308 — Melodic Chorus Editorial System

**Base:** Stage307 / 8.5.50 / versionCode 150  
**Target:** Stage308 / 8.5.51 / versionCode 151  
**Branch:** `stage308-melodic-chorus-editorial-system`  
**Application ID:** `com.songdna.studio`

## 1. Research basis

### Historical MelodiDNA evidence

The Stage285 genre review records these strongest directly assessed examples:

| Primary Music DNA | Example | Editorial score | Transferable craft signal |
|---|---|---:|---|
| Turkish Pop | Zirvenin Gölgesi | 7.8/10 | Natural contemporary Turkish, accessible melodic chorus, section contrast, coherent emotional progression |
| Emotional Trap / Cloud Rap | Sessiz Adımlar | 7.7/10 | Everyday relationship detail, intimate natural language, emotion emerging from small human behavior, no slogan-led writing |
| Melodic Rap / Hip-Hop / R&B | Ustalık Kitabı | 7.5/10 | Conversational rap verse, clear melodic-chorus contrast, natural syllable placement and inner rhythm |
| Melodic Trap | Gülümse Yeter | 7.5/10 | Conversational melodic verse, character-revealing event, clear melodic refrain |

The Stage285 report is a cross-check of the genre-specific approaches, but the following actual prior-chat excerpts add more direct chorus evidence. These are user-supplied lyric excerpts recalled from the user's earlier conversations; they are not in the repository's Stage285 report.

| Song | Primary Music DNA | Score | Exact surviving chorus excerpt | What the evaluation showed |
|---|---|---:|---|---|
| Kahve Lekesi | Melodic Trap / Emotional Trap / R&B | 8.1/10 | “İkimiz de sakar, ikimiz de utangaç, / İlk cümlenden belliydi halimiz yavaş yavaş. / Biri ceketini düşürür, diğeri kelimeyi, / O garip gülüşün kurtardı bütün geceyi.” | Personal, character-specific first-date behavior supported originality. Critique: the title was not a clear repeatable hook; some phrases were generic or awkward and the lines could be tightened. |
| Kahkaha Payı | Melodic Trap / Emotional Trap / Atmospheric R&B | 7.8/10 | “İkimiz de tuhafız, biraz dağınık, biraz kendi halinde / Kahkahalar yükseliyor bu ilk buluşmanın en derin yerinde / Senin o garip hikayene, benim saçma cevabıma / Gülüyoruz dünyayı unutup, şu anın tam ortasında” | Distinctive comic behavior and lived detail helped originality. Critique: “ilk buluşmanın en derin yerinde” sounded artificial; chorus was long, partly generic and lacked a short repeatable title-centred hook. |
| İlk Kahve Lekesi | Melodic Trap / Emotional Trap / R&B | 7.6/10 | “O ilk kahve lekesinde, o ilk gülüşte / Dünya küçüldü sanki, kaldık bu düşte / Ne bir plan, ne bir kural, ne de bir yalan / Gözlerinde parlayan, o gerçek an / (Ah!) Gülüşün saklı kalsın bende / (Of!) Bir kahve lekesi kadar derinde.” | A concrete encounter created a memorable starting image. Critique: “Bir kahve lekesi kadar derinde” was an unnatural metaphor; the hook itself was assessed lower than the story and emotional effect. |
| Sessiz Adımlar | Emotional Trap / Melodic Rap / Cloud Rap | 7.5/10 in a later review; Stage285's earlier table records 7.7/10 | “Gündelik telaşın içinde sessiz bir bağ / Ne büyük sözler var ne de uzak bir dağ / Yavaşça çoğalan bu eksik parça / Seninle tamamlanıyor her an, yavaşça” | Intimate everyday details helped the verses, but the chorus relied on broad abstractions (“sessiz bir bağ”, “eksik parça”), had a weak title connection and was not memorable enough. The two scores belong to separate assessments. |

The actual excerpts show an important distinction: a song can score well because its verses contain believable, character-specific moments even when its chorus still needs work. Therefore do not copy the coffee or first-date motifs, and do not assume the best-rated song has a perfect chorus. Extract the craft: a distinctive human moment, natural phrasing, an emotional centre, and a concise repeatable anchor. The 8.1 example is especially useful for lived-in naturalness; the 7.6 example is a warning against turning a concrete object into an unnatural metaphor.


Stage307's seven-song review averaged 6.8/10. It identified forced/unnatural expressions, weak continuation after a promising chorus idea, generic refrain language, and long explanatory lines that did not fully fit the selected groove. The review also found positive movement toward human-centered stories and away from object-led plots.

### External songwriting research

- Byron, Rushworth & Stewart (2025), *Popular Music Excerpts Are Rated As More Memorable And Salient If They Involve Vocals, Compound Hooks, and Choruses*, Music Perception. The study reports higher memorability/salience ratings for vocal toplines, choruses and compound hooks. This supports treating the chorus as a coordinated lyrical/melodic centre, not merely a rhyme pattern. https://doi.org/10.1525/mp.2024.2322897
- Duinker (2021), *Segmentation, Phrasing, and Meter in Hip-Hop Music*, Music Theory Spectrum. The analysis connects linguistic, syntactic, articulatory and bodily phrasing with vocal rhythm and meter. This supports evaluating rap phrasing through natural syntax and rhythmic placement together. https://doi.org/10.1093/mts/mtab003
- Byron & O'Regan (2022), *Hooks in Popular Music*. The book frames hooks as interactions among melody, rhythm, harmony, production, lyrics and cultural meaning. https://doi.org/10.1007/978-3-031-19000-1

Research informs design principles; it does not guarantee commercial success or prove that one prompt causes higher scores.

## 2. Stage308 decision

Add a compact, conditional melodic-chorus editorial layer to the existing Stage307 prompt. It is inserted after song form/hook guidance and before prosody/delivery, so the model first understands the song's form and then shapes the melodic refrain before final vocal phrasing.

### Editorial sequence

1. **Find the emotional thesis:** identify the one feeling, realization, desire, contradiction or decision that makes this song distinct.
2. **Create a song-specific hook:** express that centre in a memorable, singable phrase that belongs to this song, not a reusable slogan.
3. **Use art selectively:** a fresh image, metaphor, contrast or emotional turn is welcome when it clarifies the thought. Do not decorate every line or mix unrelated metaphors.
4. **Keep rhyme subordinate:** no mandatory end-rhyme scheme, rhyme quota or forced couplets. Natural grammar, idiom, meaning and stress outrank rhyme. Assonance, internal rhyme and consonance are optional sound tools, not requirements.
5. **Make repetition meaningful:** a recognisable anchor may return; surrounding lines should deepen, turn or sharpen its meaning rather than restate the same idea.
6. **Shape for melody:** use natural language-specific stress, breath, vowel flow, phrase length and cadence. Do not impose a fixed syllable count when it harms the line.
7. **Run a meaning check:** every line must make sense in context; remove rhyme-only words, unnatural inversions, empty abstractions and decorative filler.

### Conditional Music DNA coverage

- Emotional Trap / Cloud Rap / Melodic Trap: conversational verse can open into a more expressive, emotionally resonant melodic refrain.
- Melodic Rap / Hip-Hop / R&B: preserve the natural rap voice in verses and make the melodic chorus contrast clear without losing the narrator's identity.
- Turkish Pop and other Pop profiles: keep the hook accessible and memorable while avoiding generic slogans and predictable stock phrases.
- Arabesk / Arabesk Rap: allow emotional intensity, but ground it in a specific human conflict rather than stacks of pain/fate/tears/darkness clichés.

This layer does not apply to Modern Trap/Drill, Boom Bap, Organic Afro House or unrelated traditional profiles. Their existing Stage307 genre writing lenses remain authoritative. Organic Afro House keeps its compact groove-led motif approach rather than receiving a pop-chorus template.

## 3. Product and architecture boundaries

- Existing single lyrics-generation request only; no additional Gemini/API call or planner.
- Existing Styles + Lyrics output contract unchanged.
- Primary Music DNA remains authoritative; secondary/fusion tags do not replace it.
- Stage302/303 story memory, 28 content languages, language-specific naturalness and existing lexical support remain intact.
- No forced rhyme, fixed meter, mandatory metaphor, chorus length, or verse/chorus plot template.
- No score gate, generation block, automatic full-song rewrite, or change to user-controlled selected-section editing.
- No changes to Suno Styles, BPM, groove, instruments, arrangement, energy or vocal roles.
- Android application ID remains `com.songdna.studio`.
- Render configuration and deployment remain unchanged.

## 4. Validation

Focused tests verify conditional genre routing, the editorial priorities, placement before prosody, preservation of Stage307 behavior for non-melodic profiles, and byte-identical runtime mirrors. CI/APK success proves packaging and code contracts only. Song quality must still be assessed with new generations, matched briefs and independent editorial scoring; text-only review cannot validate sung melody or audio performance.
