#!/usr/bin/env python3
"""Stage350: patch only the editorial trigger after lyric generation."""
from pathlib import Path
import json, shutil, sys

root=Path(sys.argv[1]).resolve()
old=(349,"8.5.88",188)
new=(350,"8.5.89",189)
old_label="8.5.88 · Stage349 · Build 188"
new_label="8.5.89 · Stage350 · Build 189"

def once(text, before, after, label):
    count=text.count(before)
    if count != 1:
        raise SystemExit(f"{label}: expected exactly one anchor, found {count}")
    return text.replace(before, after, 1)

# Remove the post-generation LYRICMIND call. The explicit user-facing
# "LYRICMIND · Tüm Motorlarla Denetimi Başlat" button remains the only
# entry point to the editorial review workflow.
app=root/"app.js"
source=app.read_text()
source=once(
    source,
    "renderLyricsRhythm();show();activateScreen('resultsPanel');const finalEditorialReport=await window.SongDnaRunLyricsCoherenceAudit?.();const qualityTargetMet=!!finalEditorialReport?.qualityTargetMet;if(rotatedMusicDna",
    "renderLyricsRhythm();show();activateScreen('resultsPanel');if(rotatedMusicDna",
    "post-generation automatic editorial audit"
)
source=once(
    source,
    "STYLES ve LYRICS hazır. Şarkı puanlandı; puan üretimi ve hikâye sırasını engellemez.",
    "STYLES ve LYRICS hazır.",
    "post-generation status text"
)
app.write_text(source)

# Keep all shipped web/Android runtime mirrors byte-identical.
mirrors=[
    root/"www",
    root/"android-wrapper/app/src/main/assets",
    root/"android-wrapper/app/src/main/assets/www",
    root/"android-wrapper/app/src/main/assets-runtime/www"
]
for directory in mirrors:
    shutil.copy2(app,directory/"app.js")

# Release identity only; no navigation, layout, or styling changes.
for directory in [root,*mirrors]:
    html=directory/"index.html"
    content=html.read_text()
    if old_label not in content:
        raise SystemExit(f"Stage349 label missing: {html}")
    html.write_text(content.replace(old_label,new_label,1))

gradle=root/"android-wrapper/app/build.gradle.kts"
content=gradle.read_text()
if content.count("versionCode = 188")!=1 or content.count('versionName = "8.5.88"')!=1:
    raise SystemExit("Unexpected Stage349 Gradle identity")
gradle.write_text(content.replace("versionCode = 188","versionCode = 189",1).replace('versionName = "8.5.88"','versionName = "8.5.89"',1))

manifest_paths=sorted(
    p for p in root.rglob("BUILD_MANIFEST.json")
    if not any(part in {".gradle","build","node_modules","checkpoints"} for part in p.parts)
)
if len(manifest_paths)<5:
    raise SystemExit(f"Expected mirrored BUILD_MANIFEST.json files, found {len(manifest_paths)}")
for path in manifest_paths:
    manifest=json.loads(path.read_text())
    identity=(manifest.get("stage"),manifest.get("version"),manifest.get("android",{}).get("version_code"))
    if identity!=old:
        raise SystemExit(f"Unexpected manifest identity {identity}: {path}")
    manifest["stage"]=350
    manifest["version"]="8.5.89"
    manifest["phase_label"]="Stage350 editorial-only patch: remove automatic post-generation audit; preserve explicit user-triggered LYRICMIND review"
    manifest.setdefault("android",{}).update(version_code=189,version_name="8.5.89",target_version_name="8.5.89",configured_version_name="8.5.89")
    manifest.setdefault("changes",[]).append("Stage350: remove the automatic LYRICMIND audit after generation; editorial review remains user-triggered. No lyric generation, API, backend, specialist engine, UI layout or tablet behavior changes.")
    manifest["stage350_editorial_only"]={
        "automatic_post_generation_audit":False,
        "explicit_lyricmind_button_preserved":True,
        "four_existing_specialists_preserved":True,
        "final_gemini_adjudication_preserved":True,
        "lyrics_generation_prompt_changed":False,
        "backend_or_api_changed":False,
        "new_engine_added":False,
        "automatic_rewrite":False,
        "user_approval_required":True,
        "tablet_layout_changed":False
    }
    path.write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n")

package_path=root/"BUILD_PACKAGE_MANIFEST_STAGE349.json"
package=json.loads(package_path.read_text())
if (package.get("package_stage"),package.get("application_version"),package.get("android_version_code"))!=old:
    raise SystemExit("Unexpected Stage349 package manifest identity")
package["package_stage"]=350
package["application_version"]="8.5.89"
package["android_version_code"]=189
package["release_change"]="Editorial-only patch: explicit user-triggered review; no automatic post-generation audit."
package["stage350_editorial_only"]={
    "automatic_post_generation_audit":False,
    "explicit_lyricmind_button_preserved":True,
    "four_existing_specialists_preserved":True,
    "final_gemini_adjudication_preserved":True,
    "generation_prompt_changed":False,
    "backend_changed":False,
    "new_engine_added":False,
    "automatic_rewrite":False,
    "tablet_layout_changed":False
}
new_package=root/"BUILD_PACKAGE_MANIFEST_STAGE350.json"
new_package.write_text(json.dumps(package,ensure_ascii=False,indent=2)+"\n")
for directory in mirrors:
    shutil.copy2(root/"BUILD_MANIFEST.json",directory/"BUILD_MANIFEST.json")
    shutil.copy2(new_package,directory/new_package.name)
shutil.copy2(root/"BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(new_package,root/"android-wrapper"/new_package.name)

for directory in [root,*mirrors]:
    manifest=json.loads((directory/"BUILD_MANIFEST.json").read_text())
    if (manifest["stage"],manifest["version"],manifest["android"]["version_code"])!=new:
        raise SystemExit(f"Manifest mirror mismatch: {directory}")
    if new_label not in (directory/"index.html").read_text():
        raise SystemExit(f"Release label mismatch: {directory}")
if 'applicationId = "com.songdna.studio"' not in gradle.read_text():
    raise SystemExit("Application ID changed unexpectedly")
print("PASS Stage350 editorial-only patch: 8.5.89 / versionCode 189")
