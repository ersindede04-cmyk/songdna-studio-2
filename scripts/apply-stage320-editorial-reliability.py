#!/usr/bin/env python3
"""Apply Stage320's focused story-coherence and editorial-priority changes."""
from pathlib import Path
import json, re, shutil, sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
manifest_path = root / "BUILD_MANIFEST.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
if manifest.get("stage") != 319 or manifest.get("version") != "8.5.62" or manifest.get("android", {}).get("version_code") != 162:
    raise SystemExit("Stage320 requires Stage319 / 8.5.62 / versionCode 162 source")
if manifest.get("android", {}).get("application_id") != "com.songdna.studio":
    raise SystemExit("Unexpected Android application ID")

dirs = [root, root/"www", root/"android-wrapper/app/src/main/assets",
        root/"android-wrapper/app/src/main/assets/www",
        root/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    if not d.is_dir():
        raise SystemExit("Missing runtime mirror: " + str(d))

story = root/"stage315-editorial-story-engine.js"
s = story.read_text(encoding="utf-8")
if "DOMINANT COHERENT STORY PREMISE" in s:
    raise SystemExit("Stage320 story engine is already applied")
old = """  const writerBrief=custom
   ?'USER STORY OVERRIDE: Kullanıcının verdiği hikâye ve yaratıcı niyet tek otoritedir. Otomatik tema, anlatım biçimi veya olay tasarımıyla değiştirme. Yalnızca kullanıcının fikrini doğal, tutarlı ve şarkıya uygun biçimde geliştir. Tema kategorisi: '+(category==='love'?'AŞK':'AŞK DIŞI')+'.'
   :'THEME: '+(category==='love'?'AŞK':'AŞK DIŞI')+'. '+(category==='love'?'AŞK KURALI: Romantik ilişki hikâyenin merkezinde ve olayların nedenlerinden biri olmalı. ':'AŞK DIŞI KURALI: Romantik ilişki ana konuya dönüşmemeli; seçilen insan deneyimi merkezde kalmalı. ')+'CREATIVE TERRITORY: '+areaText+'. OPTIONAL STORY LOOP: FORM: '+axes.narrativeMode+' | FEELING: '+axes.emotionalRegister+' | MOVEMENT: '+axes.dramaticMovement+'. STORY MATERIAL: EVENT: '+axes.event+' | RELATION: '+axes.relation+' | CONFLICT: '+axes.conflict+' | CHOICE: '+axes.choice+' | POV: '+axes.pov+' | ARC: '+axes.arc+' | MECHANISM: '+axes.mechanism+'. These are brief creative cues, not a checklist or fixed plot. Choose only what genuinely fits; invent specific people and believable behaviour. Do not default to silence, distance, regret, separation or acceptance when another emotional movement fits better.';
  return {version:VERSION,category,themeType:category==='love'?'love':'non-love',areaId:area?.[0]||'user-defined',area:areaText,axes,custom,writerBrief,noveltyScore:Math.max(0,Math.min(100,Math.round((1-best)*100)))};
"""
new = """  const writerBrief=custom
   ?'USER STORY OVERRIDE: Kullanıcının verdiği hikâye ve yaratıcı niyet tek otoritedir. Otomatik tema, anlatım biçimi veya olay tasarımıyla değiştirme. Yalnızca kullanıcının fikrini doğal, tutarlı ve şarkıya uygun biçimde geliştir. Tema kategorisi: '+(category==='love'?'AŞK':'AŞK DIŞI')+'. Kullanıcının belirtmediği olayları, ilişkileri veya sonları uydurarak ana fikri değiştirme.'
   :'THEME: '+(category==='love'?'AŞK':'AŞK DIŞI')+'. '+(category==='love'?'AŞK KURALI: Romantik ilişki hikâyenin merkezinde ve olayların nedenlerinden biri olmalı. ':'AŞK DIŞI KURALI: Romantik ilişki ana konuya dönüşmemeli; seçilen insan deneyimi merkezde kalmalı. ')+'CREATIVE TERRITORY: '+areaText+'. DOMINANT COHERENT STORY PREMISE: '+axes.mechanism+'. Treat this as ONE connected human situation, not as a bag of prompts. Silently establish: who wants what; what specific event changes the situation; what concrete obstacle or disagreement follows; what the protagonist does or chooses; and what consequence makes the ending earned. Keep cause and effect intact. OPTIONAL FORM: '+axes.narrativeMode+'. OPTIONAL EMOTIONAL REGISTER: '+axes.emotionalRegister+'. Use these optional lenses only if they support the dominant premise. Ignore any other random cue that conflicts with it; do not combine unrelated relations, conflicts, events or endings into one plot. Create fresh people and believable behaviour. Do not default to silence, distance, regret, separation or acceptance unless the premise genuinely requires it.';
  const storyBlueprint={id:axes.mechanism,category,area:areaText,premise:axes.mechanism,narrativeMode:axes.narrativeMode,emotionalRegister:axes.emotionalRegister,dramaticMovement:axes.dramaticMovement};
  return {version:VERSION,category,themeType:category==='love'?'love':'non-love',areaId:area?.[0]||'user-defined',area:areaText,axes,storyBlueprint,custom,writerBrief,noveltyScore:Math.max(0,Math.min(100,Math.round((1-best)*100)))};
"""
if old not in s:
    raise SystemExit("Stage318 story brief anchor not found")
s = s.replace(old, new, 1)

old = """  const state=read();const item={category:selection.category,areaId:selection.areaId,area:selection.area,axes:selection.axes||{},title:String(title||'').slice(0,120),brief:selection.writerBrief.slice(0,700),custom:!!userRequest,savedAt:Date.now()};
"""
new = """  const state=read();const lyricText=String(lyrics||'').replace(/^\\s*\\[[^\\]]+\\]\\s*$/gm,'').split(/\\r?\\n/).map(x=>x.trim()).filter(x=>x&&!/^\\[/.test(x)).slice(0,5).join(' / ').slice(0,420);const item={category:selection.category,areaId:selection.areaId,area:selection.area,axes:selection.axes||{},storyBlueprint:selection.storyBlueprint||{premise:selection.axes?.mechanism||''},lyricOpening:lyricText,title:String(title||'').slice(0,120),brief:selection.writerBrief.slice(0,1100),custom:!!userRequest,savedAt:Date.now()};
"""
if old not in s:
    raise SystemExit("Stage318 story memory commit anchor not found")
s = s.replace(old, new, 1)

old = """  return ('CURRENT: '+(s.category==='love'?'LOVE':'NON-LOVE')+'. Soft hint; recent selected directions (lyric use unknown): '+(recent||'none')+'. Vary form and feeling, not props. Never force novelty, override the brief or ban objects; preserve genre-required hooks and repetition. Unused suggestions are not confirmed repetitions.').slice(0,480)
"""
new = """  const recentPremises=read().items.slice(-3).map((x,i)=>{const premise=x.storyBlueprint?.premise||x.axes?.mechanism||'';const opening=x.lyricOpening||'';return (i+1)+') '+String(premise).slice(0,150)+(opening?' | lyric opening: '+opening.slice(0,90):'')}).filter(Boolean).join(' || ');
  return ('CURRENT: '+(s.category==='love'?'LOVE':'NON-LOVE')+'. Recent planned premises and actual lyric openings: '+(recentPremises||recent||'none')+'. Do not reuse their human situation, action sequence or emotional resolution; changing only names, objects or setting is not a new story. Vary relationship, motive, event, choice and consequence. Objects remain allowed when they carry meaning; never force or ban them. Treat the current coherent premise as dominant and ignore conflicting optional cues.').slice(0,1100)
"""
if old not in s:
    raise SystemExit("Stage318 story guidance anchor not found")
s = s.replace(old, new, 1)
story.write_text(s, encoding="utf-8")

prompt = root/"stage288-complete-prompt-synthesis.js"
s = prompt.read_text(encoding="utf-8")
if "STAGE320 COHERENT SONGWRITING EDITORIAL" in s:
    raise SystemExit("Stage320 prompt is already applied")
start = s.index("    const sections=[", s.index("function buildStage307OrderedPrompt"))
end = s.index("    return sections.join", start)
block = """    const sections=[
      'MELODYDNA — STAGE320 COHERENT SONGWRITING EDITORIAL',
      '1. USER BRIEF AND LANGUAGE LOCK: Follow the user’s actual subject, facts, point of view, requested form, exact phrases and exclusions. Preserve the selected main song language. Never replace a specific user request with an automatic theme, character, event or ending.',
      '2. COHERENT STORY BEFORE LYRICS: For an open brief, use the DOMINANT COHERENT STORY PREMISE supplied below as one connected human situation. Before writing, silently establish one protagonist or clear relationship, what they want, the specific event that changes the situation, the real obstacle, the action or choice, and the consequence. Every link must cause or meaningfully affect the next. Do not combine unrelated random prompts into a plot, and do not use a familiar relationship-breakup arc by default. For a user-provided brief, preserve its premise and build only coherent connective events. Do not show the plan; write the song in this same response.',
      '3. NATURAL LANGUAGE IS NON-NEGOTIABLE: Write directly in '+language+' with native grammar, idiom, register, natural collocations, word order and prosody. Every line must have a clear speaker, action or thought and a meaning that makes sense in context. Prefer the sentence a real person would naturally say, then shape it for music. Never use inverted syntax, artificial suffixes, unnatural word pairings, incomplete thoughts or obscure metaphors to obtain rhyme, meter or a poetic effect. Meaning, grammar, idiom and emotional truth outrank rhyme and decorative language. Keep the voice vivid, nuanced and genre-appropriate; natural must not mean flat, childish or simplistic.',
      '4. PRIMARY MUSIC DNA AND VERIFIED GENRE RECIPE: '+dna+' is the authoritative writing identity. Let it shape voice, register, emotional intensity, phrase density, cadence, repetition, section design and delivery. '+(lens?'Apply this historically tested primary-DNA recipe: '+lens:'If no verified recipe applies, adapt phrasing and form to the selected primary DNA without inventing genre stereotypes.'),
      '5. SONG FORM AND HOOK: Choose the form that best serves this song and its selected groove; do not force a universal verse/chorus plot, bridge, line length or rhyme scheme. Give the chorus or recurring motif one specific, memorable central thought that belongs to this story. Each return must deepen, turn or sharpen that thought rather than paraphrase it. Groove-led forms may use concise motifs, call-and-response or evolving repetition instead of long narrative verses.',
      '6. MEANINGFUL DETAILS AND CROSS-SONG MEMORY: Objects, places, weather and sensory details are allowed, but none is required. Use a detail only when it reveals character, changes the situation, clarifies a relationship or carries emotion. Do not make decorative inventories, swap props to fake originality, impose object quotas or ban objects. Avoid repeating the same underlying human situation, sequence of actions or emotional resolution from recent songs; different nouns do not make a different story. Recent history: '+(c.storyDiversityGuidance||'No recent story memory is available.'),
      '7. RESTRAINED ARTISTRY: Let imagery, metaphor, internal rhyme, assonance and poetic compression arise from the actual thought. A vivid concrete image may carry more emotion than an abstract explanation, but never force an image. Preserve unusual, meaningful details when they belong to the story. Do not imitate reference lyrics or recycle their distinctive images, characters or plots.',
      '8. FINAL LINE-BY-LINE EDITORIAL PASS: Silently read every line as both ordinary language and a sung line. Repair any line whose meaning is unclear, whose selected-language phrasing sounds translated, whose rhyme changes the intended meaning, or whose image has no clear function. Check narrator, tense, cause and effect, section purpose, hook identity, natural word stress, breath and singability. Preserve strong lines and personality; make the smallest necessary repair. Do not return analysis, scores or a plan.'
    ];
    if(languageGenre) sections.splice(4,0,languageGenre);
    if(lexical) sections.splice(3,0,'LANGUAGE-SPECIFIC VOCABULARY SUPPORT: '+lexical);
"""
s = s[:start] + block + s[end:]
old = """    const anchor = '7. PROSODY AND DELIVERY:';
    if (!base.includes(anchor)) throw new Error('Stage307 prosody insertion anchor missing');
    return base.replace(anchor, guidance + '\\n\\n' + anchor);
"""
new = """    const anchor = '8. FINAL LINE-BY-LINE EDITORIAL PASS:';
    if (!base.includes(anchor)) throw new Error('Stage320 final editorial insertion anchor missing');
    return base.replace(anchor, guidance + '\\n\\n' + anchor);
"""
if old not in s:
    raise SystemExit("Stage308 chorus insertion anchor not found")
s = s.replace(old, new, 1)
prompt.write_text(s, encoding="utf-8")

# Synchronize all five active WebView/runtime copies.
for d in dirs[1:]:
    shutil.copy2(story, d/story.name)
    shutil.copy2(prompt, d/prompt.name)

# Release identity and package metadata.
gradle = root/"android-wrapper/app/build.gradle.kts"
g = gradle.read_text(encoding="utf-8")
if 'versionCode = 162' not in g or 'versionName = "8.5.62"' not in g:
    raise SystemExit("Gradle identity is not Stage319")
gradle.write_text(g.replace("versionCode = 162", "versionCode = 163", 1).replace('versionName = "8.5.62"', 'versionName = "8.5.63"', 1), encoding="utf-8")

manifest_paths = [root/"BUILD_MANIFEST.json", root/"www/BUILD_MANIFEST.json",
                  root/"android-wrapper/BUILD_MANIFEST.json",
                  root/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",
                  root/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",
                  root/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
m = json.loads(manifest_paths[0].read_text(encoding="utf-8"))
m["stage"] = 320
m["version"] = "8.5.63"
m["phase_label"] = "Coherent story premises and natural-language editorial reliability"
m.setdefault("android", {}).update({"version_code":163,"version_name":"8.5.63","target_version_name":"8.5.63","configured_version_name":"8.5.63"})
m["render_target"] = "Stage320 client-side songwriting refinement only. Backend, API, Render and deployment settings remain unchanged."
m.setdefault("changes", []).extend([
 "Stage320: replace loosely combined story cues with one dominant coherent human premise and a causal chain from motive/event through obstacle, choice and earned consequence.",
 "Stage320: store a short excerpt from actual delivered lyrics alongside the selected story premise for recent cross-song guidance.",
 "Stage320: prioritize coherent story design, non-negotiable natural language, verified primary-genre recipes, song-specific hooks and a line-by-line editorial pass in the active single-request Gemini prompt.",
 "Stage320: preserve Stage285 genre recipes, Stage319 language × primary-genre adaptation, Stage308 conditional chorus guidance, one Lyrics request and the Styles + Lyrics contract.",
 "Stage320: no additional Gemini calls, no forced rhyme, no object ban, no automatic score gate, no backend/API/Render changes."
])
for p in manifest_paths:
    if not p.is_file():
        raise SystemExit("Missing manifest mirror: " + str(p))
    p.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

pkg = {
 "package_stage":320,"application_version":"8.5.63","android_version_code":163,
 "application_id":"com.songdna.studio","base_stage":319,
 "focus":"Coherent story premises and natural-language editorial reliability",
 "preserved":{
  "single_lyrics_request":True,"styles_plus_lyrics_contract":True,
  "primary_music_dna_authoritative":True,"selected_song_language_authoritative":True,
  "stage285_genre_recipes":True,"stage319_language_genre_adaptation":True,
  "stage308_conditional_chorus":True,"forced_rhyme":False,"object_ban":False,
  "additional_gemini_calls":0,"backend_changed":False,"render_changed":False,"render_deployed":False
 },
 "verification":{"node_tests":"pending CI","android_debug_apk":"pending CI",
  "physical_device_install":"not tested","real_gemini_lyric_quality":"requires live controlled generation tests"},
 "android":{"gradle":"8.9","sdk":35,"java":17}
}
for d in [root, *dirs[1:], root/"android-wrapper"]:
    (d/"BUILD_PACKAGE_MANIFEST_STAGE320.json").write_text(json.dumps(pkg, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")

for d in dirs:
    p = d/"index.html"
    h = p.read_text(encoding="utf-8")
    if "MelodiDNA 8.5.62 · Stage319" not in h or "8.5.62 · Stage319 · Build 162" not in h:
        raise SystemExit("Unexpected release identity in " + str(p))
    h = h.replace("MelodiDNA 8.5.62 · Stage319", "MelodiDNA 8.5.63 · Stage320", 1)
    h = h.replace("8.5.62 · Stage319 · Build 162", "8.5.63 · Stage320 · Build 163", 1)
    p.write_text(h, encoding="utf-8")

print("Stage320 source transformation completed.")
