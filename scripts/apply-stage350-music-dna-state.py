#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys
root=Path(sys.argv[1]).resolve()
OLD=(349,"8.5.88",188)
NEW=(350,"8.5.89",189)
OLD_LABEL="8.5.88 · Stage349 · Build 188"
NEW_LABEL="8.5.89 · Stage350 · Build 189"

def once(text, old, new, label):
    n=text.count(old)
    if n != 1:
        raise SystemExit(f"{label}: expected one anchor, found {n}")
    return text.replace(old,new,1)

# Music DNA list stability and per-domain selection recovery.
p=root/"app.js"
s=p.read_text()
s=once(s,
" const selectedDomain=()=>({traditional:traditionalToggle.checked,modern:modernToggle.checked});",
""" const selectedDomain=()=>({traditional:traditionalToggle.checked,modern:modernToggle.checked});
 const MAIN_SELECTIONS_KEY='songdna_main_music_dna_by_domain_v1';
 let rememberedMain={traditional:null,modern:null};
 try{const saved=JSON.parse(localStorage.getItem(MAIN_SELECTIONS_KEY)||'{}');if(saved&&typeof saved==='object')rememberedMain={traditional:saved.traditional||null,modern:saved.modern||null};}catch(_){}
 let explicitNoMain=false;
 const persistMainSelections=()=>{try{localStorage.setItem(MAIN_SELECTIONS_KEY,JSON.stringify(rememberedMain));}catch(_){}};
 const rememberMain=index=>{if(index==null||String(index)===''||String(index)==='none')return;const i=Number(index);if(!Number.isInteger(i)||i<0||i>=dna.length)return;const domain=songDnaDomainForIndex(i);if(domain!=='traditional'&&domain!=='modern')return;rememberedMain[domain]=idForIndex(i)||String(i);persistMainSelections();};
 const rememberedIndex=domain=>{const saved=rememberedMain[domain];if(saved==null)return -1;const byId=dna.findIndex((item,i)=>idForIndex(i)===saved);if(byId>=0&&allowed(byId))return byId;const byIndex=Number(saved);return Number.isInteger(byIndex)&&byIndex>=0&&byIndex<dna.length&&allowed(byIndex)?byIndex:-1;};
 const preferredEnabledDomain=preferred=>{if(preferred==='traditional'&&traditionalToggle.checked)return 'traditional';if(preferred==='modern'&&modernToggle.checked)return 'modern';if(document.body?.dataset?.productionMode==='traditional'&&traditionalToggle.checked)return 'traditional';if(document.body?.dataset?.productionMode==='modern'&&modernToggle.checked)return 'modern';return traditionalToggle.checked?'traditional':modernToggle.checked?'modern':'unknown';};""",
"main Music DNA memory helpers")
s=once(s,
" const refresh=({userChange=false}={})=>{\n  const previousMain=main.value;",
" const refresh=({userChange=false,preferredDomain=null}={})=>{\n  const previousMain=main.value;\n  if(previousMain!==''&&previousMain!=='none')rememberMain(previousMain);",
"main Music DNA refresh signature")
s=once(s,
"  if(Array.from(main.options).some(o=>o.value===previousMain))main.value=previousMain;\n  else main.value='';",
"""  const previousDomain=previousMain!==''&&previousMain!=='none'?songDnaDomainForIndex(Number(previousMain)):'unknown';
  if(Array.from(main.options).some(o=>o.value===previousMain)&&(!preferredDomain||previousDomain===preferredDomain))main.value=previousMain;
  else if(!preferredDomain&&previousMain==='')main.value='';
  else {
   const target=preferredEnabledDomain(preferredDomain);
   const remembered=target!=='unknown'?rememberedIndex(target):-1;
   const firstForTarget=Array.from(main.options).find(o=>o.value!==''&&songDnaDomainForIndex(Number(o.value))===target);
   const firstAvailable=Array.from(main.options).find(o=>o.value!=='');
   const fallback=remembered>=0?remembered:Number(firstForTarget?.value??firstAvailable?.value??-1);
   main.value=!explicitNoMain&&Number.isInteger(fallback)&&fallback>=0?String(fallback):'';
  }
  if(main.value!=='')rememberMain(main.value);
  if(previousMain!==main.value)main.dispatchEvent(new Event('change',{bubbles:true}));""",
"main Music DNA restore selection")
s=once(s,
" main.addEventListener('change',()=>{optionsFor(secondary,true,'Yok · İkincil katman kullanma');optionsFor(helper,true,'Yok · Yardımcı katman kullanma');});",
""" if(!traditionalToggle.checked&&!modernToggle.checked){const recoveryDomain=document.body?.dataset?.productionMode==='traditional'?'traditional':'modern';if(recoveryDomain==='traditional'){traditionalToggle.checked=true;localStorage.setItem('songdna_domain_traditional','true');}else{modernToggle.checked=true;localStorage.setItem('songdna_domain_modern','true');}}
 main.addEventListener('change',()=>{explicitNoMain=main.value==='';if(main.value!=='')rememberMain(main.value);optionsFor(secondary,true,'Yok · İkincil katman kullanma');optionsFor(helper,true,'Yok · Yardımcı katman kullanma');});""",
"main Music DNA selection tracking")
s=once(s,
" const refreshDomainWithoutClosingAccordion=()=>{const wasOpen=!!sharedSettingsAccordion?.open;refresh({userChange:true});if(wasOpen&&sharedSettingsAccordion)sharedSettingsAccordion.open=true;};\n traditionalToggle.addEventListener('change',()=>{localStorage.setItem('songdna_domain_traditional',String(traditionalToggle.checked));refreshDomainWithoutClosingAccordion();});\n modernToggle.addEventListener('change',()=>{localStorage.setItem('songdna_domain_modern',String(modernToggle.checked));refreshDomainWithoutClosingAccordion();});",
""" const refreshDomainWithoutClosingAccordion=preferred=>{const wasOpen=!!sharedSettingsAccordion?.open;refresh({userChange:true,preferredDomain:preferred});if(wasOpen&&sharedSettingsAccordion)sharedSettingsAccordion.open=true;};
 const onDomainToggle=(domain,toggle)=>{
  if(!traditionalToggle.checked&&!modernToggle.checked){toggle.checked=true;localStorage.setItem(domain==='traditional'?'songdna_domain_traditional':'songdna_domain_modern','true');if(status)status.textContent=ui('En az bir müzik alanı açık kalmalı. Son açık alan kapatılamaz.','At least one music domain must remain enabled. The last enabled domain cannot be turned off.');refreshDomainWithoutClosingAccordion(domain);return;}
  localStorage.setItem(domain==='traditional'?'songdna_domain_traditional':'songdna_domain_modern',String(toggle.checked));
  refreshDomainWithoutClosingAccordion(toggle.checked?domain:(domain==='traditional'?'modern':'traditional'));
 };
 traditionalToggle.addEventListener('change',()=>onDomainToggle('traditional',traditionalToggle));
 modernToggle.addEventListener('change',()=>onDomainToggle('modern',modernToggle));
 const ensureDomainEnabled=domain=>{
  if(domain!=='traditional'&&domain!=='modern')return false;
  const toggle=domain==='traditional'?traditionalToggle:modernToggle;
  if(!toggle.checked){toggle.checked=true;localStorage.setItem(domain==='traditional'?'songdna_domain_traditional':'songdna_domain_modern','true');}
  refresh({preferredDomain:domain});
  return true;
 };
 globalThis.SongDnaMusicDomainState={version:'1.0',ensureDomainEnabled,refresh,rememberMain,rememberedMain,atLeastOneDomainRequired:true,mainSelectionRestoredPerDomain:true};""",
"music domain switch recovery")
p.write_text(s)

