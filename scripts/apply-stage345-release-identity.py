#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys

R=Path(sys.argv[1]).resolve()
old=(343,"8.5.84",184)
new=(345,"8.5.85",185)
label_old="8.5.84 · Stage343 · Build 184"
label_new="8.5.85 · Stage345 · Build 185"

gradle=R/"android-wrapper/app/build.gradle.kts"
g=gradle.read_text(encoding="utf-8")
if g.count("versionCode = 184")!=1 or g.count('versionName = "8.5.84"')!=1:
    raise SystemExit("Unexpected Stage343 Gradle identity")
g=g.replace("versionCode = 184","versionCode = 185",1).replace('versionName = "8.5.84"','versionName = "8.5.85"',1)
gradle.write_text(g,encoding="utf-8")

manifest_paths=[p for p in R.rglob("BUILD_MANIFEST.json") if not any(x in {".gradle","build","node_modules"} for x in p.parts)]
if not manifest_paths: raise SystemExit("BUILD_MANIFEST.json missing")
for p in manifest_paths:
    m=json.loads(p.read_text(encoding="utf-8"))
    identity=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
    if identity!=old: raise SystemExit(f"Unexpected manifest identity {identity} in {p}")
    m["stage"]=new[0]; m["version"]=new[1]
    m["phase_label"]="Stage345 story-bound lyric corrections and contextual Turkish inflection; preserve Stage343 quality architecture"
    m.setdefault("android",{}).update(version_code=new[2],version_name=new[1],target_version_name=new[1],configured_version_name=new[1])
    m.setdefault("changes",[]).append("Stage345: restore safe Turkish inflection retrieval and bind localized lyric corrections to the complete approved story; preserve existing audit engines and Gemini call order.")
    m["stage345_quality_continuation"]={
      "base_stage":343,"base_version":"8.5.84","base_version_code":184,
      "lexical_records":402,"lexical_collections":16,
      "new_audit_engine":False,"additional_gemini_request":False,
      "automatic_initial_rewrite":False,"backend_changed":False,
      "story_bound_corrections":True,"safe_turkish_inflection":True
    }
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")

pkg_path=R/"BUILD_PACKAGE_MANIFEST_STAGE343.json"
pkg=json.loads(pkg_path.read_text(encoding="utf-8"))
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=old:
    raise SystemExit("Unexpected Stage343 package manifest identity")
pkg["package_stage"]=new[0];pkg["application_version"]=new[1];pkg["android_version_code"]=new[2]
pkg["release_change"]="Stage345: story-bound localized correction and contextual Turkish inflection; preserves Stage343 architecture and 402 curated lexical records."
pkg["stage345_quality_continuation"]={
 "lexical_records":402,"lexical_collections":16,"safe_turkish_inflection":True,
 "story_bound_corrections":True,"new_audit_engine":False,"additional_gemini_request":False
}
payload=json.dumps(pkg,ensure_ascii=False,indent=2)+"\n"
new_pkg=R/"BUILD_PACKAGE_MANIFEST_STAGE345.json"
new_pkg.write_text(payload,encoding="utf-8")

dirs=[R,R/"www",R/"android-wrapper/app/src/main/assets",R/"android-wrapper/app/src/main/assets/www",R/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    p=d/"index.html"
    s=p.read_text(encoding="utf-8")
    if label_old not in s: raise SystemExit(f"Old release label missing: {p}")
    p.write_text(s.replace(label_old,label_new),encoding="utf-8")
    if d!=R:
        shutil.copy2(R/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json")
        shutil.copy2(new_pkg,d/new_pkg.name)
shutil.copy2(R/"BUILD_MANIFEST.json",R/"android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(new_pkg,R/"android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE345.json")
for d in dirs:
    m=json.loads((d/"BUILD_MANIFEST.json").read_text(encoding="utf-8"))
    assert (m["stage"],m["version"],m["android"]["version_code"])==new
    assert label_new in (d/"index.html").read_text(encoding="utf-8")
print("PASS Stage345 release identity: 8.5.85 / Stage345 / versionCode 185")
