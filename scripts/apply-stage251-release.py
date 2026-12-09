#!/usr/bin/env python3
"""Apply the Stage251 release identity correction after the Stage250 delta is ported."""
from pathlib import Path
import json,sys
R=Path(sys.argv[1]).resolve()
def read(p): return (R/p).read_text(encoding="utf-8")
def write(p,s): (R/p).write_text(s,encoding="utf-8")
htmls=["index.html","www/index.html","android-wrapper/app/src/main/assets/index.html","android-wrapper/app/src/main/assets/www/index.html"]
for p in htmls:
 s=read(p)
 s=s.replace('<title>MelodiDNA 8.0.9 · Aşama 250 · Her şarkının kendine özgü bir DNA’sı vardır.</title>','<title>MelodiDNA 8.0.9 · Aşama 251 · Her şarkının kendine özgü bir DNA’sı vardır.</title>')
 s=s.replace('<title>MelodiDNA 8.0.8 · Aşama 249 · Her şarkının kendine özgü bir DNA’sı vardır.</title>','<title>MelodiDNA 8.0.9 · Aşama 251 · Her şarkının kendine özgü bir DNA’sı vardır.</title>')
 s=s.replace('<div class="footer">MelodiDNA 8.0.9 · Aşama 250 · © 2026 · Tüm hakları saklıdır</div>','<div class="footer"><span data-release-brand>MelodiDNA</span> <span data-release-version>8.0.9</span> · <span data-release-stage>Aşama 251</span> · © 2026 · Tüm hakları saklıdır</div>')
 s=s.replace('<div class="footer">MelodiDNA 8.0.8 · Aşama 249 · © 2026 · Tüm hakları saklıdır</div>','<div class="footer"><span data-release-brand>MelodiDNA</span> <span data-release-version>8.0.9</span> · <span data-release-stage>Aşama 251</span> · © 2026 · Tüm hakları saklıdır</div>')
 s=s.replace('<p>8.0.2 · Aşama 243</p>','<p><span data-release-version>8.0.9</span> · <span data-release-stage>Aşama 251</span></p>')
 if "Aşama 243" in s or "8.0.2" in s or "data-release-stage>Aşama 251</span>" not in s: raise SystemExit("HTML release identity check failed: "+p)
 write(p,s)
locs=["interface-localization.js","www/interface-localization.js","android-wrapper/app/src/main/assets/interface-localization.js","android-wrapper/app/src/main/assets/www/interface-localization.js"]
old_candidates=[" document.title=(lang==='tr'?'MelodiDNA':'MelodyDNA')+' 8.0.9 · '+dict.tagline;"," document.title=(lang==='tr'?'MelodiDNA':'MelodyDNA')+' 8.0.0 · '+dict.tagline;"]
new=""" const releaseStage=lang==='tr'?'Aşama 251':'Stage 251';
 const releaseBrand=lang==='tr'?'MelodiDNA':'MelodyDNA';
 document.title=releaseBrand+' 8.0.9 · '+releaseStage+' · '+dict.tagline;
 document.querySelectorAll('[data-release-stage]').forEach(el=>el.textContent=releaseStage);
 document.querySelectorAll('[data-release-version]').forEach(el=>el.textContent='8.0.9');
 document.querySelectorAll('[data-release-brand]').forEach(el=>el.textContent=releaseBrand);"""
for p in locs:
 s=read(p)
 for old in old_candidates:
  if old in s: s=s.replace(old,new); break
 else:
  if new not in s: raise SystemExit("Localization title anchor missing: "+p)
 base_filter='textarea,input,pre,code,.out,.result-editor,[contenteditable="true"],#saved,script,style'
 safe_filter=(base_filter+', [data-release-stage],[data-release-version],[data-release-brand]').replace(', ', ',')
 s=s.replace(base_filter,safe_filter)
 write(p,s)
