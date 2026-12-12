#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1])
apps=[root/'app.js',root/'www/app.js',root/'android-wrapper/app/src/main/assets/app.js',root/'android-wrapper/app/src/main/assets/www/app.js',root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls=[root/'index.html',root/'www/index.html',root/'android-wrapper/app/src/main/assets/index.html',root/'android-wrapper/app/src/main/assets/www/index.html',root/'android-wrapper/app/src/main/assets-runtime/www/index.html']
protocol="""function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
  'STAGE270 — NATURAL SONGWRITING CRAFT: This is a precision layer added to Stage269 and Stage269 A inside the existing lyrics request. Apply it silently; do not output analysis, plans, scores or checklists.',
  'NATIVE SENTENCE BEFORE LYRIC: For every proposed line, silently identify its plain meaning in natural '+language+'. Check the subject, verb, object/complement, reference, tense, case/agreement and cause. The line must have a defensible meaning when paraphrased plainly. If not, rebuild it in ordinary idiomatic language before adding poetic shape.',
  'COLLOCATION AND GRAMMAR: Use words that naturally belong together in '+language+'. Reject malformed phrases, wrong suffixes/cases, accidental word blends, unnatural inversions, missing semantic links and words chosen only for rhyme. Do not assume that a grammatically possible sequence is idiomatic. Prefer a simpler true sentence over a decorative but unclear one.',
  'MEANING-TO-SOUND ORDER: Decide what the speaker means first; then shape the sentence for melody, rhythm, stress and breath. Rhyme is optional and last. Never distort who did what, to whom, why or with what consequence to complete a rhyme or syllable pattern.',
  'CAUSE AND REFERENCE TRACE: Keep a private continuity trace for people, relationships, objects, time, place and actions. Every pronoun and demonstrative must have a clear referent. A new object, image, person or event must be motivated by the song rather than inserted to fill a line. Remove accidental contradictions and unexplained scene jumps.',
  'SECTION PROGRESSION: Compare what each section contributes. Verse 1 establishes the relevant person, situation or emotional observation. Pre-Chorus creates a real lift, question, pressure or transition when present. Verse 2 must add a new fact, action, consequence, memory or changed understanding; if the song is a vignette or dance form, deepen its perspective rather than inventing a plot. The Bridge must perform a distinct function — confession, confrontation, decision, changed perspective, emotional release or deliberate musical contrast — and must not merely repeat the chorus in different words.',
  'CHORUS ANCHOR: Choose one central phrase that is natural to say, immediately understandable, memorable and specific to this song. Build the chorus around that anchor. Remove explanatory lines, competing slogans and repeated statements that weaken it. Test the chorus alone: it should communicate the song’s emotional identity without requiring the verses to rescue its meaning.',
  'TITLE AND IDENTITY: The title must sound like a plausible, memorable song title and arise from the lyric’s actual central idea or distinctive phrase. Avoid arbitrary labels, childish novelty, generic topic names and phrases that misrepresent the song. Do not force a title phrase into the lyrics if it sounds unnatural.',
  'VOICE AND DUET LOGIC: Keep the narrator and addressee clear. If multiple lead voices are selected, give each a meaningful and consistent narrative role — response, counter-perspective, shared memory or emotional exchange. Do not switch speaker or gendered perspective accidentally. Preserve the requested vocal arrangement.',
  'SINGABLE LANGUAGE: Fit phrase length, syllable density, natural lexical stress, breath and vowel/consonant flow to the selected BPM, groove and vocal role. Avoid tongue-twisting clusters and prose-length lines. Do not impose fixed syllable counts across languages or genres; natural pronunciation and musical intent take priority.',
  'IMAGE DISCIPLINE: Use metaphor only when it clarifies, intensifies or makes the emotion memorable. Keep images in a coherent world. Do not stack unrelated metaphors or replace a familiar cliché with bizarre novelty. Ordinary images remain allowed when genuinely earned by the story.',
  'ONE SILENT EDITORIAL PASS: Before returning the song, inspect every line for plain meaning, idiomatic language, motivated detail, continuity, section purpose, hook strength, title fit and singability. Repair the smallest weak phrase or passage, preserve distinctive strong lines, and do not rewrite the whole song merely to demonstrate editing.',
  'HARD GUARDRAILS: Follow the user brief, selected language, topic, characters, events, point of view, exclusions, requested form, primary Music DNA, BPM/groove and vocal roles. Secondary musical layers must never replace the primary genre. Preserve Styles + Lyrics only, the existing lyrics endpoint and existing validation/retry/audit flow. No new planner/API call, no quality score gate, no new automatic full-song rewrite, and no third output.'
 ].join('\\n');
}"""
for p in apps:
 if not p.is_file(): raise SystemExit('Missing runtime app mirror: '+str(p))
 s=p.read_text(encoding='utf-8'); marker='function buildStage269ASemanticIntegrityProtocol(c,automaticStoryMode){'
 if marker not in s: raise SystemExit('Stage269 A protocol missing: '+str(p))
 if 'function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode)' in s: raise SystemExit('Stage270 already applied: '+str(p))
 s=s.replace(marker,protocol+'\n'+marker,1)
 for mode in ('true','false'):
  needle=f"buildStage269ASemanticIntegrityProtocol(currentContext,{mode})"
  if s.count(needle)!=1: raise SystemExit('Expected exactly one Stage269 A route for '+mode+' in '+str(p))
  s=s.replace(needle,needle+f"+'\\n\\n'+buildStage270NaturalSongwritingCraftProtocol(currentContext,{mode})",1)
 p.write_text(s,encoding='utf-8')
for p in htmls:
 if not p.is_file(): raise SystemExit('Missing runtime HTML mirror: '+str(p))
 s=p.read_text(encoding='utf-8')
 for old,new in [('MelodiDNA 8.5.13 · Stage269 A','MelodiDNA 8.5.14 · Stage270'),('8.5.13 · Stage269 A · Build 113','8.5.14 · Stage270 · Build 114')]:
  if old not in s: raise SystemExit('Missing identity '+old+' in '+str(p))
  s=s.replace(old,new)
 p.write_text(s,encoding='utf-8')
for rel in ['tests/test-stage269a-semantic-integrity.js','tests/test-stage269-natural-language-originality.js','tests/test-stage268-human-truth-scene.js','tests/test-stage267-human-truth.js']:
 p=root/rel
 if not p.is_file(): raise SystemExit('Missing compatibility test: '+str(p))
 s=p.read_text(encoding='utf-8')
 s=s.replace('MelodiDNA 8.5.13 · Stage269 A','MelodiDNA 8.5.14 · Stage270')
 s=s.replace('8.5.13 · Stage269 A · Build 113','8.5.14 · Stage270 · Build 114')
 s=s.replace('8.5.13 · Stage269 · Build 112','8.5.14 · Stage270 · Build 114')
 s=s.replace('MelodiDNA 8.5.13 · Stage269','MelodiDNA 8.5.14 · Stage270')
 s=s.replace("!html.includes('8.5.14 · Stage270 · Build 114'),'stale Stage269 identity","!html.includes('8.5.13 · Stage269 A · Build 113'),'stale Stage269 A identity")
 p.write_text(s,encoding='utf-8')
