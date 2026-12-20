#!/usr/bin/env python3
"""Stage354: simplify fusion controls without removing production behavior."""
from pathlib import Path
import json, shutil, sys

root=Path(sys.argv[1]).resolve()
mirrors=[root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]
def once(s,a,b,label):
    n=s.count(a)
    if n!=1: raise SystemExit(f"{label}: expected one anchor, found {n}")
    return s.replace(a,b,1)

html_paths=[root/"index.html",*[d/"index.html" for d in mirrors]]
for p in html_paths:
    s=p.read_text(encoding="utf-8")
    s=once(s,'<div class="grid"><div class="field"><label>Füzyon</label><select id="fusion"></select></div><div class="field"><label>Enerji</label><select id="energy"></select></div></div>','<div class="grid"><div class="field"><label>Füzyon türü</label><select id="fusion"></select><div class="sub">Ana müzik türünü korur; seçtiğin füzyon yalnızca tamamlayıcı müzikal özellikler ekler.</div></div><div class="field"><label>Enerji</label><select id="energy"></select></div></div>',f"fusion and energy controls: {p}")
    s=once(s,'<div class="grid"><div class="field"><label>İkincil Music DNA</label><select id="fusionSecondary"><option value="">İkincil DNA seçme</option></select></div><div class="field"><label>Füzyon yoğunluğu</label><select id="fusionIntensity">','<div hidden id="stage354LegacyFusionCompatibility"><select id="fusionSecondary"><option value="">İkincil DNA seçme</option></select></div><div class="field"><label>Füzyon yoğunluğu</label><select id="fusionIntensity">',f"legacy selector: {p}")
    s=once(s,'<summary><span class="advanced-title">✦ Experimental Fusion Lab</span><span class="advanced-hint">İkincil tür ve katmanları tasarla</span></summary>','<summary><span class="advanced-title">✦ Füzyon ve ek katmanlar</span><span class="advanced-hint">İsteğe bağlı ses katmanları</span></summary>',f"fusion lab title: {p}")
    s=once(s,'<div class="field"><label>İkincil tür hangi katmana etki etsin?</label><select id="fusionRole">','<div class="field"><label>Füzyonun etkisi</label><select id="fusionRole">',f"fusion role: {p}")
    s=once(s,'<p class="sub">Ana Music DNA her zaman ana kimlik olarak korunur. İkincil DNA yalnızca seçtiğin katmana eklenir. Bu deneysel kombinasyon üretimi engellemez.</p>','<p class="sub">Ana müzik türü ana kimlik olarak kalır. Füzyon seçimi yalnızca belirlediğin müzikal katmana katkı verir; üretimi engellemez.</p>',f"fusion explanation: {p}")
    p.write_text(s,encoding="utf-8")

p=root/"app.js"; s=p.read_text(encoding="utf-8")
s=once(s,"baseContext.fusionProfile=buildFusionProfile(d[0],$('fusionSecondary')?.selectedOptions?.[0]?.textContent||'', $('fusionRole')?.value||'balanced', $('fusionIntensity')?.value||'balanced', $('fusionNotes')?.value||'');","baseContext.fusionProfile=buildFusionProfile(d[0],baseContext.fusion||'', $('fusionRole')?.value||'balanced', $('fusionIntensity')?.value||'balanced', $('fusionNotes')?.value||'');","visible fusion source")
s=once(s,"  const secondaryProfile=profileByName(secondarySelect?.selectedOptions?.[0]?.textContent);\n  const helperProfile=profileByName(helperSelect.selectedOptions?.[0]?.textContent);","  const fusionName=c.fusionProfile?.active?String(c.fusionProfile.secondary||'').trim():'';\n  const legacySecondaryProfile=profileByName(secondarySelect?.selectedOptions?.[0]?.textContent);\n  const secondaryProfile=fusionName?profileByName(fusionName):legacySecondaryProfile;\n  const helperProfile=profileByName(helperSelect.selectedOptions?.[0]?.textContent);","fusion layer resolution")
s=once(s,"  const secondaryLayer=layerFromProfile(secondaryProfile,{promptText:[secondaryProfile?.prompt_guidance,secondaryProfile?.arrangement_guidance,c.fusionProfile?.promptText].filter(Boolean).join(' ')});","  const secondaryLayer=secondaryProfile\n   ?layerFromProfile(secondaryProfile,{promptText:[secondaryProfile?.prompt_guidance,secondaryProfile?.arrangement_guidance,c.fusionProfile?.promptText].filter(Boolean).join(' ')})\n   :fusionName?({id:'FUSION-'+fusionName.toUpperCase().replace(/[^A-Z0-9]+/g,'-'),name:fusionName,family:fusionName,promptText:[c.fusionProfile?.promptText,'Selected fusion identity: '+fusionName+'. Add only compatible musical characteristics; retain the primary Music DNA as the structural and stylistic anchor.'].filter(Boolean).join(' '),elements:[fusionName,'optional genre fusion'],musicalTraits:[],genreTags:[fusionName.toLowerCase()],arrangementGuidance:c.fusionProfile?.promptText||'',source:'visible-fusion-selector'}):layerFromProfile(legacySecondaryProfile);","fusion planner")
s=once(s," secondarySelect?.addEventListener('change',()=>{const old=helperSelect.value;refreshHelper();if(old&&old===secondarySelect.value)helperSelect.value='';});\n helperSelect.addEventListener('change',()=>{if(helperSelect.value&&helperSelect.value===secondarySelect?.value){helperSelect.value='';const status=document.getElementById('aiStatus');if(status)status.textContent='Aynı Music DNA iki farklı katmanda tekrar seçilemez.';}});"," secondarySelect?.addEventListener('change',()=>{const old=helperSelect.value;refreshHelper();if(old&&old===secondarySelect.value)helperSelect.value='';});\n document.getElementById('fusion')?.addEventListener('change',()=>{if(secondarySelect)secondarySelect.value='';});\n helperSelect.addEventListener('change',()=>{if(helperSelect.value&&helperSelect.value===secondarySelect?.value){helperSelect.value='';const status=document.getElementById('aiStatus');if(status)status.textContent='Aynı Music DNA iki farklı katmanda tekrar seçilemez.';}});","clear legacy selection on fusion change")
p.write_text(s,encoding="utf-8")

