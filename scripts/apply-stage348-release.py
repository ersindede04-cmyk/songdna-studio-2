#!/usr/bin/env python3
from pathlib import Path
import json, re, shutil, sys

root=Path(sys.argv[1]).resolve()
old=(347,"8.5.86",186)
new=(348,"8.5.87",187)
old_label="8.5.86 · Stage347 · Build 186"
new_label="8.5.87 · Stage348 · Build 187"

gradle=root/"android-wrapper/app/build.gradle.kts"
g=gradle.read_text()
if g.count("versionCode = 186")!=1 or g.count('versionName = "8.5.86"')!=1:
    raise SystemExit("Unexpected base Gradle identity; refusing unsafe version rewrite")
gradle.write_text(g.replace("versionCode = 186","versionCode = 187",1).replace('versionName = "8.5.86"','versionName = "8.5.87"',1))

manifest_paths=sorted(p for p in root.rglob("BUILD_MANIFEST.json") if not any(x in {".gradle","build","node_modules"} for x in p.parts))
if len(manifest_paths)<5: raise SystemExit(f"Expected mirrored BUILD_MANIFEST files, found {len(manifest_paths)}")
for p in manifest_paths:
    m=json.loads(p.read_text())
    ident=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
    if ident!=old: raise SystemExit(f"Unexpected manifest identity {ident}: {p}")
    m["stage"]=348; m["version"]="8.5.87"
    m["phase_label"]="Stage348 commercial-readiness hardening, release integrity and acceptance gates"
    m.setdefault("android",{}).update(version_code=187,version_name="8.5.87",target_version_name="8.5.87",configured_version_name="8.5.87")
    m.setdefault("changes",[]).append("Stage348: commercial-readiness QA gates, synchronized release identity, source integrity and Android artifact verification; Stage347 functionality preserved.")
    m["stage348_commercial_readiness"]={
      "stage347_features_preserved":True,
      "new_audit_engine":False,
      "additional_gemini_request":0,
      "gemini_call_order_changed":False,
      "backend_changed":False,
      "live_gemini_quality_matrix_completed":False,
      "physical_device_acceptance_completed":False,
      "production_cost_measured":False,
      "debug_apk_only":True
    }
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")

oldpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE347.json"
pkg=json.loads(oldpkg.read_text())
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=old:
    raise SystemExit("Unexpected Stage347 package manifest identity")
pkg["package_stage"]=348
pkg["application_version"]="8.5.87"
pkg["android_version_code"]=187
pkg["release_change"]="Stage348: preserves Stage347 product behavior; adds commercial-readiness acceptance gates, synchronized release identity and reproducible Android artifact verification."
pkg["stage348_commercial_readiness"]={
 "stage347_features_preserved":True,
 "new_audit_engine":False,
 "additional_gemini_request":0,
 "gemini_call_order_changed":False,
 "backend_changed":False,
 "live_gemini_quality_matrix_completed":False,
 "physical_device_acceptance_completed":False,
 "production_cost_measured":False,
 "debug_apk_only":True
}
newpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE348.json"
newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")

dirs=[root,root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    p=d/"index.html"
    s=p.read_text()
    if old_label not in s: raise SystemExit(f"Stage347 label missing in {p}")
    p.write_text(s.replace(old_label,new_label,1))
    if d!=root:
        shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json")
        shutil.copy2(newpkg,d/newpkg.name)
shutil.copy2(root/"BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(newpkg,root/"android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE348.json")

# Verify all runtime identity copies and the unchanged application id.
for d in dirs:
    m=json.loads((d/"BUILD_MANIFEST.json").read_text())
    assert (m["stage"],m["version"],m["android"]["version_code"])==new
    assert new_label in (d/"index.html").read_text()
assert 'applicationId = "com.songdna.studio"' in gradle.read_text()
assert "versionCode = 187" in gradle.read_text()
assert 'versionName = "8.5.87"' in gradle.read_text()
print("PASS Stage348 release identity: 8.5.87 / Stage348 / versionCode 187")
