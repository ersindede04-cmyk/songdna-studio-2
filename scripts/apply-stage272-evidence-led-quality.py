#!/usr/bin/env python3
"""Stage272: replace the Stage271 refinement with a compact, evidence-led editor."""
from pathlib import Path
import sys

root = Path(sys.argv[1])
apps = [
    root/'app.js', root/'www/app.js',
    root/'android-wrapper/app/src/main/assets/app.js',
    root/'android-wrapper/app/src/main/assets/www/app.js',
    root/'android-wrapper/app/src/main/assets-runtime/www/app.js'
]
htmls = [
    root/'index.html', root/'www/index.html',
    root/'android-wrapper/app/src/main/assets/index.html',
    root/'android-wrapper/app/src/main/assets/www/index.html',
    root/'android-wrapper/app/src/main/assets-runtime/www/index.html'
]
start = 'function buildStage271LanguageHookPrecisionProtocol(c,automaticStoryMode){'
end = 'function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode){'
protocol = """function buildStage272EvidenceLedQualityProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 return [
  'STAGE272 — EVIDENCE-LED SONGWRITING QUALITY: This compact refinement replaces the Stage271 refinement; it does not add another long instruction layer. Apply silently within the existing lyrics request. Do not expose analysis, scores or checklists.',
  'PROTECT WHAT ALREADY WORKS: Preserve the Stage270 craft foundation: genre identity, emotional force, vivid human detail, vocal character, rhythmic intent and distinctive strong lines. Do not flatten poetic language into plain prose. Do not revise a successful line merely to make it simpler.',
  'MEANING GATE BEFORE POLISH: For each questionable line, identify who is speaking, what is being said, what each pronoun refers to, and how the line connects to the surrounding action or feeling. Paraphrase it in ordinary fluent '+language+'. If the paraphrase is unclear, contradictory or changes the intended facts, repair the thought first. Never hide a meaning gap with metaphor, rhyme or inversion.',
  'NATIVE EXPRESSION, NOT GRAMMAR ALONE: Use natural collocations, idiom, word order, inflection and register in '+language+'. Reject invented word forms, malformed suffixes, accidental word blends, mismatched words and phrases a fluent speaker would not say. Prefer the most natural expression that preserves the intended voice; do not apply Turkish-specific rules to other languages.',
  'STORY AND SECTION FUNCTION: Track only the facts the brief actually establishes: narrator, relationships, events, time, place and emotional change. Do not invent a new fact to patch a weak line. In narrative songs, Verse 2 adds a meaningful new action, consequence, memory or changed understanding. In dance, chant, loop-based and vignette forms, keep the cyclical design and create progression through energy, perspective or emotional shading instead of forcing a plot.',
  'CHORUS THAT BELONGS TO THIS SONG: Find the song’s most distinctive emotional thought and express it in one natural, memorable anchor phrase. It must be understandable on its own and specific to this story or feeling. Remove interchangeable slogans, generic declarations and explanatory padding. Supporting lines should develop the anchor, not repeat it. Let the title emerge naturally from the lyric’s identity.',
  'GENRE-ADAPTIVE SINGABILITY: Preserve the primary Music DNA and adapt phrase density, stress, breath, repetition and vocal phrasing to the selected groove, BPM and vocal role. Do not force a fixed syllable count or the same verse/chorus logic onto every genre. Secondary styles remain layers, never replacements for the primary DNA.',
  'MINIMAL REPAIR POLICY: Rank defects by consequence: (1) broken meaning or continuity, (2) unnatural language, (3) generic or repeated content, (4) weak hook, (5) singability friction. Repair only the smallest passage that resolves the highest-impact defect. Keep all strong lines and the user’s story. Do not rewrite the whole song; do not add extra generation calls.',
  'HARD PRODUCT GUARDRAILS: Preserve the user brief, selected language, topic, characters, events, narrator, point of view, exclusions, requested form, primary Music DNA, BPM/groove and vocal roles. Keep the existing single /api/lyrics request, validation/retry/audit flow, Styles + Lyrics outputs and Android package continuity. No new planner/API, no score gate, no automatic full-song rewrite and no third output.'
 ].join('\\n');
}"""
for p in apps:
    if not p.is_file():
        raise SystemExit('Missing runtime app mirror: '+str(p))
    s = p.read_text(encoding='utf-8')
    a = s.find(start)
    b = s.find(end, a+len(start)) if a >= 0 else -1
    if a < 0 or b < 0:
        raise SystemExit('Cannot locate Stage271 protocol boundaries: '+str(p))
    old = s[a:b]
    if 'buildStage272EvidenceLedQualityProtocol' in s:
        raise SystemExit('Stage272 already applied: '+str(p))
    s = s[:a] + protocol + '\n' + s[b:]
    for mode in ('true','false'):
        old_call = f'buildStage271LanguageHookPrecisionProtocol(currentContext,{mode})'
        if s.count(old_call) != 1:
            raise SystemExit('Expected exactly one Stage271 route for '+mode+' in '+str(p))
        s = s.replace(old_call, f'buildStage272EvidenceLedQualityProtocol(currentContext,{mode})', 1)
    p.write_text(s, encoding='utf-8')

for p in htmls:
    if not p.is_file():
        raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s = p.read_text(encoding='utf-8')
    pairs = [
        ('MelodiDNA 8.5.15 · Stage271','MelodiDNA 8.5.16 · Stage272'),
        ('8.5.15 · Stage271 · Build 115','8.5.16 · Stage272 · Build 116')
    ]
    for old,new in pairs:
        if old not in s:
            raise SystemExit('Missing identity '+old+' in '+str(p))
        s = s.replace(old,new)
    p.write_text(s, encoding='utf-8')
print('Stage272 applied: replaced redundant Stage271 refinement with compact evidence-led quality controls in all five runtime mirrors.')