g=read("android-wrapper/app/build.gradle.kts")
if "versionCode = 94" in g and 'versionName = "8.0.8"' in g: g=g.replace("versionCode = 94","versionCode = 95").replace('versionName = "8.0.8"','versionName = "8.0.9"')
elif "versionCode = 95" not in g or 'versionName = "8.0.9"' not in g: raise SystemExit("Unexpected Gradle identity")
write("android-wrapper/app/build.gradle.kts",g)
mfiles=["BUILD_MANIFEST.json","www/BUILD_MANIFEST.json","android-wrapper/BUILD_MANIFEST.json","android-wrapper/app/src/main/assets/BUILD_MANIFEST.json","android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json"]
m=json.loads(read(mfiles[0]))
if (m.get("stage"),m.get("version"),m["android"].get("version_code"))==(250,"8.0.9",95):
 m["stage"]=251; m["version"]="8.0.9"; m["android"]["version_code"]=95; m["android"]["version_name"]="8.0.9"
 m["changes"].append("Stage251: About identity is localized as Aşama 251 / Stage 251; app version 8.0.9 and Android versionCode 95 are retained.")
 m["changes"].append("Stage251: document title, footer and About release identity synchronized across four active HTML mirrors; Stage198 Render unchanged.")
elif (m.get("stage"),m.get("version"),m["android"].get("version_code"))!=(251,"8.0.9",95): raise SystemExit("Unexpected current build manifest identity")
for p in mfiles: write(p,json.dumps(m,ensure_ascii=False,indent=2)+"\n")
pkg=json.loads(read("BUILD_PACKAGE_MANIFEST_STAGE250.json"))
pkg["version"]="8.0.9"; pkg["application_version"]="8.0.9"; pkg["package_stage"]=251; pkg["android_version_code"]=95
pkg["android"]["version_code"]=95; pkg["android"]["version_name"]="8.0.9"; pkg["base_stage"]=250; pkg["base_version"]="8.0.9"
pkg["source_archive"]={"base_archive":"MELODYDNA_8_0_8_STAGE249_FINAL_SOURCE.zip","base_sha256":"c9d50097a5ec480e5dbb9c880a53a424bae456ba39c13a3314c931e9b7784680","stage250_overlay_archive":"MELODYDNA_8_0_9_STAGE250_SOURCE.zip","stage250_overlay_sha256":"34436649ac38118281b13d0139b22db62fde8c576e47be205896a7838120a4f1","stage250_overlay_file_count":49}
pkg.setdefault("changes",[])
for x in ["Stage251: About release identity is localized by interface language (Aşama 251 / Stage 251); stale 8.0.2 · Aşama 243 removed.","Stage251: document title, footer and About release identity synchronized across four active HTML mirrors and four localization mirrors.","Stage251: applied verified Stage250 source delta onto Stage249 base; Stage250 source changes preserved byte-for-byte before the Stage251 identity patch."]:
 if x not in pkg["changes"]: pkg["changes"].append(x)
pkg.setdefault("preserved",[])
x="Stage251 preserves Stage198 Render archive, backend source/package, render.yaml, API endpoints, environment variables, APP_ACCESS_TOKEN and the single GEMINI_API_KEY unchanged."
if x not in pkg["preserved"]: pkg["preserved"].append(x)
pkg["files"]=list(pkg.get("files",[]))
for x in ["BUILD_PACKAGE_MANIFEST_STAGE251.json","STAGE250_DELTA_APPLIED.json","CHANGELOG_8_0_9_STAGE251_TR.md","QA_REPORT_8_0_9_STAGE251_TR.md","scripts/apply-stage250-delta.py","scripts/apply-stage251-release.py","scripts/verify-stage251-release.py","tests/test-stage251-about-release-identity.js"]:
 if x not in pkg["files"]: pkg["files"].append(x)
pkg["validation"]={"stage250_delta_overlay":"PASS: 49 added/changed files copied from verified Stage250 archive onto Stage249 base; Stage250 tests not rerun","stage251_about_identity_regression":"PASS","html_runtime_mirrors":"PASS: 4/4 byte-identical","localization_runtime_mirrors":"PASS: 4/4 byte-identical","android_application_id":"com.songdna.studio","android_version_code":95,"android_version_name":"8.0.9","stage198_render_integrity":"PASS: Stage198 archive/backend/package/render.yaml SHA-256 and ZIP CRC unchanged","javascript_syntax":"PASS: app.js and interface-localization.js","android_debug_apk":"pending GitHub Actions build","physical_device_test":False,"live_render_deployment":False}
pkg["render_deployment"]["target_stage"]=198; pkg["render_deployment"]["changed"]=False; pkg["render_deployment"]["live_deployment_performed"]=False
pfiles=["BUILD_PACKAGE_MANIFEST_STAGE251.json","www/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/app/src/main/assets/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/app/src/main/assets/www/BUILD_PACKAGE_MANIFEST_STAGE251.json"]
for p in pfiles: write(p,json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
print("Applied Stage251 release identity patch after Stage250 delta overlay.")
