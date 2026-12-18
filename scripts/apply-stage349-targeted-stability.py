#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys
root=Path(sys.argv[1]).resolve()
old=(348,"8.5.87",187); new=(349,"8.5.88",188)
old_label="8.5.87 · Stage348 · Build 187"; new_label="8.5.88 · Stage349 · Build 188"
def once(t,a,b,label):
 n=t.count(a)
 if n!=1: raise SystemExit(f"{label}: expected one anchor, found {n}")
 return t.replace(a,b,1)

# Primary Music DNA owns the normal production recommendation list.
p=root/"dynamic-production-intelligence-engine.js"; s=p.read_text()
a=" function familyOf(input={}){const p=input.profile||{};const s=norm([input.dnaName,input.style,p.name,p.primary_genre,p.subgenre_or_scene,p.music_domain,...(p.tags||[]),...(p.musical_traits||[])].join(' '));for(const [family,terms] of Object.entries(FAMILIES)){if(terms.some(t=>s.includes(t)))return family;}return 'general';}"
b=a+"""
 function compatibleProfileIds(input={}){
  const p=input.profile||{};
  const s=norm([input.dnaName,p.name,p.primary_genre,p.subgenre_or_scene,p.music_domain].filter(Boolean).join(' '));
  if(/afro[ -]?house/.test(s))return ['DPI-HOUSE-AFRO'];
  if(/speed garage|uk garage|2[ -]?step/.test(s))return ['DPI-DANCE-SPEED'];
  if(/drum[ -]?and[ -]?bass|\\bdnb\\b|jungle/.test(s))return ['DPI-DANCE-DNB'];
  if(/melodic house|progressive house|deep house|organic house/.test(s))return ['DPI-HOUSE-MELODIC'];
  if(/\\bhouse\\b/.test(s))return ['DPI-HOUSE-MELODIC'];
  if(/\\btechno\\b|\\bedm\\b|\\belectronic\\b/.test(s))return [];
  return null;
 }"""
s=once(s,a,b,"primary genre classifier")
s=once(s,"function candidates(input={},rotationIndex=0){const family=familyOf(input);let pool=CATALOG.filter(x=>x.family===family);if(!pool.length&&family==='general')pool=","function candidates(input={},rotationIndex=0){const family=familyOf(input);const allPool=CATALOG.filter(x=>x.family===family);let pool=allPool.slice();const allowed=compatibleProfileIds(input);const experimentalPool=family==='house'?CATALOG.filter(x=>/^DPI-DANCE-/.test(x.id)):allPool.filter(x=>!allowed?.includes(x.id));const experimentalItems=allowed?experimentalPool.filter(x=>!allowed.includes(x.id)).map(x=>({...x,experimental:true,compatibilityWarning:'This approach belongs to a different production subgenre and may change the primary Music DNA character.'})):[];if(allowed)pool=pool.filter(x=>allowed.includes(x.id));if(!pool.length&&(family==='general'||family==='electronic'))pool=","primary genre candidate filter")
s=once(s,"return {family,items:ranked};\n }","return {family,items:ranked,experimentalItems};\n }","experimental candidates return")
s=once(s,"const {items}=candidates(input,index);","const {items,experimentalItems=[]}=candidates(input,index);","experimental candidates selection")
s=once(s,"const selected=items.find(x=>x.id===preferredId)||items[0];","const selected=items.find(x=>x.id===preferredId)||experimentalItems.find(x=>x.id===preferredId)||items[0];","experimental manual selection")
s=once(s,"items,rotationIndex:index,sourceStatus:","items,experimentalItems,rotationIndex:index,sourceStatus:","return experimental candidates")
s=once(s,"This is a production approach within the selected Music DNA, not a genre replacement. Preserve all user-selected instruments, regional identity and manual overrides.","This is a supporting production approach; preserve the selected primary Music DNA as dominant. Experimental choices may change the track character. Preserve all user-selected instruments, regional identity and manual overrides.","experimental prompt warning")
p.write_text(s)

