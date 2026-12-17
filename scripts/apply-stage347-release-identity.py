#!/usr/bin/env python3
from pathlib import Path
import json,shutil,sys
R=Path(sys.argv[1]).resolve()
old=(345,"8.5.85",185);new=(347,"8.5.86",186)
old_label="8.5.85 · Stage345 · Build 185";new_label="8.5.86 · Stage347 · Build 186"
gradle=R/"android-wrapper/app/build.gradle.kts";g=gradle.read_text()
if g.count("versionCode = 185")!=1 or g.count('versionName = "8.5.85"')!=1:raise SystemExit("Unexpected Stage345 Gradle identity")
gradle.write_text(g.replace("versionCode = 185","versionCode = 186",1).replace('versionName = "8.5.85"','versionName = "8.5.86"',1))
manifest_paths=[p for p in R.rglob("BUILD_MANIFEST.json") if not any(x in {".gradle","build","node_modules"} for x in p.parts)]
if not manifest_paths:raise SystemExit("BUILD_MANIFEST missing")
for p in manifest_paths:
 m=json.loads(p.read_text())
 ident=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
 if ident!=old:raise SystemExit(f"Unexpected manifest identity {ident}: {p}")
 m["stage"]=347;m["version"]="8.5.86";m["phase_label"]="Stage347 three-tab production workspace, optional dynamic genre mode, ad-lib switch, duration guidance and Stage346 cultural lexicon integration"
 m.setdefault("android",{}).update(version_code=186,version_name="8.5.86",target_version_name="8.5.86",configured_version_name="8.5.86")
 m.setdefault("changes",[]).append("Stage347: three-tab Music/Vocal/Song Structure workspace; optional genre-compatible production rotation; independent ad-lib master switch; advisory song duration guidance; Stage346 context-separated Turkish folk lexicons.")
 m["stage347_production_controls"]={"three_tab_workspace":True,"dynamic_genre_mode":True,"main_genre_identity_locked":True,"independent_adlib_switch":True,"duration_guidance":True,"optional_song_structure":True,"new_audit_engine":False,"additional_gemini_request":0,"backend_changed":False}
 m["stage346_turkish_folk_lexicon"]={"records":535,"collections":26,"explicit_profile_routing":True,"generic_folk_contamination":False,"artist_lyrics_copied":False}
 p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")
oldpkg=R/"BUILD_PACKAGE_MANIFEST_STAGE345.json"
pkg=json.loads(oldpkg.read_text())
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=old:raise SystemExit("Unexpected Stage345 package manifest")
pkg["package_stage"]=347;pkg["application_version"]="8.5.86";pkg["android_version_code"]=186
pkg["release_change"]="Stage347: preserves Stage345 songwriting architecture; integrates Stage346 folk lexicons and optional production controls."
pkg["stage347_production_controls"]={"three_tab_workspace":True,"dynamic_genre_mode":True,"independent_adlib_switch":True,"duration_guidance":True,"optional_structure":True,"new_audit_engine":False,"additional_gemini_request":0}
pkg["stage346_turkish_folk_lexicon"]={"records":535,"collections":26,"explicit_profile_routing":True,"generic_folk_contamination":False}
payload=json.dumps(pkg,ensure_ascii=False,indent=2)+"\n"
newpkg=R/"BUILD_PACKAGE_MANIFEST_STAGE347.json";newpkg.write_text(payload)
dirs=[R,R/"www",R/"android-wrapper/app/src/main/assets",R/"android-wrapper/app/src/main/assets/www",R/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
 p=d/"index.html";s=p.read_text()
 if old_label not in s:raise SystemExit("Stage345 release label missing: "+str(p))
 p.write_text(s.replace(old_label,new_label,1))
 if d!=R:
  shutil.copy2(R/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json");shutil.copy2(newpkg,d/newpkg.name)
shutil.copy2(R/"BUILD_MANIFEST.json",R/"android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(newpkg,R/"android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE347.json")
for d in dirs:
 m=json.loads((d/"BUILD_MANIFEST.json").read_text())
 assert (m["stage"],m["version"],m["android"]["version_code"])==new
 assert new_label in (d/"index.html").read_text()
print("PASS Stage347 release identity: 8.5.86 / Stage347 / versionCode 186")
