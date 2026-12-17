from pathlib import Path
import json
import re
import shutil
import sys

root = Path(sys.argv[1]).resolve()
manifest = json.loads((root / "BUILD_MANIFEST.json").read_text(encoding="utf-8"))
gradle = (root / "android-wrapper/app/build.gradle.kts").read_text(encoding="utf-8")

version = str(manifest.get("version", "")).strip()
stage = int(manifest.get("stage", 0))
code_match = re.search(r"versionCode\\s*=\\s*(\\d+)", gradle)
name_match = re.search(r'versionName\\s*=\\s*"([^"]+)"', gradle)
if not version or not stage or not code_match or not name_match:
    raise SystemExit("Release identity is incomplete: manifest/Gradle values are required.")
version_code = int(code_match.group(1))
gradle_version = name_match.group(1)
if gradle_version != version:
    raise SystemExit(f"Release identity mismatch: manifest={version}, Gradle={gradle_version}")

identity = f"{version} · Stage{stage} · Build {version_code}"
html_paths = [
    root / "index.html",
    root / "www/index.html",
    root / "android-wrapper/app/src/main/assets/index.html",
    root / "android-wrapper/app/src/main/assets/www/index.html",
    root / "android-wrapper/app/src/main/assets-runtime/www/index.html",
]
pattern = re.compile(r'(<p\\s+id="appReleaseIdentity"[^>]*>).*?(</p>)', re.S)
for path in html_paths:
    if not path.is_file():
        raise SystemExit(f"Missing About-screen HTML mirror: {path.relative_to(root)}")
    source = path.read_text(encoding="utf-8")
    updated, count = pattern.subn(lambda m: m.group(1) + identity + m.group(2), source, count=1)
    if count != 1:
        raise SystemExit(f"About-screen release identity anchor missing/duplicated: {path.relative_to(root)}")
    path.write_text(updated, encoding="utf-8")

# Keep the canonical HTML byte-identical across every runtime copy.
canonical = html_paths[0].read_bytes()
for path in html_paths[1:]:
    if path.read_bytes() != canonical:
        shutil.copy2(html_paths[0], path)

# Verify all runtime About labels and the Android package identity agree.
for path in html_paths:
    text = path.read_text(encoding="utf-8")
    if f'id="appReleaseIdentity">{identity}</p>' not in text:
        raise SystemExit(f"About-screen version verification failed: {path.relative_to(root)}")
if f'versionCode = {version_code}' not in gradle or f'versionName = "{version}"' not in gradle:
    raise SystemExit("Gradle release identity changed during About synchronization.")

print(f"PASS About release identity: {identity}; all five runtime HTML copies synchronized.")