# Yellow-highlight proposed wording only; original text remains untouched until user applies it.
p=root/"app.js"; s=p.read_text()
s=once(s,"approachSelect.replaceChildren();(rec.items||[]).forEach((item,i)=>{const option=new Option((i===0?ui('Önerilen: ','Recommended: '):'')+item.name,item.id);approachSelect.add(option);});if(selected&&[...approachSelect.options].some(o=>o.value===selected))approachSelect.value=selected;else if(rec.selected)approachSelect.value=rec.selected.id;updateApproachHint(rec);","approachSelect.replaceChildren();(rec.items||[]).forEach((item,i)=>{const option=new Option((i===0?ui('Önerilen: ','Recommended: '):'')+item.name,item.id);approachSelect.add(option);});if(rec.experimentalItems?.length){const group=document.createElement('optgroup');group.label=ui('Deneysel · tür uyumsuzluğu uyarısı','Experimental · genre mismatch warning');rec.experimentalItems.forEach(item=>group.append(new Option('⚠ '+item.name,item.id)));approachSelect.append(group);}if(selected&&[...approachSelect.options].some(o=>o.value===selected))approachSelect.value=selected;else if(rec.selected)approachSelect.value=rec.selected.id;updateApproachHint(rec);","experimental options UI")
s=once(s,"const item=(rec.items||[]).find(x=>x.id===approachSelect?.value)||rec.selected;if(!item)return;hint.textContent=item.summary+' · '+ui('Kanıt düzeyi: ','Evidence level: ')+(item.confidence==='high'?ui('yüksek','high'):ui('orta','medium'))+' · '+item.evidenceType;","const item=[...(rec.items||[]),...(rec.experimentalItems||[])].find(x=>x.id===approachSelect?.value)||rec.selected;if(!item)return;if(item.experimental){hint.textContent=ui('UYARI · Deneysel prodüksiyon: ','WARNING · Experimental production: ')+item.compatibilityWarning+' '+ui('Ana müzik türü korunmalı; bu katman karakteri değiştirebilir.','Keep the primary genre dominant; this layer may change its character.');return;}hint.textContent=item.summary+' · '+ui('Kanıt düzeyi: ','Evidence level: ')+(item.confidence==='high'?ui('yüksek','high'):ui('orta','medium'))+' · '+item.evidenceType;","experimental warning hint")
s=once(s,"row.append(mark);cursor=pos+issue.exact_quote.length;","row.append(mark);if(issue.suggested_replacement){const suggested=document.createElement('mark');suggested.className='lyricmind-suggestion-highlight';suggested.textContent=' → '+issue.suggested_replacement;suggested.title=lyricMindText('Motor önerisi · henüz uygulanmadı','Engine suggestion · not applied');row.append(suggested);}cursor=pos+issue.exact_quote.length;","LYRICMIND suggestion highlight")
s=once(s,"const replacement=document.createElement('p');replacement.textContent='Öneri: '+issue.suggested_replacement;card.append(replacement);","const replacement=document.createElement('p');replacement.append(document.createTextNode('Öneri: '));const suggested=document.createElement('mark');suggested.className='lyricmind-suggestion-highlight';suggested.textContent=issue.suggested_replacement;replacement.append(suggested);card.append(replacement);","specialist suggestion highlight")
s=once(s,"const replacement=document.createElement('p');replacement.textContent='Önerilen düzeltme: '+issue.suggested_replacement;card.append(replacement);","const replacement=document.createElement('p');replacement.append(document.createTextNode('Önerilen düzeltme: '));const suggested=document.createElement('mark');suggested.className='lyricmind-suggestion-highlight';suggested.textContent=issue.suggested_replacement;replacement.append(suggested);card.append(replacement);","final suggestion highlight")
s=once(s,"const prompt=L.buildFinalEditorialReviewPrompt(ctx,lyrics,{lyricMind:reports.lyricMind,independent:reports.independentReview,culturalFit:reports.culturalFit,musicFit:reports.musicFit});","const prompt=L.buildFinalEditorialReviewPrompt(ctx,lyrics,{lyricMind:reports.lyricMind,independent:reports.independentReview,culturalFit:reports.culturalFit,musicFit:reports.musicFit})+'\\n\\nMANDATORY REPLACEMENT SAFETY GATE: Every proposed word or phrase must preserve the exact intended meaning, story facts, emotional atmosphere, narrator, point of view, character motives/relationships, chronology and selected genre register. Read the complete song and adjacent lines before proposing a replacement. Never introduce an unsupported event, reconciliation, accusation, motive, object, setting or emotional conclusion. Genre vocabulary is subordinate to story truth. If a replacement cannot be shown to preserve the original context, leave suggested_replacement empty; do not invent a change merely to provide a suggestion.';","final semantic safety gate")
p.write_text(s)

