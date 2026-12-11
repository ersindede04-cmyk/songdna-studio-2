#!/usr/bin/env python3
"""Apply focused Stage256 story-quality constraints without banning nature imagery."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()
# Only the overused market-stall-as-random-decoration scene is a seed-level
# exclusion. Nature, weather, travel and ordinary places are valid story worlds.
blocked = r"/(?:pazar\\s+tezgâhı|pazar\\s+tezgahi|pazar\\s+tezgâhında|pazar\\s+tezgahında)/iu"
old_pattern = re.compile(r"const\\s+BLOCKED_DEFAULT_MOTIFS=[^\\n]+")
new_prompt = (
    "MANDATORY HUMAN-NATURALNESS REPAIR: The draft contains disconnected everyday actions or object/food lists. "
    "Rewrite only the weak lines or passage so every concrete detail belongs to the same believable human situation. "
    "Do not insert grocery shopping, vegetable preparation, chopping, tools, ingredients or market-stall details "
    "as random filler, rhyme material or a shortcut to simulate realism. A kitchen, market, vegetable, knife, "
    "rain, sea, forest, mountain or any nature image is fully allowed when it is genuinely relevant to the story. "
    "Keep such details only when they reveal character, advance the event, establish a meaningful setting or carry "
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
engine_files = list(root.rglob("story-diversity-engine.js"))
app_files = list(root.rglob("app.js"))
if not engine_files:
    raise SystemExit("No story-diversity-engine.js found in extracted project")
engine_changed = 0
for path in engine_files:
    text = path.read_text(encoding="utf-8")
    updated, count = old_pattern.subn(lambda _m: "const BLOCKED_DEFAULT_MOTIFS=" + blocked + ";", text, count=1)
    if count == 0:
        if "pazar\\\\s+tezgâhı" not in text and "pazar\\s+tezgâhı" not in text:
            raise SystemExit(f"Could not safely locate motif filter in {path}")
    else:
        path.write_text(updated, encoding="utf-8")
        engine_changed += 1
app_changed = 0
for path in app_files:
    text = path.read_text(encoding="utf-8")
    if old_prompt in text:
        path.write_text(text.replace(old_prompt, new_prompt), encoding="utf-8")
        app_changed += 1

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
const generated=[];
for(let i=0;i<64;i++){
 const seed=engine.generate();
 assert.ok(seed.role&&seed.place&&seed.trigger,'seed must contain a human situation');
 assert.ok(seed.conflict&&seed.turn&&seed.ending,'seed must contain a causal progression');
 generated.push(seed);
 engine.remember(seed.topic,'synthetic successful lyrics '+i,seed);
}
assert.equal(generated.length,64);
assert.deepEqual(generated.slice(0,32).map((x,i)=>x.isLove?i+1:null).filter(Boolean),Array.from({length:16},(_,i)=>(i+1)*2));
assert.deepEqual(generated.slice(32).map((x,i)=>x.isLove?i+1:null).filter(Boolean),Array.from({length:16},(_,i)=>(i+1)*2));
assert.equal(engine.readCycleCount(),64,'successful-only 32-slot cycle remains intact');
console.log('PASS Stage256: nature/weather/food vocabulary remains valid; only narrow stock scene is flagged; 16-category/love rotation remains intact');
""", encoding="utf-8")
print(f"Patched {engine_changed} story engine mirrors; updated {app_changed} app.js mirrors; wrote {test_path}")
