#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys

R = Path(sys.argv[1]).resolve()
OLD_VERSION, NEW_VERSION = "8.5.83", "8.5.84"
OLD_STAGE, NEW_STAGE = 342, 343
OLD_CODE, NEW_CODE = 183, 184

# Stage343 changes only the existing lexical selector inputs/runtime bundle and release metadata.
manifest_paths = [p for p in R.rglob("BUILD_MANIFEST.json")
                  if not any(x in {".gradle", "build", "node_modules"} for x in p.parts)]
if not manifest_paths:
    raise SystemExit("BUILD_MANIFEST.json not found")
for p in manifest_paths:
    m = json.loads(p.read_text(encoding="utf-8"))
    identity = (m.get("stage"), m.get("version"), m.get("android", {}).get("version_code"))
    if identity != (OLD_STAGE, OLD_VERSION, OLD_CODE):
        raise SystemExit(f"Unexpected Stage342 identity in {p}: {identity}")
    m["stage"] = NEW_STAGE
    m["version"] = NEW_VERSION
    m["phase_label"] = "Stage343 research-guided Turkish lexical expansion; preserve existing songwriting architecture"
    m.setdefault("android", {}).update(
        version_code=NEW_CODE, version_name=NEW_VERSION,
        target_version_name=NEW_VERSION, configured_version_name=NEW_VERSION
    )
    m.setdefault("changes", []).append(
        "Stage343: expand the existing Turkish lexical libraries to 402 curated records; "
        "retain Stage288 selector contract, five-record cap, current audit engines and Gemini call order."
    )
    m["stage343_lexical_library_expansion"] = {
        "base_stage": 342, "base_version": "8.5.83",
        "runtime_architecture_changed": False,
        "new_audit_engine": False, "additional_gemini_request": False,
        "backend_changed": False, "records": 402, "new_records": 123,
        "unsolicited_english_code_switch": False
    }
    p.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

gradle = R / "android-wrapper/app/build.gradle.kts"
g = gradle.read_text(encoding="utf-8")
if g.count("versionCode = 183") != 1 or g.count('versionName = "8.5.83"') != 1:
    raise SystemExit("Unexpected Stage342 Gradle identity")
g = g.replace("versionCode = 183", "versionCode = 184", 1)
g = g.replace('versionName = "8.5.83"', 'versionName = "8.5.84"', 1)
gradle.write_text(g, encoding="utf-8")

old_pkg = R / "BUILD_PACKAGE_MANIFEST_STAGE342.json"
pkg = json.loads(old_pkg.read_text(encoding="utf-8"))
if (pkg.get("package_stage"), pkg.get("application_version"), pkg.get("android_version_code")) != (OLD_STAGE, OLD_VERSION, OLD_CODE):
    raise SystemExit("Unexpected Stage342 package manifest identity")
pkg["package_stage"] = NEW_STAGE
pkg["application_version"] = NEW_VERSION
pkg["android_version_code"] = NEW_CODE
pkg["release_change"] = (
    "Stage343: research-guided expansion of the existing Turkish lexical libraries; "
    "preserves Stage341/342 songwriting engines, prompt architecture and backend."
)
pkg["stage343_lexical_library_expansion"] = {
    "records": 402, "new_records": 123, "collections": 16,
    "new_audit_engine": False, "additional_gemini_request": False,
    "stage288_selector_contract": "unchanged", "prompt_record_limit": 5
}
payload = json.dumps(pkg, ensure_ascii=False, indent=2) + "\n"
new_pkg = R / "BUILD_PACKAGE_MANIFEST_STAGE343.json"
new_pkg.write_text(payload, encoding="utf-8")

old_label = "8.5.83 · Stage342 · Build 183"
new_label = "8.5.84 · Stage343 · Build 184"
runtime_dirs = [
    R, R / "www", R / "android-wrapper/app/src/main/assets",
    R / "android-wrapper/app/src/main/assets/www",
    R / "android-wrapper/app/src/main/assets-runtime/www"
]
bundle = R / "stage293-lyric-language-libraries.js"
if not bundle.is_file():
    raise SystemExit("Generated Stage293 lexical runtime is missing")
for d in runtime_dirs:
    index = d / "index.html"
    source = index.read_text(encoding="utf-8")
    if old_label not in source:
        raise SystemExit(f"Stage342 release label missing from {index}")
    index.write_text(source.replace(old_label, new_label), encoding="utf-8")
    if d != R:
        shutil.copy2(bundle, d / bundle.name)
        shutil.copy2(R / "BUILD_MANIFEST.json", d / "BUILD_MANIFEST.json")
        shutil.copy2(new_pkg, d / new_pkg.name)
shutil.copy2(R / "BUILD_MANIFEST.json", R / "android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(new_pkg, R / "android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE343.json")

# Verify all shipped browser copies are byte-identical and the old release label is gone.
for d in runtime_dirs:
    if (d / bundle.name).read_bytes() != bundle.read_bytes():
        raise SystemExit(f"Lexical runtime mirror mismatch: {d}")
    if old_label in (d / "index.html").read_text(encoding="utf-8"):
        raise SystemExit(f"Stale Stage342 release label: {d}")
print("PASS Stage343 identity and lexical runtime mirrors: 8.5.84 / Stage343 / versionCode 184")