# LYRICMIND prompt-level context guard.
p=root/"lyrics-coherence-engine.js"; s=p.read_text()
s=once(s,"Suggestions must be independently usable and preserve the surrounding meaning. Never apply suggestions automatically.","Suggestions must be independently usable and preserve the surrounding meaning. REPLACEMENT SAFETY GATE: inspect the complete song and adjacent lines before proposing any word or phrase. Preserve exact meaning, story facts, emotional atmosphere, narrator, point of view, character motives and relationships, chronology, user-provided facts and selected genre/cultural register. Never add an unsupported event, motive, accusation, reconciliation, object, setting or emotional conclusion. Genre vocabulary must never override story coherence. If no replacement can preserve all these anchors, leave suggested_replacement empty and retain the original wording. Never apply suggestions automatically.","LYRICMIND safety gate")
p.write_text(s)

# Subtle decorative symbols on accordion headers; no navigation or layout changes.
icons="""
<style id="stage349-accordion-icons">
details > summary .mdna-accordion-icon{display:inline-flex;align-items:center;justify-content:center;width:18px;min-width:18px;margin-right:7px;color:inherit;opacity:.88;font-size:14px;font-weight:800;line-height:1;vertical-align:middle}
.lyricmind-suggestion-highlight{background:#ffe69a;color:#3b2b00;border-radius:4px;padding:1px 4px;font-weight:750;box-decoration-break:clone;-webkit-box-decoration-break:clone}
body.light .lyricmind-suggestion-highlight{background:#fff0b8;color:#493600}
</style>
<script id="stage349-accordion-icons">
(function(){const glyphs=[[/kontrol|iyileştirme|audit|quality/i,'✓'],[/prodüksiyon|production|ses karakter|efekt/i,'◈'],[/vokal|voice|performans/i,'♫'],[/hikâye|story|yaratıcı/i,'✧'],[/füzyon|fusion|harman/i,'⟡'],[/müzik dna|müzik tür|music dna|genre/i,'♬']];document.querySelectorAll('details > summary').forEach(summary=>{if(summary.querySelector('.mdna-accordion-icon'))return;const label=summary.textContent||'';const match=glyphs.find(([re])=>re.test(label));const icon=document.createElement('span');icon.className='mdna-accordion-icon';icon.setAttribute('aria-hidden','true');icon.textContent=match?match[1]:'✦';summary.prepend(icon);});})();
</script>
"""
dirs=[root,root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]