# Category reset and stale state hardening.
p=root/"stage295-production-state.js"
s=p.read_text()
s=once(s,
"  'productionTechniqueMode','techniqueDNA','productionArrangementMode','productionVariantQuick','sectionArrangementMode',",
"  'smartProductionMode','dynamicProductionApproach','productionTechniqueMode','techniqueDNA','productionArrangementMode','productionVariantQuick','sectionArrangementMode',",
"category state coverage")
s=once(s,
"  if(dna&&typeof root.songDnaDomainForIndex==='function')return root.songDnaDomainForIndex(Number(dna.value));",
"""  if(dna&&dna.value!==''&&dna.value!=='none'&&Number.isInteger(Number(dna.value))&&typeof root.songDnaDomainForIndex==='function')return root.songDnaDomainForIndex(Number(dna.value));
  const mode=String(doc.body?.dataset?.productionMode||'').toLowerCase();
  if(mode==='traditional'||mode==='modern')return mode;
  const traditional=$('traditionalMusicEnabled'),modern=$('modernMusicEnabled');
  if(traditional?.checked&&!modern?.checked)return 'traditional';
  if(modern?.checked&&!traditional?.checked)return 'modern';
  return 'unknown';""",
"empty main Music DNA domain guard")
s=once(s,
" function clearValue(id){const el=$(id);if(!el)return false;el.value='';return true;}",
" function clearValue(id){const el=$(id);if(!el)return false;el.value='';if(typeof el.dispatchEvent==='function')el.dispatchEvent(new root.Event('input',{bubbles:true}));fire(id);return true;}",
"clear input change propagation")
s=once(s,
"  if(!p)return {ok:false,reason:'NO_PRIMARY_PROFILE'};",
"",
"allow reset without primary profile")
s=once(s,
"  const id=p.id||'base';",
"  const id=p?.id||'base';",
"reset base profile id")
s=once(s,
"productionVariantQuick:'balanced',\n   productionVariantQuick:'balanced',",
"productionVariantQuick:'balanced',",
"duplicate default cleanup")
s=once(s,
"root.SongDnaProductionDefaults={version:'1.1',activeDomain,reset,onMusicDnaChange,captureSettings,applyDomainState,manualOverridesRemainWithinSmartProduction:true,categoryScopedReset:true,categorySettingsIndependent:true,preservesPrimaryMusicDna:true,preservesStory:true};",
"root.SongDnaProductionDefaults={version:'1.3',activeDomain,reset,onMusicDnaChange,captureSettings,applyDomainState,manualOverridesRemainWithinSmartProduction:true,categoryScopedReset:true,categorySettingsIndependent:true,preservesPrimaryMusicDna:true,preservesStory:true,emptyPrimaryDomain:'unknown',clearedInputsDispatchChange:true,smartProductionModeCategoryScoped:true,resetWorksWithoutPrimaryMusicDna:true,resetInputEvents:'input+change'};",
"production defaults API version")
p.write_text(s)

