#!/usr/bin/env python3
"""Apply the Stage256 human-story defaults patch to every shipped runtime mirror."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1]).resolve()
blocked = r"/(?:inşaat|şantiye|arsa|arazi|proje|projel\w*|gri\s+(?:bulut|gökyüzü)|kurşuni\s+gökyüzü|köprü|beton|temel\s+atma|mimari|restorasyon|imar\s+planı|şehir\s+plancısı|kentsel\s+dönüşüm|sahil(?:\s+kasabası)?|deniz|kumsal|dalgalar?|liman|tekne|feribot|yağmur|sağanak|ıslak\s+(?:sokak|yol)|eski\s+ev|köy|kasaba|arşiv|harita|belge|doküman|mektup|kaset|istasyon|peron|son\s+tren|otobüs\s+terminali|pazar(?:\s+tezgâhı|\s+tezgahi|\s+yeri)?)/iu"
old_pattern = re.compile(r"const\s+BLOCKED_DEFAULT_MOTIFS=[^\n]+")
new_prompt = (
    "MANDATORY AUTOMATIC-STORY MOTIF REPAIR: The draft used an overused default scene or motif. "
    "Rewrite the complete song with a genuinely different human situation, event and causal structure. "
    "Do not evade exclusions with synonyms or keep the same scene. Avoid default beach/sea/harbor/boat, "
    "rain/wet-street, grey-sky, bridge, construction/land/project, old-house/village/town, "
    "archive/map/document/letter/tape, station/platform/last-train and market-stall scenes. "
    "These exclusions apply only to automatic story defaults; preserve any such element explicitly requested by the user. "
    "Preserve the approved story category, characters and causal events."
)
old_prompt = (
    "MANDATORY AUTOMATIC-STORY MOTIF REPAIR: The draft used a blocked overused motif family "
    "(construction/land/project/bridge/concrete/grey-cloud/urban-development). Rewrite the complete song "
    "with a genuinely different scene and event. Do not replace the blocked word with a synonym or keep "
    "the same scene. Do not use any of these words or close equivalents: inşaat, şantiye, arsa, arazi, "
    "proje, köprü, beton, gri bulut, gri gökyüzü, kurşuni gökyüzü, mimari, imar. "
    "Preserve the approved story category and causal events."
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
        if "sahil" not in text or "otobüs\\s+terminali" not in text:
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
assert.ok(Object.values(engine.componentPoolSizes).every(n=>n>=9),'all filtered component pools retain enough variety');
const forbidden=/(?:inşaat|şantiye|arsa|arazi|proje|gri\s+(?:bulut|gökyüzü)|kurşuni\s+gökyüzü|köprü|beton|mimari|restorasyon|sahil|deniz|kumsal|liman|tekne|feribot|yağmur|sağanak|ıslak\s+(?:sokak|yol)|eski\s+ev|köy|kasaba|arşiv|harita|belge|doküman|mektup|kaset|istasyon|peron|son\s+tren|otobüs\s+terminali|pazar(?:\s+tezgâhı|\s+tezgahi|\s+yeri)?)/iu;
const generated=[];
for(let i=0;i<64;i++){
 const seed=engine.generate();
 const source=[seed.theme,seed.category,seed.role,seed.place,seed.trigger,seed.conflict,seed.turn,seed.ending,seed.emotionalMode,seed.narrativeForm,seed.topic].join(' ');
 assert.equal(engine.hasBlockedDefaultMotif(source),false,'automatic seed must not contain a blocked default motif: '+source);
 assert.equal(forbidden.test(source),false,'automatic seed must avoid user-identified repetitive scene families: '+source);
 generated.push(seed);
 engine.remember(seed.topic,'synthetic successful lyrics '+i,seed);
}
assert.equal(generated.length,64);
assert.deepEqual(generated.slice(0,32).map((x,i)=>x.isLove?i+1:null).filter(Boolean),Array.from({length:16},(_,i)=>(i+1)*2));
assert.deepEqual(generated.slice(32).map((x,i)=>x.isLove?i+1:null).filter(Boolean),Array.from({length:16},(_,i)=>(i+1)*2));
assert.equal(engine.readCycleCount(),64,'successful-only 32-slot cycle remains intact');
assert.ok(engine.hasBlockedDefaultMotif('Bir sahil kasabasında yağmur başladı.'),'lyrics-level motif detector must identify blocked automatic motifs');
console.log('PASS Stage256: automatic seeds avoid repeated stock scenes while preserving 16-category/love rotation and successful-only cycle counting');
""", encoding="utf-8")
print(f"Patched {engine_changed} story engine mirrors; updated {app_changed} app.js retry-prompt mirrors; wrote {test_path}")