p=root/"interface-localization.js"; s=p.read_text(encoding="utf-8")
insert="""Object.assign(DIRECT_UI_TRANSLATIONS.en, {
 'Füzyon türü':'Fusion type','Füzyon':'Fusion','Füzyonun etkisi':'Fusion role',
 'Füzyon ve ek katmanlar':'Fusion and additional layers','İsteğe bağlı ses katmanları':'Optional sound layers',
 'Ana müzik türünü korur; seçtiğin füzyon yalnızca tamamlayıcı müzikal özellikler ekler.':'Keeps the primary genre intact; the selected fusion adds only complementary musical characteristics.',
 'Ana müzik türü ana kimlik olarak kalır. Füzyon seçimi yalnızca belirlediğin müzikal katmana katkı verir; üretimi engellemez.':'The primary genre remains the core identity. Fusion contributes only to the selected musical layer and does not block generation.',
 'Füzyon yoğunluğu':'Fusion intensity','Enerji':'Energy'
});

"""
s=once(s,"function translateAdlibFunctionLabel(english,locale){",insert+"function translateAdlibFunctionLabel(english,locale){","English UI translations")
p.write_text(s,encoding="utf-8")

for d in mirrors:
    for name in ["app.js","interface-localization.js"]: shutil.copy2(root/name,d/name)

old="8.5.92 · Stage353 · Build 192"; new="8.5.93 · Stage354 · Build 193"
for p in html_paths: p.write_text(once(p.read_text(encoding="utf-8"),old,new,"release identity"))
g=root/"android-wrapper/app/build.gradle.kts"; t=g.read_text(encoding="utf-8")
t=once(t,"versionCode = 192","versionCode = 193","versionCode")
t=once(t,'versionName = "8.5.92"','versionName = "8.5.93"',"versionName"); g.write_text(t,encoding="utf-8")

for p in sorted(x for x in root.rglob("BUILD_MANIFEST.json") if not any(z in {".gradle","build","node_modules","checkpoints"} for z in x.parts)):
    m=json.loads(p.read_text(encoding="utf-8"))
    ident=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
    if ident!=(353,"8.5.92",192): raise SystemExit(f"Unexpected manifest identity {ident}: {p}")
    m["stage"],m["version"]=354,"8.5.93"
    m["phase_label"]="Stage354: simplify fusion selection; preserve primary Music DNA, energy, auxiliary production and existing Gemini flow"
    m.setdefault("android",{}).update(version_code=193,version_name="8.5.93",target_version_name="8.5.93",configured_version_name="8.5.93")
    m.setdefault("changes",[]).append("Stage354: replace the visible secondary full Music DNA selector with the existing single fusion selector; route fusion through the existing secondary production layer; retain hidden legacy compatibility, energy, fusion role/intensity/notes and auxiliary production.")
    m["stage354_ui_simplification"]={"primary_music_dna_preserved":True,"energy_selector_preserved":True,"single_visible_fusion_selector":True,"secondary_full_music_dna_selector_hidden":True,"legacy_secondary_state_compatibility":True,"fusion_routes_through_existing_three_layer_orchestrator":True,"auxiliary_production_preserved":True,"gemini_command_order_changed":False,"additional_gemini_requests":0,"backend_api_changed":False,"traditional_region_form_routing_preserved":True,"turkish_english_fusion_labels_localized":True}
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

pkg=json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE353.json").read_text(encoding="utf-8"))
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=(353,"8.5.92",192): raise SystemExit("Unexpected Stage353 package manifest")
pkg["package_stage"],pkg["application_version"],pkg["android_version_code"]=354,"8.5.93",193
pkg["release_change"]="Stage354: simplify music identity controls to primary genre + energy + one visible fusion selector while preserving the existing fusion and auxiliary production engines."
pkg["stage354_ui_simplification"]={"primary_music_dna_preserved":True,"energy_selector_preserved":True,"single_visible_fusion_selector":True,"secondary_full_music_dna_selector_hidden":True,"legacy_secondary_state_compatibility":True,"fusion_routes_through_existing_three_layer_orchestrator":True,"auxiliary_production_preserved":True,"gemini_command_order_changed":False,"additional_gemini_requests":0,"backend_api_changed":False}
newpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE354.json"; newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for d in [*mirrors,root/"android-wrapper"]:
    shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json"); shutil.copy2(newpkg,d/newpkg.name)
print("PASS Stage354: one visible fusion selector; primary DNA, energy, legacy compatibility and helper layer preserved; 8.5.93 / 193 synchronized.")
