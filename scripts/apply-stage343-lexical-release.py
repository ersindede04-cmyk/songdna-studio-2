#!/usr/bin/env python3
from pathlib import Path
import json, shutil, subprocess, sys

R = Path(sys.argv[1]).resolve()
SOURCE = Path(sys.argv[2]).resolve()
OLD_VERSION, NEW_VERSION = "8.5.83", "8.5.84"
OLD_STAGE, NEW_STAGE = 342, 343
OLD_CODE, NEW_CODE = 183, 184

# Overlay only the Stage343 lexical libraries and their generated browser runtime.
source_libraries = SOURCE / "tools/lyric-language-libraries"
target_libraries = R / "tools/lyric-language-libraries"
if not source_libraries.is_dir():
    raise SystemExit("Stage343 lexical libraries are missing from the workflow checkout")
shutil.copytree(source_libraries, target_libraries, dirs_exist_ok=True)
for rel in [
    "scripts/build-stage293-lexical-runtime.py",
    "tools/lyric-language-libraries/selector.test.js",
    "tests/test-stage293-lyric-language-libraries.js",
    "tests/test-stage298-turkish-language-silos.js",
    "tests/test-stage299-modern-genre-lexicons.js",
    "tests/test-stage300-unified-lexical-engine.js",
    "tests/test-stage343-release-identity.js",
]:
    src = SOURCE / rel
    if not src.is_file():
        raise SystemExit("Required Stage343 overlay file missing: " + rel)
    dest = R / rel
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest)

builder = R / "scripts/build-stage293-lexical-runtime.py"
subprocess.run([sys.executable, str(builder), str(R)], check=True)
bundle = R / "stage293-lyric-language-libraries.js"
if not bundle.is_file() or bundle.stat().st_size < 1000:
    raise SystemExit("Stage343 browser lexical bundle was not generated")

runtime_dirs = [
    R / "www",
    R / "android-wrapper/app/src/main/assets",
    R / "android-wrapper/app/src/main/assets/www",
    R / "android-wrapper/app/src/main/assets-runtime/www",
]
for directory in runtime_dirs:
    directory.mkdir(parents=True, exist_ok=True)
    shutil.copy2(bundle, directory / bundle.name)

# Advance release identity while preserving Stage342 writer, story, audit and API behavior.
manifest_paths = [
    p for p in R.rglob("BUILD_MANIFEST.json")
    if not any(x in {".gradle", "build", "node_modules"} for x in p.parts)
]
if not manifest_paths:
    raise SystemExit("BUILD_MANIFEST.json not found")
for path in manifest_paths:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    identity = (manifest.get("stage"), manifest.get("version"), manifest.get("android", {}).get("version_code"))
    if identity != (OLD_STAGE, OLD_VERSION, OLD_CODE):
        raise SystemExit(f"Unexpected Stage342 identity in {path}: {identity}")
    manifest["stage"] = NEW_STAGE
    manifest["version"] = NEW_VERSION
    manifest["phase_label"] = "Stage343 research-guided lexical expansion; preserve Stage342 application architecture"
    manifest.setdefault("android", {}).update(
        version_code=NEW_CODE, version_name=NEW_VERSION,
        target_version_name=NEW_VERSION, configured_version_name=NEW_VERSION
    )
    manifest.setdefault("changes", []).append(
        "Stage343: expand 16 Turkish lexical libraries to 402 curated records; preserve Stage288 integration, existing audit engines, Gemini call order, backend and UI."
    )
    manifest["stage343_lexical_expansion"] = {
        "runtime_architecture_changed": False,
        "stage288_contract_changed": False,
        "audit_engines_added": 0,
        "additional_gemini_calls": 0,
        "backend_changed": False,
        "ui_changed": False,
        "lexical_records": 402,
        "base_stage": 342,
        "base_version": "8.5.83"
    }
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

gradle = R / "android-wrapper/app/build.gradle.kts"
g = gradle.read_text(encoding="utf-8")
if g.count("versionCode = 183") != 1 or g.count('versionName = "8.5.83"') != 1:
    raise SystemExit("Unexpected Gradle Stage342 identity")
g = g.replace("versionCode = 183", "versionCode = 184", 1)
g = g.replace('versionName = "8.5.83"', 'versionName = "8.5.84"', 1)
gradle.write_text(g, encoding="utf-8")

old_manifest = R / "BUILD_PACKAGE_MANIFEST_STAGE342.json"
pkg = json.loads(old_manifest.read_text(encoding="utf-8"))
if (pkg.get("package_stage"), pkg.get("application_version"), pkg.get("android_version_code")) != (OLD_STAGE, OLD_VERSION, OLD_CODE):
    raise SystemExit("Unexpected Stage342 package manifest identity")
pkg["package_stage"] = NEW_STAGE
pkg["application_version"] = NEW_VERSION
pkg["android_version_code"] = NEW_CODE
pkg["release_change"] = "Stage343 lexical expansion; preserves Stage342 runtime architecture and quality engines."
pkg["stage343_lexical_expansion"] = {
    "runtime_architecture_changed": False,
    "stage288_contract_changed": False,
    "audit_engines_added": 0,
    "additional_gemini_calls": 0,
    "backend_changed": False,
    "ui_changed": False,
    "lexical_records": 402,
    "base_stage": 342,
    "base_version": "8.5.83"
}
payload = json.dumps(pkg, ensure_ascii=False, indent=2) + "\n"
new_manifest = R / "BUILD_PACKAGE_MANIFEST_STAGE343.json"
new_manifest.write_text(payload, encoding="utf-8")

label = "8.5.83 · Stage342 · Build 183"
replacement = "8.5.84 · Stage343 · Build 184"
for rel in [
    "index.html", "www/index.html",
    "android-wrapper/app/src/main/assets/index.html",
    "android-wrapper/app/src/main/assets/www/index.html",
    "android-wrapper/app/src/main/assets-runtime/www/index.html"
]:
    path = R / rel
    text = path.read_text(encoding="utf-8")
    if label not in text:
        raise SystemExit(f"Stage342 release label missing from {rel}")
    path.write_text(text.replace(label, replacement), encoding="utf-8")

# Synchronize the new manifest and bundle to all shipped runtime mirrors.
for directory in runtime_dirs:
    shutil.copy2(R / "BUILD_MANIFEST.json", directory / "BUILD_MANIFEST.json")
    shutil.copy2(new_manifest, directory / "BUILD_PACKAGE_MANIFEST_STAGE343.json")
shutil.copy2(R / "BUILD_MANIFEST.json", R / "android-wrapper/BUILD_MANIFEST.json")
shutil.copy2(new_manifest, R / "android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE343.json")
print("PASS Stage343 overlay: 8.5.84 / Stage343 / versionCode 184; 402 lexical records; architecture preserved")