tablet_css="""
<style id="stage349-tablet-responsive-workspace">
/* Stage349: align tablet with the current two-screen production interface.
   Keep the same navigation and active-panel behaviour as the phone UI;
   use tablet width for breathing room, not a legacy permanent sidebar. */
@media (min-width: 760px) and (max-width: 1179px) {
  .app {
    display:flex!important; flex-direction:column!important;
    width:min(100%,1120px)!important; max-width:1120px!important;
    margin-inline:auto!important; padding:20px clamp(18px,3vw,34px) 36px!important;
    gap:0!important; align-items:stretch!important;
  }
  .app > .top,.app > .production-mode-tabs,.app > .hero,
  .app > .mobile-tabs,.app > #dnaPanel,.app > #generatorPanel,
  .app > #resultsPanel,.app > .footer {
    width:100%!important; min-width:0!important; max-width:100%!important;
    grid-area:auto!important; grid-column:auto!important; grid-row:auto!important;
  }
  .app > .top { display:flex; align-items:center; flex-wrap:wrap; gap:12px; }
  .app > .production-mode-tabs {
    display:flex!important; flex-wrap:wrap; justify-content:center;
    gap:10px; margin:12px 0 16px;
  }
  .app > .hero { margin:0 0 16px; }
  .app > .mobile-tabs {
    display:grid!important; position:sticky!important; top:0!important; z-index:40;
    grid-template-columns:repeat(2,minmax(0,1fr)); gap:10px;
    margin:0 0 16px!important; padding:8px 0!important;
    background:var(--page-bg, #0b1020)!important; backdrop-filter:blur(14px);
  }
  .mobile-tab {
    width:100%!important; min-width:0!important; min-height:52px!important;
    padding:12px 14px!important; text-align:center!important;
    white-space:normal!important; overflow-wrap:anywhere; line-height:1.25;
    font-size:clamp(12px,1.35vw,14px)!important; touch-action:manipulation;
  }
  .app > #dnaPanel,.app > #generatorPanel,.app > #resultsPanel {
    display:none!important; min-width:0!important; overflow:visible!important;
  }
  .app > #dnaPanel.active,.app > #generatorPanel.active,.app > #resultsPanel.active {
    display:block!important; animation:panelIn .18s ease-out;
  }
  /* Traditional mode intentionally opens DNA and generator together. */
  body[data-production-mode="traditional"] .app > #dnaPanel.active,
  body[data-production-mode="traditional"] .app > #generatorPanel.active {
    display:block!important;
  }
  .tab-panel,.tab-panel.active { min-width:0!important; max-width:100%!important; }
  .section,.output-card,.field,.grid,.choice-grid,.creative-grid,
  .split-outputs,.production-profile-card,.compatibility-panel {
    min-width:0!important; max-width:100%;
  }
  .field input,.field select,.field textarea,.result-editor {
    box-sizing:border-box!important; min-width:0!important; max-width:100%!important;
    font-size:15px;
  }
  .grid,.grid.three,.choice-grid,.creative-grid {
    grid-template-columns:repeat(2,minmax(0,1fr))!important;
  }
  .split-outputs { grid-template-columns:minmax(0,1fr)!important; gap:14px; }
  .result-editor { min-height:300px!important; }
  .settings-drawer {
    width:min(480px,calc(100vw - 36px))!important;
    max-width:calc(100vw - 36px)!important; max-height:calc(100dvh - 32px);
    overflow-y:auto; overscroll-behavior:contain;
  }
  details,details>summary { min-width:0; }
  details>summary { white-space:normal; overflow-wrap:anywhere; }
}
@media (min-width: 980px) and (max-width: 1179px) and (orientation:landscape) {
  .app { width:min(100%,1160px)!important; }
  .app > #generatorPanel.active {
    display:grid!important; grid-template-columns:repeat(2,minmax(0,1fr));
    align-items:start; gap:14px;
  }
  .app > #generatorPanel.active > .quick-ai,
  .app > #generatorPanel.active > #smartProductionModePanel,
  .app > #generatorPanel.active > .shared-production-settings {
    grid-column:1/-1;
  }
  .app > #resultsPanel.active .split-outputs {
    grid-template-columns:repeat(2,minmax(0,1fr))!important;
  }
  .app > #resultsPanel.active .result-editor { min-height:340px!important; }
}
@media (min-width: 760px) and (max-width: 979px) and (orientation:landscape) {
  .app { width:min(100%,900px)!important; }
  .app > #resultsPanel.active .split-outputs { grid-template-columns:1fr!important; }
}
@media (min-width: 760px) and (max-width: 1179px) and (orientation:portrait) {
  .app { width:min(100%,860px)!important; }
  .app > #generatorPanel.active { display:block!important; }
  .app > #resultsPanel.active .split-outputs { grid-template-columns:1fr!important; }
}
</style>
"""

