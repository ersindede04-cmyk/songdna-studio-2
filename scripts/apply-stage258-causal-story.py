#!/usr/bin/env python3
"""Stage258: add causal human-story design to the existing single Gemini lyric call."""
from pathlib import Path
import hashlib, sys

root = Path(sys.argv[1]).resolve()
apps = [
    root / "app.js",
    root / "www/app.js",
    root / "android-wrapper/app/src/main/assets/app.js",
    root / "android-wrapper/app/src/main/assets/www/app.js",
    root / "android-wrapper/app/src/main/assets-runtime/www/app.js",
]
if any(not p.is_file() for p in apps):
    raise SystemExit("Stage258: one or more app.js runtime mirrors are missing.")

helper = r'''function buildStage258NarrativeArchitecture(c,automaticStoryMode){
 const seed=c.autoStorySeed||{};
 const territory=String(seed.theme||seed.category||c.topic||'');
 const language=String(c.language||'the selected language');
 const authority=automaticStoryMode
  ? 'AUTOMATIC STORY: The category is only a broad territory. It is not a plot, scene, object, profession or list of required ingredients. Keep the selected romance/non-romance distinction, but invent the actual human situation yourself.'
  : 'USER STORY: The user’s brief and explicit facts outrank every creative suggestion. Preserve the people, relationships, events, point of view, emotional intent and requested outcome. Do not replace the user’s story with a more dramatic one.';
 return [
  'STAGE258 — CAUSAL HUMAN-STORY DESIGN (REQUIRED BEFORE LYRIC DRAFTING)',
  authority,
  'CREATIVE TERRITORY: '+(territory||'Use the user’s actual request as the territory')+'. Write natively in '+language+'.',
  'Do not begin by decorating a theme with poetic images. Begin by finding the human contradiction that makes this particular story worth hearing: two legitimate needs that cannot both be satisfied, a belief challenged by an event, a promise whose cost has changed, a truth one person knows and another does not, a choice that cannot be postponed, or another specific human pressure. Do not force any of these examples; discover the one that genuinely belongs to the story.',
  'PRIVATE STORY BLUEPRINT — decide this before writing, but NEVER print the blueprint or explain your reasoning: (a) who is at the centre and what do they want now; (b) what specific event, encounter, decision or discovery makes the situation move; (c) why does it matter to these particular people; (d) what does each person do in response; (e) what changes in knowledge, trust, relationship, choice or self-understanding by the end. Keep this compact and causal. A small, quiet event is enough if it changes something real.',
  'THE CAUSALITY TEST: the song must contain at least one concrete event, consequential action, revealing exchange or meaningful decision. A room full of objects, a mood, a weather image, a sequence of metaphors or repeated statements of sadness is not a story. The event must arise from the characters’ situation; the characters’ responses must follow from their motives; the ending must grow from those responses. Do not add a secret, betrayal, death, accident, twist or reconciliation merely to manufacture plot.',
  'CHARACTER AGENCY: do not describe people only as sad, silent, tired, angry or in love. Give the central person a specific want, hesitation, mistaken belief, responsibility or choice. If another person matters, give them a distinct motive and a response that changes the scene. In a duet or alternating vocal, the second voice must contribute new knowledge, a different interpretation, a decision, an objection or an emotional consequence — not paraphrase the first voice.',
  'CHOOSE THE RIGHT STORY SCALE: do not force every song into a three-act plot or a dramatic twist. It may be one decisive encounter, one remembered incident, a chain of linked events, a confession, an aftermath, a parallel pair of choices or a gradual recognition. Whatever the scale, there must be a discernible movement from the opening condition to a changed final condition. If the song is deliberately unresolved, make the unresolved choice or cost precise.',
  'SECTION FUNCTION, NOT SECTION CHECKLIST: let the first verse establish the particular situation and point of view; let the pre-chorus create a real turn or pressure when the form needs it; let the chorus express the story’s own irreducible emotional truth; let the next verse add an event, response or information that was not already known; let the bridge alter the listener’s understanding or sharpen the decision when useful; let the ending leave a meaningful consequence. Adapt this to the actual song form. Never repeat the same information in new words just to fill sections.',
  'THE CHORUS OWNERSHIP TEST: the central hook must belong to this story. It should express the character’s specific truth, contradiction, promise, loss, decision or recognition. Reject lines that could be pasted unchanged into dozens of unrelated love, friendship or sadness songs. Memorable wording is welcome, but specificity comes before slogan.',
  'DETAIL SELECTION: use only details that reveal a person, carry evidence of the event, trigger a memory, expose a contradiction or change the emotional meaning. Do not add a book, note, cup, radio, shop, flower, street, weather or household object merely to make the lyric look realistic or poetic. Do not ban ordinary life or nature; make each chosen detail earn its place. One consequential detail is stronger than an inventory.',
  'STRUCTURAL ORIGINALITY: do not treat novelty as changing nouns, locations or props. Make the central human contradiction, relationship dynamic, initiating event, causal sequence, narrator’s stance and final change specific to this song. Do not reuse a familiar default arc simply because the topic is love, friendship, family or separation. If recent-story memory is explicitly present in the supplied context, compare the underlying event pattern and emotional movement against it; vary the story’s structure, not just its surface imagery. Never invent a memory comparison when no prior story context is available.',
  'LANGUAGE AND MUSIC SEPARATION: lyric language must not contain production instructions, BPM, 808, hi-hat, mix or arrangement notes unless the user explicitly wants those words as part of the story. Music DNA controls groove, phrasing, vocal delivery and arrangement only. Preserve the primary genre, language and all explicit musical selections.',
  'FINAL STORY AUDIT BEFORE RETURN: can a listener answer what happened, why it mattered, what the people did, and what is different at the end? If not, repair the story before polishing rhyme. Then remove generic metaphors, false proverbs, forced rhymes, translated syntax, redundant lines and decorative details. Keep artistic ambiguity in the emotion, not confusion about basic events.',
  'OUTPUT: retain the current two-part product contract and exact existing response format. Return the title and complete lyrics only. Do not expose the private blueprint, audit, score, explanation, alternative version or a third output.'
 ].join('\n');
}'''

