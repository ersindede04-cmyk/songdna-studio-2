#!/usr/bin/env python3
from pathlib import Path
import hashlib,json,subprocess,zipfile
R=Path(__file__).resolve().parents[1]
mfiles=[R/x for x in ["BUILD_MANIFEST.json","www/BUILD_MANIFEST.json","android-wrapper/BUILD_MANIFEST.json","android-wrapper/app/src/main/assets/BUILD_MANIFEST.json","android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json"]]
pfiles=[R/x for x in ["BUILD_PACKAGE_MANIFEST_STAGE251.json","www/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/app/src/main/assets/BUILD_PACKAGE_MANIFEST_STAGE251.json","android-wrapper/app/src/main/assets/www/BUILD_PACKAGE_MANIFEST_STAGE251.json"]]
ms=[json.loads(x.read_text()) for x in mfiles]; ps=[json.loads(x.read_text()) for x in pfiles]
assert all(x==ms[0] for x in ms) and all(x==ps[0] for x in ps)
m,p=ms[0],ps[0]
assert (m["stage"],m["version"],m["android"]["version_code"],m["android"]["version_name"])==(251,"8.0.9",95,"8.0.9")
assert (p["package_stage"],p["application_version"],p["android_version_code"],p["android"]["version_code"],p["android"]["version_name"])==(251,"8.0.9",95,95,"8.0.9")
assert m["android"]["application_id"]==p["application_id"]=="com.songdna.studio"
assert p["render_deployment"]["target_stage"]==198 and p["render_deployment"]["changed"] is False
delta=json.loads((R/"STAGE250_DELTA_APPLIED.json").read_text())
assert delta["changed_or_added_file_count"]==49 and delta["removed_files"]==[]
groups=[["index.html","www/index.html","android-wrapper/app/src/main/assets/index.html","android-wrapper/app/src/main/assets/www/index.html"],["interface-localization.js","www/interface-localization.js","android-wrapper/app/src/main/assets/interface-localization.js","android-wrapper/app/src/main/assets/www/interface-localization.js"],["app.js","www/app.js","android-wrapper/app/src/main/assets/app.js","android-wrapper/app/src/main/assets/www/app.js"]]
for group in groups:
 b=[(R/x).read_bytes() for x in group]; assert all(x==b[0] for x in b),group
h=(R/"index.html").read_text(); l=(R/"interface-localization.js").read_text()
assert "Aşama 251" in h and "Aşama 243" not in h and "8.0.2" not in h
assert "lang==='tr'?'Aşama 251':'Stage 251'" in l
for rel,key in [("SONGDNA_SMART_STUDIO_7_6_8_STAGE198_KAYNAK-STABLE.zip","archive_sha256"),("backend/server.js","backend_server_sha256"),("backend/package.json","backend_package_sha256"),("render.yaml","render_yaml_sha256")]:
 assert hashlib.sha256((R/rel).read_bytes()).hexdigest()==p["render_deployment"][key],rel
with zipfile.ZipFile(R/"SONGDNA_SMART_STUDIO_7_6_8_STAGE198_KAYNAK-STABLE.zip") as z: assert z.testzip() is None
g=(R/"android-wrapper/app/build.gradle.kts").read_text()
assert 'applicationId = "com.songdna.studio"' in g and "versionCode = 95" in g and 'versionName = "8.0.9"' in g
count=subprocess.run(["node","-e","const c=require('./adlib-catalog.js');process.stdout.write(String(Object.keys(c.englishFunctions||{}).length))"],cwd=R,capture_output=True,text=True,check=True).stdout
assert count=="155",f"Stage250 Ad-lib fallback inventory changed: {count}"
assert "GEMINI_API_KEY_2" not in (R/"backend/server.js").read_text()
print("PASS Stage251 verifier: source delta, manifests, identity, runtime mirrors, Stage198 Render pins/archive CRC, 155 Ad-lib fallback labels, single Gemini key.")
