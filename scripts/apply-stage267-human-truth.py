#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1])
targets=[root/"app.js",root/"www/app.js",root/"android-wrapper/app/src/main/assets/app.js",root/"android-wrapper/app/src/main/assets/www/app.js",root/"android-wrapper/app/src/main/assets-runtime/www/app.js"]

def insert_before(src,name,addition):
    pos=src.find("function "+name+"(")
    if pos<0: raise SystemExit("Missing insertion point "+name)
    return src[:pos]+addition+"\n"+src[pos:]

arch="""function buildStage267HumanTruthArchitecture(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const authority=automaticStoryMode
 ? 'Treat the selected topic as a doorway, not a ready-made story. Find a human stake, relationship, tension, desire or observation; do not force a profession, location, prop or plot.'
 : 'The user premise, facts, relationships, events, point of view, language, requested form and exclusions are authoritative.';
 return [
 'STAGE267 HUMAN TRUTH: privately identify the particular human truth beneath the topic, from the speaker point of view.',
 'Read the brief, primary Music DNA, tempo/groove, mood, vocal arrangement and selected language. '+authority,
 'CHARACTER: reveal a person through a motivated action, remembered exchange, habit, contradiction, choice, private reference or relationship detail. Specificity must reveal a person, not decorate a setting; a job label is not a character.',
 'SECTION ARC: give each section a different purpose. Later sections reveal, deepen, complicate or reframe; non-narrative forms progress through perspective, contrast, intimacy, energy or understanding without forced plot, twist, moral or resolution.',
 'NATURAL MEANING: compose clear idiomatic '+language+' before shaping it into song. Preserve facts, meaning and point of view; never break grammar or semantic logic for rhyme, meter or decorative metaphor.',
 'DISTINCTIVE HOOK: make the chorus carry this song own emotional truth in a memorable, natural phrase, not a generic topic slogan. It should stand alone and belong to this speaker.',
 'IMAGE DISCIPLINE: use a coherent image-world. Keep only images that reveal character or sharpen meaning; remove stock scenery, mixed metaphors, clichés, decorative objects and repeated symbols.',
 'MUSIC DNA: preserve the selected primary DNA, groove, vocal roles and requested form. Genre must not force unrelated story content.',
 'Perform privately in the existing single lyrics request. Do not output planning notes or analysis.'
 ].join('\\n');
}"""
writer="""function buildStage267HumanTruthWriterProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
 'STAGE267 SELECTIVE EDITOR',
 'Human truth: privately state the particular emotional truth in one clear sentence, beyond the topic label.',
 'Character: use motivated behaviour, speech, memory, contradiction or choice; do not reduce people to occupations or symbols.',
 'Progression: each section must add meaning or change perspective. Do not repeat one emotion in synonyms. Do not force plot into portraits, vignettes, dance songs or observations.',
 'Natural-language test: every line must have clear meaning and idiomatic '+language+'. Silently paraphrase it; repair unclear meaning, broken syntax, invented collocations or rhyme-driven wording.',
 'Meaning before sound: preserve thought, event, relationship and speaker while shaping rhythm, stress, breath and singability. Rhyme is optional.',
 'Hook test: chorus must stand alone, communicate a distinctive emotional truth and contain a memorable phrase belonging to this song. Reject slogans and generic summaries.',
 'Image test: keep only images that clarify, intensify or reveal. Remove mixed metaphors, stock scenery, clichés and repeated decorative symbols.',
 'Selective repair: remove filler and repair the smallest weak passage; preserve strong lines and do not rewrite the whole song.',
 'Musical fit: honour primary Music DNA, BPM/groove, vocal roles and natural word stress. Text alone does not validate audio performance.',
 'NO EXTRA PLANNER REQUEST: do not add a separate story-planner/API call or an additional upfront planning request. Preserve existing validation, retry and audit behaviour; no score gate or automatic full-song rewrite.',
 'OUTPUT: preserve Styles + Lyrics contract and Suno formatting. Return complete song only; no analysis, scores, outline or third output.'
 ].join('\\n');
}"""
directive="""function buildStage267HumanTruthDirective(c,automaticStoryMode){
 return [
  buildStage267HumanTruthArchitecture(c,automaticStoryMode),
  buildStage267HumanTruthWriterProtocol(c,automaticStoryMode)
 ].join('\\n');
}"""

for p in targets:
    if not p.is_file(): raise SystemExit("Missing runtime mirror "+str(p))
    src=p.read_text(encoding="utf-8")
    if "function buildStage266HumanLanguageFirstArchitecture(" not in src or "function buildStage266HumanLanguageFirstWriterProtocol(" not in src:
        raise SystemExit("Stage266 baseline writer functions are missing: "+str(p))
    if "function buildStage267HumanTruthArchitecture(" in src:
        raise SystemExit("Stage267 functions already present: "+str(p))
    addition=arch+"\n"+writer+"\n"+directive
    src=insert_before(src,"buildStage257CreativeWriterDirective",addition)
    src=src.replace("buildStage257CreativeWriterDirective(currentContext,true)","buildStage267HumanTruthDirective(currentContext,true)")
    src=src.replace("buildStage257CreativeWriterDirective(currentContext,false)","buildStage267HumanTruthDirective(currentContext,false)")
    if "buildStage266HumanLanguageFirstArchitecture(c,automaticStoryMode)" not in src or "buildStage266HumanLanguageFirstWriterProtocol(c,automaticStoryMode)" not in src:
        raise SystemExit("Stage266 legacy regression contract was lost: "+str(p))
    if "buildStage267HumanTruthDirective(currentContext,true)" not in src or "buildStage267HumanTruthDirective(currentContext,false)" not in src:
        raise SystemExit("Stage267 route was not activated: "+str(p))
    p.write_text(src,encoding="utf-8")

# Keep the visible app identity in sync with the Android package metadata.
html_targets=[root/"index.html",root/"www/index.html",root/"android-wrapper/app/src/main/assets/index.html",root/"android-wrapper/app/src/main/assets/www/index.html",root/"android-wrapper/app/src/main/assets-runtime/www/index.html"]
for p in html_targets:
    if not p.is_file(): raise SystemExit("Missing HTML runtime mirror "+str(p))
    html=p.read_text(encoding="utf-8")
    replacements=[
        ("MelodiDNA 8.5.7 · Stage263", "MelodiDNA 8.5.11 · Stage267"),
        ("8.5.7 · Stage263 · Build 106", "8.5.11 · Stage267 · Build 110"),
    ]
    for old,new in replacements:
        if old not in html: raise SystemExit("Missing expected old app identity "+old+" in "+str(p))
        html=html.replace(old,new)
    p.write_text(html,encoding="utf-8")