for p in apps:
    text = p.read_text(encoding="utf-8")
    if "function buildStage257CreativeWriterDirective(c,automaticStoryMode){" not in text:
        raise SystemExit("Stage257 creative-writer function missing: " + str(p))
    if "function buildStage258NarrativeArchitecture(c,automaticStoryMode){" not in text:
        text = text.replace(
            "function buildStage257CreativeWriterDirective(c,automaticStoryMode){",
            helper + "\n\nfunction buildStage257CreativeWriterDirective(c,automaticStoryMode){",
            1,
        )
    marker = "return [\n  'STAGE257 — HUMAN SONGWRITER, STORY AUTHOR AND LITERARY EDITOR (FINAL CREATIVE PRIORITY)',"
    replacement = "return [\n  buildStage258NarrativeArchitecture(c,automaticStoryMode),\n  'STAGE257 — HUMAN SONGWRITER, STORY AUTHOR AND LITERARY EDITOR (FINAL CREATIVE PRIORITY)',"
    if marker in text:
        text = text.replace(marker, replacement, 1)
    elif replacement not in text:
        raise SystemExit("Could not connect Stage258 architecture to the live prompt: " + str(p))

    # Stage257 accidentally escaped prompt separators twice, yielding literal backslash-n text.
    # Correct only the known creative-directive join and the two prompt separators.
    text = text.replace(r"].join('\\\\n');", r"].join('\n');", 1)
    text = text.replace(r"].join('\\n');", r"].join('\n');", 1)
    text = text.replace(
        r"makeLyricsPrompt(currentContext)+'\\n\\n'+buildStage257CreativeWriterDirective",
        r"makeLyricsPrompt(currentContext)+'\n\n'+buildStage257CreativeWriterDirective",
    )
    if "function buildStage258NarrativeArchitecture(c,automaticStoryMode){" not in text:
        raise SystemExit("Stage258 helper was not inserted: " + str(p))
    if "buildStage258NarrativeArchitecture(c,automaticStoryMode)" not in text:
        raise SystemExit("Stage258 architecture is not called: " + str(p))
    p.write_text(text, encoding="utf-8")

digests = {hashlib.sha256(p.read_bytes()).hexdigest() for p in apps}
if len(digests) != 1:
    raise SystemExit("Stage258 app.js runtime mirrors are not byte-identical.")
print("PASS Stage258 causal story architecture integrated into all five app.js runtime copies.")