for d in dirs:
 f=d/"index.html"; t=f.read_text()
 if 'id="stage349-accordion-icons"' not in t:
  t=t.replace("</body>",icons+"\n</body>",1) if "</body>" in t else t+icons
 if 'id="stage349-tablet-responsive-workspace"' not in t:
  t=t.replace("</body>",tablet_css+"\n</body>",1) if "</body>" in t else t+tablet_css
 if old_label not in t: raise SystemExit(f"Stage348 label missing: {f}")
 f.write_text(t.replace(old_label,new_label,1))

for d in dirs:
 if d==root: continue
 for name in ["app.js","dynamic-production-intelligence-engine.js","lyrics-coherence-engine.js"]: shutil.copy2(root/name,d/name)

gradle=root/"android-wrapper/app/build.gradle.kts"; g=gradle.read_text()
if g.count("versionCode = 187")!=1 or g.count('versionName = "8.5.87"')!=1: raise SystemExit("Unexpected Stage348 Gradle identity")
gradle.write_text(g.replace("versionCode = 187","versionCode = 188",1).replace('versionName = "8.5.87"','versionName = "8.5.88"',1))
manifest_paths=sorted(x for x in root.rglob("BUILD_MANIFEST.json") if not any(z in {".gradle","build","node_modules","checkpoints"} for z in x.parts))
if len(manifest_paths)<5: raise SystemExit(f"Expected mirrored manifests, found {len(manifest_paths)}")
for f in manifest_paths:
 m=json.loads(f.read_text()); ident=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
 if ident!=old: raise SystemExit(f"Unexpected manifest identity {ident}: {f}")
 m["stage"]=349; m["version"]="8.5.88"; m["phase_label"]="Stage349 targeted stability patch: genre-aware production filtering, context-safe lyric suggestions, yellow highlights and subtle accordion icons"
 m.setdefault("android",{}).update(version_code=188,version_name="8.5.88",target_version_name="8.5.88",configured_version_name="8.5.88")
 m.setdefault("changes",[]).append("Stage349: targeted fixes only; Stage347/348 functionality and tablet workspace preserved.")
 m["stage349_targeted_stability"]={"stage347_348_features_preserved":True,"primary_genre_production_filter":True,"lyric_suggestion_yellow_highlight":True,"story_meaning_atmosphere_preservation_gate":True,"accordion_title_icons":True,"tablet_layout_changed":True,"tablet_workspace":"current two-screen UI; active-panel navigation; portrait/landscape responsive; traditional DNA workspace retained","new_audit_engine":False,"additional_gemini_calls":0,"backend_changed":False,"render_deployed":False}
 f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")
pkgp=root/"BUILD_PACKAGE_MANIFEST_STAGE348.json"; pkg=json.loads(pkgp.read_text())
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=old: raise SystemExit("Unexpected Stage348 package manifest")
pkg["package_stage"]=349;pkg["application_version"]="8.5.88";pkg["android_version_code"]=188
pkg["release_change"]="Targeted stability patch; Stage347/348 features preserved."
pkg["stage349_targeted_stability"]={"primary_genre_production_filter":True,"lyric_suggestion_highlights":"yellow; source lyrics unchanged","semantic_preservation_gate":True,"accordion_icons":"small, title-coloured, decorative","tablet_workspace":"preserved unchanged","new_audit_engine":False,"additional_gemini_calls":0,"backend_changed":False,"render_deployed":False}
newpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE349.json";newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
for d in dirs:
 if d==root: continue
 shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json");shutil.copy2(newpkg,d/newpkg.name)
shutil.copy2(root/"BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(newpkg,root/"android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE349.json")
for d in dirs:
 m=json.loads((d/"BUILD_MANIFEST.json").read_text())
 assert (m["stage"],m["version"],m["android"]["version_code"])==new
 assert new_label in (d/"index.html").read_text()
assert 'applicationId = "com.songdna.studio"' in gradle.read_text()
assert "versionCode = 188" in gradle.read_text() and 'versionName = "8.5.88"' in gradle.read_text()
print("PASS Stage349 targeted stability patch: 8.5.88 / versionCode 188")
