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
    s=once(s,'<div class="grid"><div class="field"><label>Füzyon</label><select id="fusion"></select></div><div class="field"><label>Enerji</label><select id="energy"></select></div></div>','<div class="grid"><div class="field"><label>Füzyon türü</label><select id="fusion"></select><div class="sub">Ana müzik türünü korur; seçtiğin füzyon yalnızca tamamlayıcı müzikal özellikler ekler. Müzik DNA profillerini de arayabilirsin.</div></div><div class="field"><label>Enerji</label><select id="energy"></select></div></div>',f"fusion and energy controls: {p}")
    s=once(s,'<div class="grid"><div class="field"><label>İkincil Music DNA</label><select id="fusionSecondary"><option value="">İkincil DNA seçme</option></select></div><div class="field"><label>Füzyon yoğunluğu</label><select id="fusionIntensity">','<div hidden id="stage354LegacyFusionCompatibility"><select id="fusionSecondary"><option value="">İkincil DNA seçme</option></select></div><div class="field"><label>Füzyon yoğunluğu</label><select id="fusionIntensity">',f"legacy selector: {p}")
    s=once(s,'<summary><span class="advanced-title">✦ Experimental Fusion Lab</span><span class="advanced-hint">İkincil tür ve katmanları tasarla</span></summary>','<summary><span class="advanced-title">✦ Füzyon ve ek katmanlar</span><span class="advanced-hint">İsteğe bağlı ses katmanları</span></summary>',f"fusion lab title: {p}")
    s=once(s,'<div class="field"><label>İkincil tür hangi katmana etki etsin?</label><select id="fusionRole">','<div class="field"><label>Füzyonun etkisi</label><select id="fusionRole">',f"fusion role: {p}")
    s=once(s,'<p class="sub">Ana Music DNA her zaman ana kimlik olarak korunur. İkincil DNA yalnızca seçtiğin katmana eklenir. Bu deneysel kombinasyon üretimi engellemez.</p>','<p class="sub">Ana müzik türü ana kimlik olarak kalır. Füzyon seçimi yalnızca belirlediğin müzikal katmana katkı verir; üretimi engellemez.</p>',f"fusion explanation: {p}")
    s=once(s,"</head>","<style>.sd-select-search{display:block;position:sticky;top:0;z-index:2;width:calc(100% - 12px);margin:6px;padding:10px 12px;border:1px solid var(--line);border-radius:10px;background:var(--panel2);color:var(--text);font:inherit}</style>\n</head>",f"fusion search style: {p}")
    p.write_text(s,encoding="utf-8")

p=root/"app.js"; s=p.read_text(encoding="utf-8")
s=once(s,"fusionValue=tr('fusion')==='Yok'?'':tr('fusion')","fusionValue=en('fusion')","canonical fusion value")
s=once(s,"baseContext.fusionProfile=buildFusionProfile(d[0],$('fusionSecondary')?.selectedOptions?.[0]?.textContent||'', $('fusionRole')?.value||'balanced', $('fusionIntensity')?.value||'balanced', $('fusionNotes')?.value||'');","baseContext.fusionProfile=buildFusionProfile(d[0],baseContext.fusion||'', $('fusionRole')?.value||'balanced', $('fusionIntensity')?.value||'balanced', $('fusionNotes')?.value||'');","visible fusion source")
s=once(s,"  const secondaryProfile=profileByName(secondarySelect?.selectedOptions?.[0]?.textContent);\n  const helperProfile=profileByName(helperSelect.selectedOptions?.[0]?.textContent);","  const fusionName=c.fusionProfile?.active?String(c.fusionProfile.secondary||'').trim():'';\n  const legacySecondaryProfile=profileByName(secondarySelect?.selectedOptions?.[0]?.textContent);\n  const secondaryProfile=fusionName?profileByName(fusionName):legacySecondaryProfile;\n  const helperProfile=profileByName(helperSelect.selectedOptions?.[0]?.textContent);","fusion layer resolution")
s=once(s,"  const secondaryLayer=layerFromProfile(secondaryProfile,{promptText:[secondaryProfile?.prompt_guidance,secondaryProfile?.arrangement_guidance,c.fusionProfile?.promptText].filter(Boolean).join(' ')});","  const secondaryLayer=secondaryProfile\n   ?layerFromProfile(secondaryProfile,{promptText:[secondaryProfile?.prompt_guidance,secondaryProfile?.arrangement_guidance,c.fusionProfile?.promptText].filter(Boolean).join(' ')})\n   :fusionName?({id:'FUSION-'+fusionName.toUpperCase().replace(/[^A-Z0-9]+/g,'-'),name:fusionName,family:fusionName,promptText:[c.fusionProfile?.promptText,'Selected fusion identity: '+fusionName+'. Add only compatible musical characteristics; retain the primary Music DNA as the structural and stylistic anchor.'].filter(Boolean).join(' '),elements:[fusionName,'optional genre fusion'],musicalTraits:[],genreTags:[fusionName.toLowerCase()],arrangementGuidance:c.fusionProfile?.promptText||'',source:'visible-fusion-selector'}):layerFromProfile(legacySecondaryProfile);","fusion planner")
s=once(s," secondarySelect?.addEventListener('change',()=>{const old=helperSelect.value;refreshHelper();if(old&&old===secondarySelect.value)helperSelect.value='';});\n helperSelect.addEventListener('change',()=>{if(helperSelect.value&&helperSelect.value===secondarySelect?.value){helperSelect.value='';const status=document.getElementById('aiStatus');if(status)status.textContent='Aynı Music DNA iki farklı katmanda tekrar seçilemez.';}});"," secondarySelect?.addEventListener('change',()=>{const old=helperSelect.value;refreshHelper();if(old&&old===secondarySelect.value)helperSelect.value='';});\n document.getElementById('fusion')?.addEventListener('change',()=>{if(secondarySelect)secondarySelect.value='';});\n helperSelect.addEventListener('change',()=>{if(helperSelect.value&&helperSelect.value===secondarySelect?.value){helperSelect.value='';const status=document.getElementById('aiStatus');if(status)status.textContent='Aynı Music DNA iki farklı katmanda tekrar seçilemez.';}});","clear legacy selection on fusion change")
p.write_text(s,encoding="utf-8")

