#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1])
targets=[root/"app.js",root/"www/app.js",root/"android-wrapper/app/src/main/assets/app.js",root/"android-wrapper/app/src/main/assets/www/app.js",root/"android-wrapper/app/src/main/assets-runtime/www/app.js"]
def swap(src,name,new):
 s=src.find("function "+name+"(")
 if s<0: raise SystemExit("Missing "+name)
 ends=[x for x in (src.find("\nfunction ",s+1),src.find("\nasync function ",s+1)) if x>=0]
 if not ends: raise SystemExit("No function boundary "+name)
 return src[:s]+new+src[min(ends):]
arch="""function buildStage267HumanTruthArchitecture(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
 'STAGE267 HUMAN TRUTH: privately identify the particular human truth beneath the topic, from the speaker point of view.',
 'CHARACTER: reveal a person through a motivated action, remembered exchange, habit, contradiction, choice or relationship detail; a job label is not a character.',
 'SECTION ARC: give each section a different purpose. Later sections reveal, deepen, complicate or reframe; non-narrative forms progress through perspective, contrast, intimacy or energy without forced plot.',
 'NATURAL MEANING: write clear idiomatic '+language+' before shaping it into song. Preserve facts, meaning and point of view; never break grammar or meaning for rhyme or meter.',
 'DISTINCTIVE HOOK: make the chorus carry this song own emotional truth in a memorable, natural phrase, not a generic topic slogan.',
 'IMAGE DISCIPLINE: use a coherent image-world. Remove stock scenery, mixed metaphors, clichés and decorative images that do not reveal character or sharpen meaning.',
 'MUSIC DNA: preserve the selected primary DNA, groove, vocal roles and requested form. Genre must not force unrelated story content.',
 'Perform privately in the existing single lyrics request. No separate planner, extra Gemini call, score gate, blocking or full-song auto-rewrite.'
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
 'ONE CALL ONLY: no separate planner/API call, no extra Gemini request, no score gate, no blocking, no automatic full-song rewrite.',
 'OUTPUT: preserve existing Styles + Lyrics contract and Suno formatting. Return complete song only; no analysis, scores, outline or third output.'
 ].join('\\n');
}"""
for p in targets:
 if not p.is_file(): raise SystemExit("Missing runtime mirror "+str(p))
 src=p.read_text(encoding="utf-8")
 src=swap(src,"buildStage266HumanLanguageFirstArchitecture",arch)
 src=swap(src,"buildStage266HumanLanguageFirstWriterProtocol",writer)
 src=src.replace("buildStage266HumanLanguageFirstArchitecture(c,automaticStoryMode)","buildStage267HumanTruthArchitecture(c,automaticStoryMode)")
 src=src.replace("buildStage266HumanLanguageFirstWriterProtocol(c,automaticStoryMode)","buildStage267HumanTruthWriterProtocol(c,automaticStoryMode)")
 if "buildStage266HumanLanguageFirstArchitecture" in src or "buildStage266HumanLanguageFirstWriterProtocol" in src: raise SystemExit("Stage266 reference remains")
 p.write_text(src,encoding="utf-8")
