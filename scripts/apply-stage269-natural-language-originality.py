#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1])
apps=[
 root/'app.js',root/'www/app.js',
 root/'android-wrapper/app/src/main/assets/app.js',
 root/'android-wrapper/app/src/main/assets/www/app.js',
 root/'android-wrapper/app/src/main/assets-runtime/www/app.js'
]
htmls=[
 root/'index.html',root/'www/index.html',
 root/'android-wrapper/app/src/main/assets/index.html',
 root/'android-wrapper/app/src/main/assets/www/index.html',
 root/'android-wrapper/app/src/main/assets-runtime/www/index.html'
]
protocol="""function buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
 'STAGE269 PRECISION WRITING PASS — apply silently inside this one existing lyrics generation request; do not output analysis, checklist or scores.',
 'PLAIN-MEANING TEST: before finalizing each line, know exactly what it says in ordinary '+language+'. Keep its subject, action, object, time and emotional implication understandable. If the meaning cannot be paraphrased clearly, repair the line.',
 'IDIOM TEST: use idiomatic grammar, collocations, word order and everyday usage in '+language+'. Do not invent a phrase, bend syntax or choose a strange word merely to complete a rhyme. Poetic language is welcome only when the meaning remains intentional and clear.',
 'HUMAN VOICE TEST: the line must sound like something this particular speaker could think, say or sing. Avoid generic motivational statements, abstract declarations and polished-but-empty phrases.',
 'SCENE CAUSALITY: concrete details must be motivated by the speaker and situation. A detail should reveal character, establish necessary context, affect a choice or change the emotional meaning. Never add random props, occupations, locations or incidents just to appear specific.',
 'SECTION DELTA: compare the function of each section. Verse 2 must add a meaningful fact, action, consequence, memory or perspective when the form supports it; otherwise deepen the emotional understanding without repeating Verse 1. Bridge must create a genuine confession, confrontation, decision, reframe or deliberate musical contrast. Do not force a plot into a vignette or dance track.',
 'IMAGE ORIGINALITY: do not reach automatically for familiar emotional imagery (light/dark, shadow, wound, broken pieces, walls, road, storm, winter/spring, silence). These are not banned; use them only when earned by this song’s actual situation. Prefer one coherent image-world over mixed decorative metaphors. Do not replace clichés with bizarre unrelated objects.',
 'HOOK SPECIFICITY: test whether the chorus could be transferred unchanged to many unrelated songs. If yes, it is too generic. Keep the hook tied to this speaker’s particular truth, natural to pronounce, memorable and compatible with the selected groove. Do not turn it into a slogan or a summary.',
 'PROSODY: preserve natural word stress, breathable phrase length and manageable syllable density for the selected BPM, groove and vocal role. Do not sacrifice meaning to fit a bar; reshape the phrase naturally.',
 'ONE SILENT REVISION: review the complete draft once for broken meaning, unnatural phrasing, repeated section function, unsupported details, contradictory facts, generic hook and forced rhyme. Repair only the smallest weak line or passage; preserve strong original lines.',
 'GUARDRAILS: honour the user’s brief, language, point of view, characters, events, exclusions, primary Music DNA, vocal roles and requested form. Secondary layers never replace the primary DNA. No separate planner/API call, no score gate, no automatic full-song rewrite and no third output. Return only the requested Styles + Lyrics.'
 ].join('\\n');
}"""
for p in apps:
 if not p.is_file(): raise SystemExit('Missing runtime app mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 if 'function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode)' not in s:
  raise SystemExit('Stage268 architecture missing: '+str(p))
 if 'function buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode)' in s:
  raise SystemExit('Stage269 protocol already exists: '+str(p))
 marker='function buildStage268HumanTruthSceneArchitecture(c,automaticStoryMode){'
 s=s.replace(marker,protocol+'\\n'+marker,1)
 for mode in ('true','false'):
  old=f"buildStage268HumanTruthSceneArchitecture(currentContext,{mode})+'\\n\\n'+buildStage268SelectiveEditorialStandard(currentContext,{mode})"
  new=old+f"+'\\n\\n'+buildStage269NaturalLanguageOriginalityProtocol(currentContext,{mode})"
  if s.count(old)!=1: raise SystemExit('Expected exactly one Stage268 route for '+mode+' in '+str(p))
  s=s.replace(old,new,1)
 p.write_text(s,encoding='utf-8')
for p in htmls:
 if not p.is_file(): raise SystemExit('Missing runtime HTML mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 for old,new in [
  ('MelodiDNA 8.5.12 · Stage268','MelodiDNA 8.5.13 · Stage269'),
  ('8.5.12 · Stage268 · Build 111','8.5.13 · Stage269 · Build 112')
 ]:
  if old not in s: raise SystemExit('Missing expected identity '+old+' in '+str(p))
  s=s.replace(old,new)
 p.write_text(s,encoding='utf-8')
# Keep the earlier stage tests as compatibility tests while asserting the newest visible identity.
for rel in ['tests/test-stage268-human-truth-scene.js','tests/test-stage267-human-truth.js']:
 p=root/rel
 if not p.is_file(): raise SystemExit('Missing compatibility test: '+str(p))
 s=p.read_text(encoding='utf-8')
 s=s.replace('MelodiDNA 8.5.12 · Stage268','MelodiDNA 8.5.13 · Stage269')
 s=s.replace('8.5.12 · Stage268 · Build 111','8.5.13 · Stage269 · Build 112')
 p.write_text(s,encoding='utf-8')