# Extend the one visible fusion selector with the full Music DNA catalog.
s=once(s,
    """for(const k in L){if($(k))L[k].forEach((o,i)=>$(k).append(new Option(o[0],i)))}""",
    """const fusionCatalogNames=new Set(L.fusion.map(item=>item[1]));
const fusionProfiles=GLOBAL_MUSIC_DNA?.music_dna_profiles||[];
for(let i=0;i<dna.length;i++){
 const id=(dna[i][0].match(/MDNA-\d{3}/)||[])[0];
 const profile=id?fusionProfiles.find(item=>item.id===id):fusionProfiles[i];
 if(!profile?.name||fusionCatalogNames.has(profile.name))continue;
 const localized=localizedDnaLabel(dna[i][0]).replace(/^MDNA-\d{3}\s*[·-]\s*/,'').replace(/^\d+\s*[·-]\s*/,'');
 const prefix=currentInterfaceLocale().toLowerCase().startsWith('tr')?"Müzik DNA'sı · ":'Music DNA · ';
 L.fusion.push([prefix+localized,profile.name]);fusionCatalogNames.add(profile.name);
}
for(const k in L){if($(k))L[k].forEach((o,i)=>$(k).append(new Option(o[0],i)))}""",
    "unified searchable fusion catalog")
s=once(s,
    " const active=!!secondaryName && secondaryName!==primaryName;",
    " const normalizeIdentity=value=>String(value||'').toLocaleLowerCase('tr-TR').replace(/[^a-z0-9]+/g,'');\n const primaryKey=normalizeIdentity(primaryName),secondaryKey=normalizeIdentity(secondaryName);\n const sameIdentity=!!primaryKey&&!!secondaryKey&&(primaryKey===secondaryKey||primaryKey.includes(secondaryKey)||secondaryKey.includes(primaryKey));\n const active=!!secondaryName&&!sameIdentity;",
    "avoid duplicate primary and fusion DNA")
old_mount=""" const menu=document.createElement('div');menu.className='sd-select-menu';menu.setAttribute('role','listbox');wrap.appendChild(menu);
 function render(){menu.replaceChildren();Array.from(select.options).forEach(option=>{const item=document.createElement('button');item.type='button';item.className='sd-select-option';item.textContent=option.textContent;item.setAttribute('role','option');item.setAttribute('aria-selected',String(option.value===select.value));item.addEventListener('click',()=>{select.value=option.value;select.dispatchEvent(new Event('change',{bubbles:true}));close();});menu.appendChild(item);});caption.textContent=select.selectedOptions[0]?.textContent||'Seçim yap';}
 function close(){wrap.classList.remove('open');trigger.setAttribute('aria-expanded','false');}
 trigger.addEventListener('click',()=>{const open=!wrap.classList.contains('open');document.querySelectorAll('.sd-custom-select.open').forEach(x=>{x.classList.remove('open');x.querySelector('.sd-select-trigger')?.setAttribute('aria-expanded','false');});if(open){render();wrap.classList.add('open');trigger.setAttribute('aria-expanded','true');}});"""
