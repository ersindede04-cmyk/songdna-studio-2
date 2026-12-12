#!/usr/bin/env python3
"""Stage273: strengthen idiomatic line integrity and song-specific hooks without flattening Stage270 craft."""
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
start = 'function buildStage272EvidenceLedQualityProtocol(c,automaticStoryMode){'
end = 'function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode){'
protocol = """function buildStage273NaturalLanguageAndHookRepairProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const dna=String(c.primaryMusicDna||c.musicDNA||'the selected primary Music DNA');
 return [
  'STAGE273 — NATURAL LANGUAGE AND HOOK REPAIR: This is a targeted refinement of Stage272, not a new songwriting architecture. Apply silently inside the existing lyrics request. Do not expose analysis, scores or checklists.',
  'PRESERVE THE CREATIVE ENGINE: Keep Stage270 strengths and every successful line: distinctive human detail, emotional force, vivid but coherent imagery, vocal personality, rhythmic intent and the primary genre character. Do not make the lyric uniformly plain, cautious or prose-like. A poetic line stays when its meaning and image are coherent.',
  'LINE MEANING AND IDIOMATICITY FIRST: For any questionable line, establish its ordinary meaning, subject, action, object, pronoun references and relation to nearby lines. Rephrase it mentally in fluent '+language+'. Repair lines whose plain meaning is broken, contradictory, incomplete by accident or dependent on a strained interpretation. Use native collocations, idiom, word order, morphology, inflection and register. Do not invent word forms, splice unrelated words, distort suffixes or invert syntax only to obtain rhyme.',
  'RHYME MUST NOT DAMAGE THE SENTENCE: Meaning and natural expression outrank rhyme. A fragment is acceptable only when it is idiomatic, intentional and musically motivated in the selected genre; do not leave accidental sentence fragments, dangling objects or unexplained abstract phrases. Do not replace a strong, clear line with a weaker line merely to complete a rhyme pair.',
  'ANTI-SLOGAN RAP AND DRILL: In rap/drill-oriented writing, avoid interchangeable declarations of invincibility, darkness, storms, chains, crowns or generic loyalty when the brief has not earned them. Give the narrator a recognisable attitude, a concrete choice, a credible interaction or a specific consequence grounded in the brief. Keep punch and rhythmic confidence; do not turn rap into explanatory prose or add random props, jobs or scenery.',
  'ORGANIC AND CYCLICAL FORMS: For Organic Afro House and other loop-based dance forms, preserve hypnotic repetition, short rhythmic phrases, call-and-response and mantra-like flow when they serve the groove. Make repetition intentional and emotionally or rhythmically evolving; do not force a plot, verse-two event or dense narrative into a cyclical form. Avoid generic festival slogans and awkward word order.',
  'NARRATIVE PROGRESSION WITHOUT INVENTED FACTS: When the requested song is a story, Verse 2 must contribute a meaningful new action, consequence, memory, decision or changed perspective. It must follow from the established scene and characters. Do not manufacture unrelated objects, occupations, locations or events just to create novelty. For portrait, vignette, dance, chant and loop forms, progression may come from emotional shading, energy or perspective.',
  'SONG-SPECIFIC CHORUS AND TITLE: Build the chorus around one natural, memorable thought that belongs to this song and can be understood on first hearing. Avoid generic friendship/love slogans, abstract declarations and explanatory padding. Each repeated line must add musical force, emotional emphasis or a meaningful shift. Derive the title from the lyric’s own central image or thought; do not force a catchy but unrelated phrase.',
  'GENRE-ADAPTIVE VOCAL FLOW: Preserve '+dna+', BPM/groove, vocal role and intended energy. Shape stress, breath, phrase length, density, repetition and call-and-response around that identity. Do not impose a fixed syllable count or make every genre use the same chorus/verse pattern. Secondary influences remain layers only.',
  'SMALLEST EFFECTIVE REPAIR: Prioritise (1) broken meaning/reference, (2) unnatural native-language expression, (3) generic or unearned lines, (4) weak chorus/title identity, (5) vocal-flow friction. Change only the smallest passage needed; retain strong lines, facts, point of view, character voice and the user’s intent. One selective editorial pass only.',
  'PRODUCT AND ARCHITECTURE GUARDRAILS: Keep the current single /api/lyrics request, validation/retry/audit flow, Styles + Lyrics outputs and Android package continuity. Preserve user brief, selected language, topic, narrator, characters, events, exclusions, requested form, primary Music DNA, BPM and vocal roles. No new planner/API, no score gate, no generation blocking, no automatic full-song rewrite, no extra generation call and no third output.'
 ].join('\\n');
}"""
for p in apps:
    if not p.is_file():
        raise SystemExit('Missing runtime app mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    a=s.find(start)
    b=s.find(end,a+len(start)) if a>=0 else -1
    if a<0 or b<0:
        raise SystemExit('Cannot locate Stage272 protocol boundaries: '+str(p))
    if 'buildStage273NaturalLanguageAndHookRepairProtocol' in s:
        raise SystemExit('Stage273 already applied: '+str(p))
    s=s[:a]+protocol+'\\n'+s[b:]
    for mode in ('true','false'):
        old=f'buildStage272EvidenceLedQualityProtocol(currentContext,{mode})'
        if s.count(old)!=1:
            raise SystemExit('Expected exactly one Stage272 route for '+mode+' in '+str(p))
        s=s.replace(old,f'buildStage273NaturalLanguageAndHookRepairProtocol(currentContext,{mode})',1)
    p.write_text(s,encoding='utf-8')
for p in htmls:
    if not p.is_file():
        raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    pairs=[
      ('MelodiDNA 8.5.16 · Stage272','MelodiDNA 8.5.17 · Stage273'),
      ('8.5.16 · Stage272 · Build 116','8.5.17 · Stage273 · Build 117')
    ]
    for old,new in pairs:
        if old not in s:
            raise SystemExit('Missing identity '+old+' in '+str(p))
        s=s.replace(old,new)
    p.write_text(s,encoding='utf-8')
print('Stage273 applied to both generation routes and all five runtime mirrors.')
