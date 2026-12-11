#!/usr/bin/env python3
"""Apply focused Stage256 story-quality constraints without banning nature imagery."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()
# Only the overused market-stall-as-random-decoration scene is a seed-level
# exclusion. Nature, weather, travel and ordinary places are valid story worlds.
blocked = r"/(?:pazar\s+tezgâhı|pazar\s+tezgahi|pazar\s+tezgâhında|pazar\s+tezgahında)/iu"
old_pattern = re.compile(r"const\s+BLOCKED_DEFAULT_MOTIFS=[^\n]+")
new_prompt = (
    "MANDATORY HUMAN-NATURALNESS REPAIR: The draft contains disconnected everyday actions or object/food lists. "
    "Rewrite only the weak lines or passage so every concrete detail belongs to the same believable human situation. An everyday person, profession, object or place may appear briefly when it becomes an evocative carrier of the central emotion; do not narrate its routine operation. Prefer one concise emotionally resonant detail over a diary-like sequence or explanatory inventory. "
    "Do not insert grocery shopping, vegetable preparation, chopping, tools, ingredients or market-stall details "
    "as random filler, rhyme material or a shortcut to simulate realism. A kitchen, market, vegetable, knife, factory, shift, factory whistle, service bus, commute, "
    "rain, sea, forest, mountain or any nature image is fully allowed when it is genuinely relevant to the story. Do not generate routine workday sequences such as clocking out, hearing a factory whistle, taking the service bus "
    "and going home as default story content. Usually omit them entirely and move to the human story. Include one "
    "only exceptionally, in very few words, when it is indispensable to the literary meaning or marks a decisive "
    "emotional or narrative rupture; never use routine as realism filler or a diary-like checklist. Keep such details only when they reveal character, advance the event, establish a meaningful setting or carry "
    "the emotion. Preserve the user's requested subject and all approved story facts."
)
old_prompt = (
    "MANDATORY AUTOMATIC-STORY MOTIF REPAIR: The draft used an overused default scene or motif. "
    "Rewrite the complete song with a genuinely different human situation, event and causal structure. "
    "Do not evade exclusions with synonyms or keep the same scene. Avoid default beach/sea/harbor/boat, "
    "rain/wet-street, grey-sky, bridge, construction/land/project, old-house/village/town, "
    "archive/map/document/letter/tape, station/platform/last-train and market-stall scenes. "
    "These exclusions apply only to automatic story defaults; preserve any such element explicitly requested by the user. "
    "Preserve the approved story category, characters and causal events."
)
old_runtime_prompt = (
    "MANDATORY AUTOMATIC-STORY MOTIF REPAIR: The draft used a blocked overused motif family (construction/land/project/bridge/concrete/grey-cloud/urban-development). "
    "Rewrite the complete song with a genuinely different scene and event. Do not replace the blocked word with a synonym or keep the same scene. "
    "Do not use any of these words or close equivalents: inşaat, şantiye, arsa, arazi, proje, köprü, beton, gri bulut, gri gökyüzü, kurşuni gökyüzü, mimari, imar. "
    "Preserve the approved story category and causal events."
)
legacy_block_error = "if(globalThis.SongDnaStoryDiversityEngine?.hasBlockedDefaultMotif(rawText))throw new Error('Otomatik şarkı yasaklı tekrar kalıplarını içerdiği için teslim edilmedi. Hikâye döngüsü ilerletilmedi; yeniden deneyebilirsin.');"
legacy_final_error = "if(automaticStoryMode&&globalThis.SongDnaStoryDiversityEngine?.hasBlockedDefaultMotif(rawText))throw new Error('Otomatik şarkı yasaklı tekrar kalıplarını içerdiği için teslim edilmedi. Döngü ilerletilmedi; yeniden deneyebilirsin.');"
story_quality_insert = """HUMAN STORY RESTRAINT — EVERYDAY DETAIL MUST EARN ITS PLACE:
- Keep one clear emotional center. Every person, place, object and image must deepen that center, reveal character, advance the event or change the listener's understanding.
- Do not narrate an ordinary person's routine day. Avoid default sequences of work, clocking out, factory whistles, service buses, commuting, shopping, cooking or going home. Enter the human story rather than listing routine actions.
- An everyday person, profession, object or place may appear briefly when it becomes a meaningful carrier of the central emotion. The detail can remain literal; it does not need to become a forced metaphor.
- Use a small number of precise, emotionally connected details instead of inventories, decorative scenery or unrelated poetic images. Nature, weather, the sea, rain, forests, mountains, kitchens, markets and workplaces are all valid when they genuinely belong to this story.
- Before keeping a detail, ask silently: if it were removed, would the character, event, tension, setting or emotion lose something meaningful? If not, remove it.
- Let images suggest rather than explain. Do not repeatedly name the emotion after the scene has already made it clear.
- Make the chorus crystallize the same story and emotional center; do not introduce an unrelated metaphor or subject."""
engine_files = list(root.rglob("story-diversity-engine.js"))
app_files = list(root.rglob("app.js"))
if not engine_files:
    raise SystemExit("No story-diversity-engine.js found in extracted project")
engine_changed = 0
for path in engine_files:
    text = path.read_text(encoding="utf-8")
    updated, count = old_pattern.subn(lambda _m: "const BLOCKED_DEFAULT_MOTIFS=" + blocked + ";", text, count=1)
    updated = updated.replace(
        "Do not use construction, land/plot, project, bridge, grey-cloud or similar stock imagery as defaults; do not replace a blocked word with a synonym while retaining the same scene.",
        "Do not insert unrelated grocery shopping, market-stall, vegetable-preparation, chopping, tool or ingredient details as filler. Sea, rain, forests, mountains, rivers, seasons and all nature imagery are valid when relevant to the human story. Every concrete detail must connect to character, event, meaningful setting or emotion; omit disconnected decorative actions."
    )
    updated = updated.replace(
        "ANTI-CLICHÉ SCENE ROTATION: do not default to beaches, coast roads, seaside towns, grey skies, rain-soaked streets or construction sites, land plots, building projects, urban development, bridges, concrete, grey clouds or near-synonym scenes as settings, symbols or metaphors. Do not evade this by replacing one blocked noun with a synonym. Explicit user requests override this exclusion.",
        "HUMAN-RELEVANCE RULE: do not use grocery shopping, market-stall, vegetable-preparation, chopping, tool or ingredient details as random filler, rhyme material or a shortcut to simulate realism. Sea, rain, forests, mountains, rivers, seasons and nature imagery are welcome when they genuinely serve the story. Every detail must reveal character, advance events, establish a meaningful setting or carry emotion."
    )
    updated = updated.replace(
        "AUTOMATIC STORY DEFAULT EXCLUSIONS: construction, land/plot, project, bridge, concrete and grey-cloud scene families are excluded from automatic stories unless the user explicitly asks for them.",
        "AUTOMATIC STORY QUALITY CHECK: flag disconnected shopping, market-stall, ingredient and food-preparation details when they have no causal or emotional function. Do not ban nature, weather, sea, rain or ordinary settings."
    )
    if count == 0 and "const BLOCKED_DEFAULT_MOTIFS=" not in text:
        raise SystemExit(f"Could not safely locate motif filter in {path}")
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        engine_changed += 1
app_changed = 0
for path in app_files:
    text = path.read_text(encoding="utf-8")
    updated = text.replace(old_prompt, new_prompt)
    updated = updated.replace(old_runtime_prompt, new_prompt.replace("'", "\\'"))
    prompt_anchor = "SILENT SONGWRITER EDITING PASS — BEFORE RETURNING THE LYRICS:"
    if prompt_anchor in updated and "HUMAN STORY RESTRAINT — EVERYDAY DETAIL MUST EARN ITS PLACE:" not in updated:
        updated = updated.replace(prompt_anchor, story_quality_insert + "\n" + prompt_anchor, 1)
    updated = updated.replace(legacy_block_error, "")
    updated = updated.replace(legacy_final_error, "")
    if updated != text:
        path.write_text(updated, encoding="utf-8")
        app_changed += 1
if app_changed == 0:
    raise SystemExit("No app.js runtime mirror received the Stage256 human-story prompt and non-blocking retry policy")

test_dir = root / "tests"
test_dir.mkdir(parents=True, exist_ok=True)
test_path = test_dir / "test-stage256-human-story-defaults.js"
test_path.write_text(r"""'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const vm=require('node:vm');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const enginePath=fs.existsSync(path.join(root,'www/story-diversity-engine.js'))
 ? path.join(root,'www/story-diversity-engine.js')
 : path.join(root,'story-diversity-engine.js');
