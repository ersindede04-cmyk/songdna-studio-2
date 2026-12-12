#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1])
apps=[root/'app.js',root/'www/app.js',root/'android-wrapper/app/src/main/assets/app.js',root/'android-wrapper/app/src/main/assets/www/app.js',root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls=[root/'index.html',root/'www/index.html',root/'android-wrapper/app/src/main/assets/index.html',root/'android-wrapper/app/src/main/assets/www/index.html',root/'android-wrapper/app/src/main/assets-runtime/www/index.html']
protocol="""function buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
 'STAGE269 A — SEMANTIC INTEGRITY AND SONG IDENTITY: silently apply this refinement within the existing lyrics request. It supplements Stage269; it does not replace its writing method.',
 'THOUGHT-TO-LINE INTEGRITY: every line must express a complete, intelligible thought or an intentional fragment. Preserve who acts, what happens, to whom, when and why. Pronouns and references must point to a clear person or thing; metaphors must not reverse the literal meaning or create accidental contradictions in '+language+'.',
 'SPEAKER CONTINUITY: keep narrator, addressee, relationship, tense and point of view stable unless a deliberate, clearly signalled change serves the song. If another voice enters, make its identity and reason understandable from the lyric or vocal labels.',
 'DETAIL WITH PURPOSE: do not create realism by listing objects, foods, jobs, tools, weather or daily tasks. Choose fewer details with stronger emotional or narrative function. A detail earns its place by revealing a person, changing what happens, or making the central feeling newly understandable.',
 'REPETITION WITH DEVELOPMENT: repeated words and chorus returns are welcome when they build rhythm, recognition or emotional force. Remove repetition that merely restates the same information. Each new section should add a distinct layer; do not add a plot event where the chosen song form does not need one.',
 'HOOK MEMORY: give the chorus one clear verbal or melodic-ready anchor phrase that is easy to understand on first hearing and belongs to this song. Keep supporting lines concise enough to let that anchor breathe; do not pad the chorus with explanations or multiple competing slogans.',
 'IMAGE AND LOGIC COHERENCE: keep metaphors within a compatible image-world and make their relationship understandable. Prefer a plain, emotionally exact line over an ornate line whose meaning is uncertain. Do not ban ordinary imagery or replace familiar images with random novelty.',
 'FINAL PRIORITY ORDER: factual and semantic correctness → idiomatic language → believable speaker and emotional truth → section purpose and song identity → vocal flow and groove → optional rhyme. If two goals conflict, protect the earlier one.',
 'SMALLEST-CHANGE REVIEW: silently inspect the full draft once for ambiguous references, accidental contradictions, unclear metaphors, filler lists, redundant lines and a diluted chorus anchor. Repair only what is necessary; retain distinctive, already-working lines. Do not expose the review.',
 'PRESERVE ALL GUARDRAILS: user brief, selected language, story facts, characters, POV, exclusions, primary Music DNA, BPM/groove, vocal roles, Suno Styles + Lyrics output, current single lyrics endpoint and existing retry/audit behaviour. No extra API call, planner, score gate, automatic full-song rewrite or third output.'
 ].join('\\n');
}"""
for p in apps:
 if not p.is_file(): raise SystemExit('Missing runtime app mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 marker='function buildStage269NaturalLanguageOriginalityProtocol(c,automaticStoryMode){'
 if marker not in s: raise SystemExit('Stage269 base protocol missing: '+str(p))
 if 'function buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode)' in s: raise SystemExit('Stage269 A already applied: '+str(p))
 s=s.replace(marker,protocol+'\n'+marker,1)
 for mode in ('true','false'):
  needle=f"buildStage269NaturalLanguageOriginalityProtocol(currentContext,{mode})"
  if s.count(needle)!=1: raise SystemExit('Expected one Stage269 route for '+mode+' in '+str(p))
  s=s.replace(needle,needle+f"+'\\n\\n'+buildStage269ASemanticIntegrityProtocol(currentContext,{mode})",1)
 p.write_text(s,encoding='utf-8')
for p in htmls:
 if not p.is_file(): raise SystemExit('Missing runtime HTML mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 for old,new in [('MelodiDNA 8.5.13 · Stage269','MelodiDNA 8.5.13 · Stage269 A'),('8.5.13 · Stage269 · Build 112','8.5.13 · Stage269 A · Build 113')]:
  if old not in s: raise SystemExit('Missing identity '+old+' in '+str(p))
  s=s.replace(old,new)
 p.write_text(s,encoding='utf-8')
for rel in ['tests/test-stage267-human-truth.js','tests/test-stage268-human-truth-scene.js','tests/test-stage269-natural-language-originality.js']:
 p=root/rel
 if not p.is_file(): raise SystemExit('Missing compatibility test: '+str(p))
 s=p.read_text(encoding='utf-8')
 s=s.replace('MelodiDNA 8.5.13 · Stage269','MelodiDNA 8.5.13 · Stage269 A')
 s=s.replace('8.5.13 · Stage269 · Build 112','8.5.13 · Stage269 A · Build 113')
 p.write_text(s,encoding='utf-8')