new_mount=""" const menu=document.createElement('div');menu.className='sd-select-menu';menu.setAttribute('role','listbox');wrap.appendChild(menu);
 const searchInput=id==='fusion'?document.createElement('input'):null;
 if(searchInput){searchInput.type='search';searchInput.className='sd-select-search';searchInput.placeholder=interfaceText('Füzyon veya Müzik DNA profili ara');searchInput.setAttribute('aria-label',searchInput.placeholder);searchInput.addEventListener('input',render);searchInput.addEventListener('click',event=>event.stopPropagation());}
 function render(){menu.querySelectorAll('.sd-select-option').forEach(item=>item.remove());if(searchInput&&!searchInput.parentNode)menu.prepend(searchInput);const query=searchInput?.value.trim().toLocaleLowerCase(currentInterfaceLocale())||'';Array.from(select.options).filter(option=>!query||option.textContent.toLocaleLowerCase(currentInterfaceLocale()).includes(query)||option.value.toLocaleLowerCase(currentInterfaceLocale()).includes(query)).forEach(option=>{const item=document.createElement('button');item.type='button';item.className='sd-select-option';item.textContent=option.textContent;item.setAttribute('role','option');item.setAttribute('aria-selected',String(option.value===select.value));item.addEventListener('click',()=>{select.value=option.value;select.dispatchEvent(new Event('change',{bubbles:true}));close();});menu.appendChild(item);});caption.textContent=select.selectedOptions[0]?.textContent||'Seçim yap';}
 function close(){wrap.classList.remove('open');trigger.setAttribute('aria-expanded','false');}
 trigger.addEventListener('click',()=>{const open=!wrap.classList.contains('open');document.querySelectorAll('.sd-custom-select.open').forEach(x=>{x.classList.remove('open');x.querySelector('.sd-select-trigger')?.setAttribute('aria-expanded','false');});if(open){if(searchInput)searchInput.value='';render();wrap.classList.add('open');trigger.setAttribute('aria-expanded','true');}});"""
s=once(s,old_mount,new_mount,"searchable fusion dropdown")

s=once(s,
    """const refreshHelper=()=>{const chosen=helperSelect.value;helperSelect.innerHTML='<option value="">Yardımcı katman ekleme</option>';if(secondarySelect)Array.from(secondarySelect.options).forEach(o=>{if(!o.value)return;const opt=document.createElement('option');opt.value=o.value;opt.textContent=o.textContent;helperSelect.append(opt);});if(chosen&&Array.from(helperSelect.options).some(o=>o.value===chosen))helperSelect.value=chosen;};""",
    """const refreshHelper=()=>{const chosen=helperSelect.value;const fusionProfile=profileByName(en('fusion'));const primaryProfile=selectedGlobalProfile();const legacyProfile=profileByName(secondarySelect?.selectedOptions?.[0]?.textContent);helperSelect.innerHTML='<option value="">Yardımcı katman ekleme</option>';if(secondarySelect)Array.from(secondarySelect.options).forEach(o=>{if(!o.value)return;const candidate=profileByName(o.textContent);if((fusionProfile&&candidate?.id===fusionProfile.id)||(primaryProfile&&candidate?.id===primaryProfile.id)||(legacyProfile&&candidate?.id===legacyProfile.id))return;const opt=document.createElement('option');opt.value=o.value;opt.textContent=o.textContent;helperSelect.append(opt);});if(chosen&&Array.from(helperSelect.options).some(o=>o.value===chosen))helperSelect.value=chosen;};""",
    "avoid duplicate primary/fusion/helper DNA")
s=once(s,
    """document.getElementById('fusion')?.addEventListener('change',()=>{if(secondarySelect)secondarySelect.value='';});\n helperSelect.addEventListener('change',()=>{if(helperSelect.value&&helperSelect.value===secondarySelect?.value){helperSelect.value='';const status=document.getElementById('aiStatus');if(status)status.textContent='Aynı Music DNA iki farklı katmanda tekrar seçilemez.';}});""",
    """document.getElementById('dna')?.addEventListener('change',refreshHelper);\n document.getElementById('fusion')?.addEventListener('change',()=>{if(secondarySelect)secondarySelect.value='';refreshHelper();});\n helperSelect.addEventListener('change',()=>{const fusionProfile=profileByName(en('fusion'));const helperProfile=profileByName(helperSelect.selectedOptions?.[0]?.textContent);if((fusionProfile&&helperProfile&&fusionProfile.id===helperProfile.id)||(helperSelect.value&&helperSelect.value===secondarySelect?.value)){helperSelect.value='';const status=document.getElementById('aiStatus');if(status)status.textContent='Ana, füzyon ve yardımcı Music DNA katmanlarında aynı profil tekrar kullanılamaz.';}});""",
    "sync helper layer with visible fusion")

p.write_text(s,encoding="utf-8")

