#!/usr/bin/env python3
"""Stage275: evidence-led natural lyric craft refinement."""
from pathlib import Path
import re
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
start = 'function buildStage274EightPlusCreativeProductionProtocol(c,automaticStoryMode){'
end = 'function buildStage270NaturalSongwritingCraftProtocol(c,automaticStoryMode){'
protocol = """function buildStage275EvidenceLedLyricCraftProtocol(c,automaticStoryMode){
 const language=String(c.language||'the selected language');
 const dna=String(c.primaryMusicDna||c.musicDNA||'the selected primary Music DNA');
 return [
  'STAGE275 — EVIDENCE-LED LYRIC CRAFT: Refine the Stage270–274 foundation using the observed user-evaluation weaknesses. Apply silently within the existing lyric request; do not expose internal analysis.',
  'HARD PRIORITY: Preserve the user brief and factual meaning first; then native-language clarity and natural speech; then credible human character and emotional cause/effect; then song-specific originality; then form/genre delivery; finally rhyme and ornament. Never sacrifice a higher priority for a lower one.',
  'MEANING TEST BEFORE POETRY: For every line that feels unusual, state its plain meaning internally in one direct sentence. Confirm who acts, what happens, to whom or what, when, and why if the lyric establishes those facts. Confirm pronouns and references have clear antecedents. If the plain meaning cannot be recovered, rewrite the thought in fluent '+language+' before adding poetic texture. Do not mistake obscurity for depth.',
  'NATIVE VOICE AND IDIOM: Write as a fluent, living speaker of '+language+', in the register appropriate to this narrator and situation. Prefer common, precise verbs and natural collocations over abstract nouns, ornate inversions, unusual suffixes or rhyme-driven synonyms. A line must sound like something this person could plausibly say or sing. Do not apply Turkish-specific grammar rules to other languages.',
  'NO DECORATION WITHOUT PURPOSE: Each image, object, place, profession, weather detail or incidental event must reveal character, move the thought, alter the situation or deepen the emotion. Do not add random props, job labels, scenery or sensory details merely to make a lyric look realistic. Avoid familiar stock images unless the brief makes them personally meaningful. Do not replace clichés with bizarre novelty.',
  'CHARACTER IS MORE THAN A ROLE: Do not reduce a person to an occupation, social label, success/failure slogan or symbolic object. Give the speaker and other people a recognisable desire, contradiction, habit, choice, vulnerability or relationship. Show it through a specific action or interaction that belongs to the brief; never invent biography or events as filler.',
  'STORY CAUSALITY AND FORM: Track narrator, addressee, relationship, time, place, event order and ownership of objects. In narrative songs, Verse 2 must add a new fact, action, consequence, decision or changed understanding. The Bridge must perform a distinct emotional or narrative function. In dance, chant, loop, portrait or vignette forms, do not force a plot; progression may come from rhythmic variation, emotional intensification, contrast or perspective.',
  'CHORUS IDENTITY: The chorus needs one central thought that is specific to this song, easy to understand on first hearing and memorable without explanation. Remove interchangeable motivational slogans, generic declarations and multiple competing hooks. Repetition must strengthen or transform the central thought. Build the title from the lyric’s actual emotional identity, not from a random object or a cute phrase that misrepresents the song.',
  'RHYME IS A SERVANT: Never distort syntax, word choice, meaning, character voice or natural stress to complete a rhyme. Use imperfect rhyme, assonance, consonance, internal rhyme or no rhyme when that produces a more natural line. Do not force identical line lengths or syllable counts across languages or genres.',
  'GENRE AND MUSIC DNA: Preserve '+dna+', BPM/groove, energy and vocal roles as the primary identity. Let genre influence phrase density, stress, breath, repetition, call-and-response and section shape — not force a fixed topic, setting, emotional palette or character type. Keep Afro House concise and hypnotic when the chosen arrangement calls for it; allow Boom Bap narrative density when appropriate; keep Drill rhythmically incisive without defaulting to empty bravado. Examples are optional craft choices, never mandatory formulas.',
  'DUET AND VOICE CONTINUITY: Keep each singer’s identity and knowledge stable. Track who owns, gives, wears or remembers each object; who witnessed each event; and whether a line is reply, confession, memory or shared refrain. Do not let the voices exchange facts accidentally.',
  'SELECTIVE EDITORIAL PASS: Inspect only consequential weaknesses in meaning, idiom, character, continuity, hook, section purpose and text-predicted singability. Preserve strong and distinctive lines. Repair the smallest possible passage and do not rewrite the entire song. One selective pass only.',
  'INDEPENDENT QUALITY JUDGEMENT: Technical/semantic accuracy, natural language, originality, form/genre fit, singability and listener impact are separate dimensions. Do not let a strong dimension conceal a weak one. A score is descriptive feedback, never a generation gate. Do not claim actual melody, vocal or mix quality without audio.',
  'PRODUCT GUARDRAILS: Keep the existing single /api/lyrics request, validation/retry/audit flow, Styles + Lyrics outputs, user language and brief, primary Music DNA, BPM, energy and vocal roles. No extra planner/API call, no score gate, no blocked generation, no automatic full-song rewrite and no third output.'
 ].join('\\n');
}"""
for p in apps:
    if not p.is_file():
        raise SystemExit('Missing runtime app mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    a=s.find(start); b=s.find(end,a+len(start)) if a>=0 else -1
    if a<0 or b<0:
        raise SystemExit('Cannot locate Stage274 protocol boundaries: '+str(p))
    if 'buildStage275EvidenceLedLyricCraftProtocol' in s:
        raise SystemExit('Stage275 already applied: '+str(p))
    s=s[:a]+protocol+'\n'+s[b:]
    for mode in ('true','false'):
        old=f'buildStage274EightPlusCreativeProductionProtocol(currentContext,{mode})'
        if s.count(old)!=1:
            raise SystemExit('Expected exactly one Stage274 route for '+mode+' in '+str(p))
        s=s.replace(old,f'buildStage275EvidenceLedLyricCraftProtocol(currentContext,{mode})',1)
    p.write_text(s,encoding='utf-8')
for p in htmls:
    if not p.is_file():
        raise SystemExit('Missing runtime HTML mirror: '+str(p))
    s=p.read_text(encoding='utf-8')
    for old,new in [
      ('MelodiDNA 8.5.18 · Stage274','MelodiDNA 8.5.19 · Stage275'),
      ('8.5.18 · Stage274 · Build 118','8.5.19 · Stage275 · Build 119')
    ]:
        if old not in s: raise SystemExit('Missing identity '+old+' in '+str(p))
        s=s.replace(old,new)
    p.write_text(s,encoding='utf-8')
gradle=root/'android-wrapper/app/build.gradle.kts'
s=gradle.read_text(encoding='utf-8')
s,a=re.subn(r'versionCode\s*=\s*\d+','versionCode = 119',s,count=1)
s,b=re.subn(r'versionName\s*=\s*"[^"]+"','versionName = "8.5.19"',s,count=1)
if a!=1 or b!=1: raise SystemExit('Stage275 Android version update failed')
gradle.write_text(s,encoding='utf-8')
print('Stage275 applied to both generation routes, five runtime mirrors, five HTML mirrors and Android version metadata.')
