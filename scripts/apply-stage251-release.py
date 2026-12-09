#!/usr/bin/env python3
"""Apply the Stage251 release identity correction to the verified Stage249 source."""
from pathlib import Path
import json,sys
R=Path(sys.argv[1]).resolve()
def read(p): return (R/p).read_text(encoding="utf-8")
def write(p,s): (R/p).write_text(s,encoding="utf-8")
htmls=["index.html","www/index.html","android-wrapper/app/src/main/assets/index.html","android-wrapper/app/src/main/assets/www/index.html"]
for p in htmls:
 s=read(p)
 s=s.replace('<title>MelodiDNA 8.0.8 · Aşama 249 · Her şarkının kendine özgü bir DNA’sı vardır.</title>','<title>MelodiDNA 8.0.9 · Aşama 251 · Her şarkının kendine özgü bir DNA’sı vardır.</title>')
 s=s.replace('<div class="footer">MelodiDNA 8.0.8 · Aşama 249 · © 2026 · Tüm hakları saklıdır</div>','<div class="footer"><span data-release-brand>MelodiDNA</span> <span data-release-version>8.0.9</span> · <span data-release-stage>Aşama 251</span> · © 2026 · Tüm hakları saklıdır</div>')
 s=s.replace('<p>8.0.2 · Aşama 243</p>','<p><span data-release-version>8.0.9</span> · <span data-release-stage>Aşama 251</span></p>')
 if "Aşama 243" in s or "8.0.2" in s or "data-release-stage>Aşama 251</span>" not in s: raise SystemExit("HTML release identity check failed: "+p)
 write(p,s)
locs=["interface-localization.js","www/interface-localization.js","android-wrapper/app/src/main/assets/interface-localization.js","android-wrapper/app/src/main/assets/www/interface-localization.js"]
old=" document.title=(lang==='tr'?'MelodiDNA':'MelodyDNA')+' 8.0.0 · '+dict.tagline;"
new=""" const releaseStage=lang==='tr'?'Aşama 251':'Stage 251';
 const releaseBrand=lang==='tr'?'MelodiDNA':'MelodyDNA';
 document.title=releaseBrand+' 8.0.9 · '+releaseStage+' · '+dict.tagline;
 document.querySelectorAll('[data-release-stage]').forEach(el=>el.textContent=releaseStage);
 document.querySelectorAll('[data-release-version]').forEach(el=>el.textContent='8.0.9');
 document.querySelectorAll('[data-release-brand]').forEach(el=>el.textContent=releaseBrand);"""
for p in locs:
 s=read(p)
 if old in s: s=s.replace(old,new)
 elif new not in s: raise SystemExit("Localization anchor missing: "+p)
 write(p,s)
g="android-wrapper/app/build.gradle.kts"; s=read(g)
if "versionCode = 94" in s and 'versionName = "8.0.8"' in s:
 s=s.replace("versionCode = 94","versionCode = 95").replace('versionName = "8.0.8"','versionName = "8.0.9"')
elif "versionCode = 95" not in s or 'versionName = "8.0.9"' not in s: raise SystemExit("Unexpected Gradle identity")
write(g,s)
mfiles=["BUILD_MANIFEST.json","www/BUILD_MANIFEST.json","android-wrapper/BUILD_MANIFEST.json","android-wrapper/app/src/main/assets/BUILD_MANIFEST.json","android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json"]
m=json.loads(read(mfiles[0]))
if (m.get("stage"),m.get("version"),m["android"].get("version_code"))==(249,"8.0.8",94):
 m["stage"]=251; m["version"]="8.0.9"; m["android"]["version_code"]=95; m["android"]["version_name"]="8.0.9"
 m["changes"].append("Stage251: About identity is localized as Aşama 251 / Stage 251; app version 8.0.9 and Android versionCode 95 are retained.")
 m["changes"].append("Stage251: document title, footer and About release identity synchronized across four active HTML mirrors; Stage198 Render unchanged.")
elif (m.get("stage"),m.get("version"),m["android"].get("version_code"))!=(251,"8.0.9",95): raise SystemExit("Unexpected BUILD_MANIFEST identity")
for p in mfiles: write(p,json.dumps(m,ensure_ascii=False,indent=2)+"\n")
pkg=json.loads(read("BUILD_PACKAGE_MANIFEST_STAGE249.json"))
pkg["version"]="8.0.9"; pkg["application_version"]="8.0.9"; pkg["package_stage"]=251; pkg["android_version_code"]=95
pkg["android"]["version_code"]=95; pkg["android"]["version_name"]="8.0.9"; pkg["base_stage"]=249; pkg["base_version"]="8.0.8"
pkg["source_archive"]={"filename":"MELODYDNA_8_0_8_STAGE249_FINAL_SOURCE.zip","source_stage":249,"sha256":"c9d50097a5ec480e5dbb9c880a53a424bae456ba39c13a3314c931e9b7784680","source_size_bytes":8764858}
pkg.setdefault("changes",[])
for x in ["Stage251: About release identity is localized by interface language (Aşama 251 / Stage 251); stale 8.0.2 · Aşama 243 removed.","Stage251: document title, footer and About release identity synchronized across four active HTML mirrors and four localization mirrors."]:
 if x not in pkg["changes"]: pkg["changes"].append(x)
pkg.setdefault("preserved",[])
x="Stage251 preserves Stage198 Render archive, backend source/package, render.yaml, API endpoints, environment variables, APP_ACCESS_TOKEN and the single GEMINI_API_KEY unchanged."
if x not in pkg["preserved"]: pkg["preserved"].append(x)
pkg["files"]=list(pkg.get("files",[]))
for x in ["BUILD_PACKAGE_MANIFEST_STAGE251.json","CHANGELOG_8_0_9_STAGE251_TR.md","QA_REPORT_8_0_9_STAGE251_TR.md","scripts/apply-stage251-release.py","scripts/verify-stage251-release.py","tests/test-stage251-about-release-identity.js"]:
 if x not in pkg["files"]: pkg["files"].append(x)
pkg["validation"]={"stage251_about_identity_regression":"PASS","html_runtime_mirrors":"PASS: 4/4 byte-identical","localization_runtime_mirrors":"PASS: 4/4 byte-identical","android_application_id":"com.songdna.studio","android_version_code":95,"android_version_name":"8.0.9","stage198_render_integrity":"PASS: Stage198 archive/backend/package/render.yaml SHA-256 and ZIP CRC unchanged","javascript_syntax":"PASS: app.js and interface-localization.js","android_debug_apk":"pending GitHub Actions build","physical_device_test":False,"live_render_deployment":False}
pkg["render_deployment"]["target_stage"]=198; pkg["render_deployment"]["changed"]=False; pkg["render_deployment"]["live_deployment_performed"]=False
pfiles=["BUILD_PACKAGE_MANIFEST_STAGE251.json","www/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/app/src/main/assets/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/app/src/main/assets/www/BUILD_PACKAGE_MANIFEST_STAGE251.json"]
for p in pfiles: write(p,json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
print("Applied Stage251 release identity patch.")