p=root/"interface-localization.js"; s=p.read_text(encoding="utf-8")
insert="""Object.assign(DIRECT_UI_TRANSLATIONS.en, {
 'Füzyon türü':'Fusion type','Füzyon':'Fusion','Füzyonun etkisi':'Fusion role',
 'Füzyon ve ek katmanlar':'Fusion and additional layers','İsteğe bağlı ses katmanları':'Optional sound layers',
 'Ana müzik türünü korur; seçtiğin füzyon yalnızca tamamlayıcı müzikal özellikler ekler.':'Keeps the primary genre intact; the selected fusion adds only complementary musical characteristics.',
 'Ana müzik türünü korur; seçtiğin füzyon yalnızca tamamlayıcı müzikal özellikler ekler. Müzik DNA profillerini de arayabilirsin.':'Keeps the primary genre intact; the selected fusion adds only complementary musical characteristics. You can also search Music DNA profiles.',
 'Ana müzik türü ana kimlik olarak kalır. Füzyon seçimi yalnızca belirlediğin müzikal katmana katkı verir; üretimi engellemez.':'The primary genre remains the core identity. Fusion contributes only to the selected musical layer and does not block generation.',
 'Füzyon yoğunluğu':'Fusion intensity','Enerji':'Energy','Füzyon veya Müzik DNA profili ara':'Search fusion or Music DNA profiles'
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
    m.setdefault("changes",[]).append("Stage354: merge the existing fusion presets and full Music DNA catalog into one searchable fusion selector; hide the legacy secondary selector; route fusion through the existing secondary production layer; retain hidden legacy compatibility, energy, fusion role/intensity/notes and auxiliary production.")
    m["stage354_ui_simplification"]={"primary_music_dna_preserved":True,"energy_selector_preserved":True,"single_visible_fusion_selector":True,"full_music_dna_catalog_available_in_fusion_selector":True,"fusion_selector_searchable":True,"secondary_full_music_dna_selector_hidden":True,"legacy_secondary_state_compatibility":True,"fusion_routes_through_existing_three_layer_orchestrator":True,"auxiliary_production_preserved":True,"gemini_command_order_changed":False,"additional_gemini_requests":0,"backend_api_changed":False,"traditional_region_form_routing_preserved":True,"turkish_english_fusion_labels_localized":True}
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

pkg=json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE353.json").read_text(encoding="utf-8"))
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=(353,"8.5.92",192): raise SystemExit("Unexpected Stage353 package manifest")
pkg["package_stage"],pkg["application_version"],pkg["android_version_code"]=354,"8.5.93",193
pkg["release_change"]="Stage354: simplify music identity controls to primary genre + energy + one visible fusion selector while preserving the existing fusion and auxiliary production engines."
pkg["stage354_ui_simplification"]={"primary_music_dna_preserved":True,"energy_selector_preserved":True,"single_visible_fusion_selector":True,"full_music_dna_catalog_available_in_fusion_selector":True,"fusion_selector_searchable":True,"secondary_full_music_dna_selector_hidden":True,"legacy_secondary_state_compatibility":True,"fusion_routes_through_existing_three_layer_orchestrator":True,"auxiliary_production_preserved":True,"gemini_command_order_changed":False,"additional_gemini_requests":0,"backend_api_changed":False}
newpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE354.json"; newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
for d in [*mirrors,root/"android-wrapper"]:
    shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json"); shutil.copy2(newpkg,d/newpkg.name)
commercial_test=root/"tests/test-stage348-commercial-readiness.js"
ct=commercial_test.read_text(encoding="utf-8")
ct=once(ct,
    " const isStage353=base.stage===353;\n const isStage349=base.stage===349;\n const expected={stage:isStage353?353:isStage349?349:348,version:isStage353?'8.5.92':isStage349?'8.5.88':'8.5.87',code:isStage353?192:isStage349?188:187,label:isStage353?/8\\.5\\.92 · Stage353 · Build 192/:isStage349?/8\\.5\\.88 · Stage349 · Build 188/:/8\\.5\\.87 · Stage348 · Build 187/};",
    " const isStage354=base.stage===354;\n const isStage353=base.stage===353;\n const isStage349=base.stage===349;\n const expected={stage:isStage354?354:isStage353?353:isStage349?349:348,version:isStage354?'8.5.93':isStage353?'8.5.92':isStage349?'8.5.88':'8.5.87',code:isStage354?193:isStage353?192:isStage349?188:187,label:isStage354?/8\\.5\\.93 · Stage354 · Build 193/:isStage353?/8\\.5\\.92 · Stage353 · Build 192/:isStage349?/8\\.5\\.88 · Stage349 · Build 188/:/8\\.5\\.87 · Stage348 · Build 187/};",
    "Stage354 release identity test")
commercial_test.write_text(ct,encoding="utf-8")

print("PASS Stage354: one visible fusion selector; primary DNA, energy, legacy compatibility and helper layer preserved; 8.5.93 / 193 synchronized.")