# Add prompt engines after the existing Stage295 script; preserve all current output and workflow logic.
html_paths=[
 root/"index.html",root/"www/index.html",
 root/"android-wrapper/app/src/main/assets/index.html",
 root/"android-wrapper/app/src/main/assets/www/index.html",
 root/"android-wrapper/app/src/main/assets-runtime/www/index.html"
]
for f in html_paths:
    t=f.read_text()
    anchor='<script src="stage295-production-state.js" defer></script>'
    if t.count(anchor)!=1:
        raise SystemExit(f"Stage295 script anchor missing or duplicated: {f}")
    t=t.replace(anchor,anchor+'\n<script src="genre-lyric-standard-engine.js" defer></script><script src="stage350-lyrics-integration.js" defer></script><script src="stage350-music-dna-mode-bridge.js" defer></script>',1)
    if OLD_LABEL not in t:
        raise SystemExit(f"Stage349 release label missing: {f}")
    f.write_text(t.replace(OLD_LABEL,NEW_LABEL,1))

for d in [root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]:
    for name in ["app.js","stage295-production-state.js","genre-lyric-standard-engine.js","stage350-lyrics-integration.js","stage350-music-dna-mode-bridge.js"]:
        shutil.copy2(root/name,d/name)

# Release identity and mirrored manifests.
manifest_paths=sorted(x for x in root.rglob("BUILD_MANIFEST.json") if not any(z in {".gradle","build","node_modules","checkpoints"} for z in x.parts))
if len(manifest_paths)<5:
    raise SystemExit(f"Expected mirrored manifests, found {len(manifest_paths)}")
