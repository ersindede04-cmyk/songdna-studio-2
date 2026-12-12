#!/usr/bin/env python3
"""Stage274: 8.0+ creative production protocol, genre-open and evidence-led."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1])
apps = [root/'app.js', root/'www/app.js', root/'android-wrapper/app/src/main/assets/app.js', root/'android-wrapper/app/src/main/assets/www/app.js', root/'android-wrapper/app/src/main/assets-runtime/www/app.js']
htmls = [root/'index.html', root/'www/index.html', root/'android-wrapper/app/src/main/assets/index.html', root/'android-wrapper/app/src/main/assets/www/index.html', root/'android-wrapper/app/src/main/assets-runtime/www/index.html']
start = 'function buildStage273NaturalLanguageAndHookRepairProtocol(c,automaticStoryMode){'
end = 'function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode){'
protocol = """function buildStage274EightPlusCreativeProductionProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const dna=String(c.primaryMusicDna||c.musicDNA||'the selected primary Music DNA');
 return [
  'STAGE274 — 8.0+ CREATIVE PRODUCTION STANDARD: Focused evolution of the proven Stage270–273 foundation. Apply silently inside the existing lyric request.',
  'PRIORITY ORDER: (1) user intent and factual fidelity, (2) clear human meaning and idiomatic native language, (3) believable character and emotional truth, (4) song-specific identity and originality, (5) form- and genre-appropriate musical delivery, (6) rhyme and decorative technique. Lower priorities must never damage higher ones.',
  'CREATIVE BRIEF — UNDERSTAND BEFORE WRITING: Identify theme and emotional movement, speaker/addressee and point of view, scene or situation when supplied, requested genre/tempo/energy, required elements, exclusions and vocal roles. Do not invent missing biographical facts, relationships, locations, objects, events or backstory. When details are ambiguous, keep the lyric open rather than asserting invented facts. The brief is a compass, not a cage.',
  'HUMAN TRUTH AND CHARACTER: Find the human tension, desire, fear, contradiction, choice, memory or consequence underneath the topic. Give the speaker an individual way of seeing and speaking. Show character through meaningful behaviour, decisions, relationships and consequences rather than occupation labels, random props, lists or decorative scenery. A small ordinary incident can carry a complete emotional story.',
  'ORIGINALITY WITHOUT TOPIC RESTRICTION: Never map a genre to a fixed subject, setting, image palette, emotional theme or character type. Genre determines musical expression, not what the song may be about. Do not force nature, ritual, nightlife, romance, urban imagery, professions or recurring motifs unless the brief genuinely calls for them. Seek freshness through the specific human angle, event, relationship, language and consequence — not by banning ordinary words or inserting bizarre novelty.',
  'NATURAL LANGUAGE AND SEMANTIC INTEGRITY: For every line, check plain meaning, subject, action, object, pronoun reference, tense, case, agreement and connection to neighbouring lines in fluent '+language+'. Use native collocations, idiom, syntax, morphology and register. Reject malformed phrases, invented word forms, strained suffixes, dangling references, accidental fragments and metaphor combinations that obscure the thought. Poetic language is welcome when coherent and meaningful.',
  'STORY AND SECTION LOGIC — FORM AWARE: In narrative songs, later sections add a new action, memory, decision, consequence or changed understanding; Verse 2 must not merely restate Verse 1. The Bridge should reveal, confront, confess, decide, release or deliberately contrast. In vignette, portrait, chant, dance or loop forms, do not manufacture a plot: progression may be rhythmic, emotional, textural or perspectival.',
  'CHORUS AND TITLE IDENTITY: Build the chorus around one natural, memorable thought belonging to this particular song. It should be understandable on first hearing. Avoid generic slogans, competing hooks, explanatory padding and rhyme-led awkwardness. Repetition should intensify, transform or rhythmically reward the central thought. The title should arise naturally from the song’s own identity.',
  'GENRE-ADAPTIVE MUSICAL WRITING: Preserve '+dna+', BPM/groove, energy, vocal roles and primary identity. Adapt phrase density, stress, breath, line length, repetition, call-and-response, rhyme density and section contrast to the actual form. Organic Afro House may use concise hypnotic loops when appropriate; Boom Bap may carry detailed narrative when appropriate; Drill may retain rhythmic edge and high energy with an intimate or romantic subject. These are possibilities, never mandatory themes. Secondary influences remain layers.',
  'SINGABILITY AND PROSODY: Respect natural lexical stress, breath, vowel flow, consonant clusters and vocal role. Do not impose one syllable count across languages or genres. Without a melody, assess lyric-level rhythmic and phonetic plausibility only.',
  'DUET AND CONTINUITY CONTROL: Keep speaker identity, addressee, relationship, time, place, event sequence and object ownership consistent. In a duet, each voice has a stable role such as response, counter-perspective or shared memory.',
  'SELECTIVE EDITORIAL PASS: Inspect meaning, idiom, character truth, continuity, section purpose, hook identity and genre-appropriate singability. Repair only the smallest weak passage. Preserve distinctive successful lines, user facts and emotional intention. One selective pass only.',
  'QUALITY GOVERNANCE: The 8.0+ target is an editorial development goal, not a generation gate or inflated score. Evaluate technical/semantic accuracy, natural language, artistic originality, musical singability and listener impact independently. Explain low scores with line-level evidence. Never block delivery because of a score or claim audio quality without an audio sample.',
  'PRODUCT AND ARCHITECTURE GUARDRAILS: Keep the existing single /api/lyrics request, validation/retry/audit flow, Styles + Lyrics outputs and Android identity. Preserve user brief, language, theme, exclusions, requested form, primary Music DNA, BPM and vocal roles. No new planner/API, extra generation call, score gate, generation blocking, automatic full-song rewrite or third output.'
 ].join('\\n');
}"""
for p in apps:
    if not p.is_file(): raise SystemExit('Missing runtime app mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    a=s.find(start); b=s.find(end,a+len(start)) if a>=0 else -1
    if a<0 or b<0: raise SystemExit('Cannot locate Stage273 protocol boundaries: '+str(p))
    s=s[:a]+protocol+'\n'+s[b:]
    for mode in ('true','false'):
        old=f'buildStage273NaturalLanguageAndHookRepairProtocol(currentContext,{mode})'
        if s.count(old)!=1: raise SystemExit('Expected exactly one Stage273 route for '+mode+' in '+str(p))
        s=s.replace(old,f'buildStage274EightPlusCreativeProductionProtocol(currentContext,{mode})',1)
    p.write_text(s,encoding='utf-8')
for p in htmls:
    if not p.is_file(): raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    for old,new in [('MelodiDNA 8.5.17 · Stage273','MelodiDNA 8.5.18 · Stage274'),('8.5.17 · Stage273 · Build 117','8.5.18 · Stage274 · Build 118')]:
        if old not in s: raise SystemExit('Missing identity '+old+' in '+str(p))
        s=s.replace(old,new)
    p.write_text(s,encoding='utf-8')
gradle=root/'android-wrapper/app/build.gradle.kts'
s=gradle.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\s*=\s*\d+','versionCode = 118',s,count=1)
s,b=re.subn(r'versionName\s*=\s*"[^"]+"','versionName = "8.5.18"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Stage274 Android version update failed')
gradle.write_text(s,encoding='utf-8')
print('Stage274 applied to both lyric routes, five runtime mirrors, five HTML mirrors and Android version metadata.')
