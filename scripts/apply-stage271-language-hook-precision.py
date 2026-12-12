#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1])
apps=[root/'app.js',root/'www/app.js',root/'android-wrapper/app/src/main/assets/app.js',root/'android-wrapper/app/src/main/assets/www/app.js',root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls=[root/'index.html',root/'www/index.html',root/'android-wrapper/app/src/main/assets/index.html',root/'android-wrapper/app/src/main/assets/www/index.html',root/'android-wrapper/app/src/main/assets-runtime/www/index.html']
protocol="""function buildStage271LanguageHookPrecisionProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
  'STAGE271 — LANGUAGE AND HOOK PRECISION: Apply this as a small refinement inside the existing lyrics request. It supplements Stage270; it is not a new generator, rewrite pass or scoring gate. Do not expose analysis.',
  'NATIVE-USE TEST: Judge every phrase by how a fluent speaker of '+language+' would naturally say it in the intended register. Grammatical possibility is not enough: reject invented or malformed word forms, accidental word blends, strained suffixes, obscure synonyms used only for rhyme, and poetic inversions that obscure the thought. Do not coin a word merely because it fits the meter. If a phrase sounds unnatural aloud, replace it with a simpler, idiomatic sentence.',
  'SAY-IT-PLAINLY TEST: Silently paraphrase each questionable line as ordinary speech in '+language+'. If the plain meaning is unclear, contradictory, or different from the intended story, rebuild the line before polishing sound. Preserve natural word order, case/agreement, collocations, tense and the speaker’s actual intent. Do not apply Turkish-specific grammar assumptions to other languages.',
  'NO DECORATIVE FILLER: Do not use abstract nouns, vague symbols, pseudo-poetic phrases or ornamental images to make a line appear profound. Every image must reveal a real feeling, choice, relationship, memory or consequence. Avoid stacking familiar symbols or replacing a cliché with an equally arbitrary unusual phrase. Prefer one precise human observation.',
  'DETAIL AUTHENTICITY: When a song concerns a craft, place, relationship or life experience, use only details that belong naturally to that world and help the listener understand it. Do not reduce a person to an occupation, list tools or tasks, or invent technical detail for apparent realism. One specific, motivated detail is stronger than a catalogue.',
  'VERSE-TO-VERSE ADVANCEMENT: Check Verse 2 against Verse 1. It should contribute at least one genuinely new fact, action, consequence, memory or changed understanding when the form is narrative. Do not paraphrase the same scene or repeat the same emotional conclusion. For a dance, chant, vignette or deliberately cyclical form, preserve the form and develop energy, perspective or emotional shading instead of forcing a plot.',
  'HOOK DISTINCTIVENESS: The chorus needs one central phrase that is immediately understandable, natural to speak, memorable and particular to this song. Reject generic motivational slogans, interchangeable declarations and lines that merely explain the theme. Supporting lines must deepen or answer the anchor, not compete with it. The title should sound like a credible song title and arise naturally from the song’s identity.',
  'FINAL MICRO-EDIT: Make one silent, selective pass over the weakest phrases only. Repair unnatural wording, unclear meaning, filler, repeated information and diluted hook lines. Preserve strong original lines and the user’s story. Do not rewrite the whole song to satisfy a checklist.',
  'NON-NEGOTIABLE GUARDRAILS: Preserve the user brief, selected language, characters, events, narrator, point of view, requested form, exclusions, primary Music DNA, BPM/groove and vocal roles. Secondary techniques remain layers. Keep the existing single /api/lyrics request, validation/retry/audit flow, Styles + Lyrics outputs and Android identity. No extra planner/API, no score gate, no automatic full-song rewrite and no third output.'
 ].join('\\n');
}"""
for p in apps:
 if not p.is_file(): raise SystemExit('Missing runtime app mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 marker='function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode){'
 if marker not in s: raise SystemExit('Stage270 protocol missing: '+str(p))
 if 'function buildStage271LanguageHookPrecisionProtocol(c,automaticStoryMode)' in s: raise SystemExit('Stage271 already applied: '+str(p))
 s=s.replace(marker,protocol+'\\n'+marker,1)
 for mode in ('true','false'):
  needle=f"buildStage270NaturalSongwritingCraftProtocol(currentContext,{mode})"
  if s.count(needle)!=1: raise SystemExit('Expected exactly one Stage270 route for '+mode+' in '+str(p))
  s=s.replace(needle,needle+f"+'\\n\\n'+buildStage271LanguageHookPrecisionProtocol(currentContext,{mode})",1)
 p.write_text(s,encoding='utf-8')
for p in htmls:
 if not p.is_file(): raise SystemExit('Missing runtime HTML mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 for old,new in [('MelodiDNA 8.5.14 · Stage270','MelodiDNA 8.5.15 · Stage271'),('8.5.14 · Stage270 · Build 114','8.5.15 · Stage271 · Build 115')]:
  if old not in s: raise SystemExit('Missing identity '+old+' in '+str(p))
  s=s.replace(old,new)
 p.write_text(s,encoding='utf-8')
for rel in ['tests/test-stage269a-semantic-integrity.js','tests/test-stage269-natural-language-originality.js','tests/test-stage268-human-truth-scene.js','tests/test-stage267-human-truth.js','tests/test-stage270-natural-songwriting-craft.js']:
 p=root/rel
 if not p.is_file(): raise SystemExit('Missing compatibility test: '+str(p))
 s=p.read_text(encoding='utf-8')
 s=s.replace('MelodiDNA 8.5.14 · Stage270','MelodiDNA 8.5.15 · Stage271')
 s=s.replace('8.5.14 · Stage270 · Build 114','8.5.15 · Stage271 · Build 115')
 s=s.replace("versionCode\\s*=\\s*114","versionCode\\s*=\\s*115")
 s=s.replace('versionName\\s*=\\s*"8\\.5\\.14"','versionName\\s*=\\s*"8\\.5\\.15"')
 p.write_text(s,encoding='utf-8')