m=json.loads((root/"BUILD_MANIFEST.json").read_text())
ident=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
if ident!=OLD:
    raise SystemExit(f"Unexpected Stage349 manifest identity: {ident}")
m["stage"]=350
m["version"]="8.5.89"
m["phase_label"]="Stage350: per-domain Music DNA selection recovery, category reset propagation and genre-aware lyric standards"
m.setdefault("android",{}).update(version_code=189,version_name="8.5.89",target_version_name="8.5.89",configured_version_name="8.5.89")
m.setdefault("changes",[]).append("Stage350: restore per-domain primary Music DNA selection, require at least one enabled domain, make workspace tabs enable their matching domain, harden category reset propagation, and apply universal plus genre-specific lyric standards in the existing single Lyrics request.")
m["stage350_music_dna_and_lyrics"]={"per_domain_main_music_dna_memory":True,"at_least_one_domain_required":True,"workspace_tab_enables_matching_domain":True,"category_scoped_smart_production_mode":True,"reset_clear_events_dispatched":True,"primary_music_dna_preserved_on_reset":True,"story_brief_preserved_on_reset":True,"universal_lyric_standard":"Evrensel Doğal Söz Yazım Standardı","genre_specific_lyric_profiles":True,"lyrics_only_prompt_integration":True,"additional_gemini_calls":0,"styles_audit_command_unchanged":True,"backend_changed":False,"render_deployed":False}
(root/"BUILD_MANIFEST.json").write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")
for f in manifest_paths:
    if f != root/"BUILD_MANIFEST.json":
        shutil.copy2(root/"BUILD_MANIFEST.json",f)
pkg=json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE349.json").read_text())
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=OLD:
    raise SystemExit("Unexpected Stage349 package manifest")
pkg["package_stage"]=350
pkg["application_version"]="8.5.89"
pkg["android_version_code"]=189
pkg["release_change"]="Music DNA domain selection recovery, category reset propagation, and genre-aware lyric standards."
pkg["stage350_music_dna_and_lyrics"]={"per_domain_main_music_dna_memory":True,"at_least_one_domain_required":True,"workspace_tab_enables_matching_domain":True,"category_scoped_smart_production_mode":True,"reset_clear_events_dispatched":True,"universal_lyric_standard":"Evrensel Doğal Söz Yazım Standardı","genre_specific_lyric_profiles":True,"lyrics_only_prompt_integration":True,"additional_gemini_calls":0,"styles_audit_command_unchanged":True,"backend_changed":False,"render_deployed":False}
newpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE350.json"
newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
for d in [root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]:
    shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json")
    shutil.copy2(newpkg,d/newpkg.name)
shutil.copy2(root/"BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(newpkg,root/"android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE350.json")
gradle=root/"android-wrapper/app/build.gradle.kts"
g=gradle.read_text()
if g.count("versionCode = 188")!=1 or g.count('versionName = "8.5.88"')!=1:
    raise SystemExit("Unexpected Stage349 Gradle identity")
gradle.write_text(g.replace("versionCode = 188","versionCode = 189",1).replace('versionName = "8.5.88"','versionName = "8.5.89"',1))
for f in html_paths:
    t=f.read_text()
    assert NEW_LABEL in t and "genre-lyric-standard-engine.js" in t and "stage350-music-dna-mode-bridge.js" in t
assert "versionCode = 189" in gradle.read_text()
assert 'versionName = "8.5.89"' in gradle.read_text()
print("PASS Stage350 patch: 8.5.89 / versionCode 189")