const store=new Map();
const sandbox={localStorage:{getItem:k=>store.get(k)||null,setItem:(k,v)=>store.set(k,String(v))},Math};
sandbox.globalThis=sandbox;
vm.runInNewContext(fs.readFileSync(enginePath,'utf8'),sandbox);
const engine=sandbox.SongDnaStoryDiversityEngine;
assert.ok(engine,'story diversity engine must load');
assert.ok(Object.values(engine.componentPoolSizes).every(n=>n>=9),'all component pools retain enough variety');
for(const valid of [
 'Denizin kıyısında yıllar sonra babasıyla konuştu.',
 'Yağmur başladı; ikisi aynı şemsiyenin altında güldü.',
 'Ormanda yürürken çocukluğundaki sesi hatırladı.',
 'Dağ yolunda verdiği karar hayatını değiştirdi.',
 'Pırasayı doğradı; akşam yemeği için annesine yardım etti.'
]) assert.equal(engine.hasBlockedDefaultMotif(valid),false,'valid nature/weather/food details must not be blocked: '+valid);
assert.equal(engine.hasBlockedDefaultMotif('Yine pazar tezgâhında başlayan sıradan bir sahne.'),true,
 'only the narrowly defined market-stall default is a soft anti-cliche flag');
const appMirrors=[];
for(const candidate of [
 'app.js','www/app.js',
 'android-wrapper/app/src/main/assets/app.js',
 'android-wrapper/app/src/main/assets/www/app.js',
 'android-wrapper/app/src/main/assets-runtime/www/app.js'
]){
 const file=path.join(root,candidate);
 if(fs.existsSync(file)) appMirrors.push({file,source:fs.readFileSync(file,'utf8')});
}
assert.equal(appMirrors.length,5,'all five distributed app.js runtime mirrors must be present');
for(const mirror of appMirrors){
 assert.match(mirror.source,/HUMAN STORY RESTRAINT — EVERYDAY DETAIL MUST EARN ITS PLACE:/,'human-story rules must reach lyric generation: '+mirror.file);
 assert.doesNotMatch(mirror.source,/blocked overused motif family \(construction\/land\/project/,'obsolete broad motif retry prompt must be removed: '+mirror.file);
 assert.doesNotMatch(mirror.source,/Otomatik şarkı yasaklı tekrar kalıplarını içerdiği için teslim edilmedi/,'a soft story flag must not block successful lyric delivery: '+mirror.file);
}
const generated=[];
for(let i=0;i<64;i++){
 const seed=engine.generate();
 assert.ok(seed.role&&seed.place&&seed.trigger,'seed must contain a human situation');
 assert.ok(seed.conflict&&seed.turn&&seed.ending,'seed must contain a causal progression');
 generated.push(seed);
 engine.remember(seed.topic,'synthetic successful lyrics '+i,seed);
}
assert.equal(generated.length,64);
assert.match(generated[0].storyBrief,/Sea, rain, forests, mountains|deniz|yağmur/i,'story brief must not ban nature imagery');
assert.deepEqual(generated.slice(0,32).map((x,i)=>x.isLove?i+1:null).filter(Boolean),Array.from({length:16},(_,i)=>(i+1)*2));
assert.deepEqual(generated.slice(32).map((x,i)=>x.isLove?i+1:null).filter(Boolean),Array.from({length:16},(_,i)=>(i+1)*2));
assert.equal(engine.readCycleCount(),64,'successful-only 32-slot cycle remains intact');
console.log('PASS Stage256: nature/weather/food vocabulary remains valid; only narrow stock scene is flagged; 16-category/love rotation remains intact');
""", encoding="utf-8")
# Supersede the old Stage237 test's over-broad nature/scene blacklist assertions.
legacy_test = root / "tests/test-stage237-story-architecture.js"
if legacy_test.is_file():
    legacy = legacy_test.read_text(encoding="utf-8")
    legacy = legacy.replace(
        r"/(inşaat|şantiye|arsa|arazi|proje|gri\s+bulut|köprü|beton|mimari|imar planı)/iu",
        r"/pazar\s+tezgâhı/iu"
    )
    legacy = legacy.replace(
        "assert.equal(engine.hasBlockedDefaultMotif('Gri bulutlar altında köprüde bekliyorum'),true);",
        "assert.equal(engine.hasBlockedDefaultMotif('Yine pazar tezgâhında başlayan sıradan bir sahne.'),true);assert.equal(engine.hasBlockedDefaultMotif('Yağmur ormanın üzerine usulca indi.'),false);"
    )
    legacy = legacy.replace(
        "assert.match(guidance,/AUTOMATIC STORY DEFAULT EXCLUSIONS/);assert.match(guidance,/do not evade/i);",
        "assert.match(guidance,/AUTOMATIC STORY QUALITY CHECK/);assert.match(guidance,/HUMAN-RELEVANCE RULE/);assert.match(guidance,/nature imagery are welcome/i);"
    )
    # The old Stage237 contract expected hard delivery blocking for broad motif flags.
    # Stage256 intentionally makes this advisory, so update that stale assertion.
    legacy = re.sub(
        r"assert\\.match\\(([^,\\n]+),\\s*/yasaklı tekrar kalıplarını içerdiği için teslim edilmedi/[^)]*\\)",
        lambda match: "assert.doesNotMatch(" + match.group(1) + ",/yasaklı tekrar kalıplarını içerdiği için teslim edilmedi/)",
        legacy,
        flags=re.S
    )
    legacy_test.write_text(legacy, encoding="utf-8")

print(f"Patched {engine_changed} story engine mirrors; updated {app_changed} app.js mirrors; wrote {test_path}")
