#!/usr/bin/env python3
"""Stage261: remove obsolete rewrite UI and enforce release identity across runtime mirrors."""
from pathlib import Path
import re
import sys
import hashlib

if len(sys.argv) != 5:
    raise SystemExit("usage: apply_stage261_ui_governance.py PROJECT_DIR VERSION_NAME VERSION_CODE STAGE_NUMBER")
root = Path(sys.argv[1]).resolve()
version, version_code, stage = sys.argv[2:]
if not re.fullmatch(r"\d+\.\d+\.\d+", version):
    raise SystemExit("Invalid VERSION_NAME")
if not version_code.isdigit() or not stage.isdigit():
    raise SystemExit("VERSION_CODE and STAGE_NUMBER must be integers")

html_rel = [
    "index.html", "www/index.html",
    "android-wrapper/app/src/main/assets/index.html",
    "android-wrapper/app/src/main/assets/www/index.html",
    "android-wrapper/app/src/main/assets-runtime/www/index.html",
]
js_rel = [
    "app.js", "www/app.js",
    "android-wrapper/app/src/main/assets/app.js",
    "android-wrapper/app/src/main/assets/www/app.js",
    "android-wrapper/app/src/main/assets-runtime/www/app.js",
]

def load_mirrors(rel_paths):
    paths = [root / item for item in rel_paths]
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        raise SystemExit("Missing runtime mirror(s): " + ", ".join(missing))
    return paths

html_paths = load_mirrors(html_rel)
js_paths = load_mirrors(js_rel)
for label, paths in [("HTML", html_paths), ("JavaScript", js_paths)]:
    digests = {hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    if len(digests) != 1:
        raise SystemExit(f"{label} runtime mirrors diverged before Stage261 patch.")

rewrite_block = (
    '<div class="field"><p class="sub">Gemini ile yalnızca düzenlemek istediğin kelimeyi, dizeyi veya bölümü yeniden yazdırmak için Lyrics alanında ilgili metni seç.</p>'
    '<button class="btn secondary" id="runSmartRewrite" type="button">Seçili Bölümü Gemini ile Yeniden Yaz</button>'
    '<div id="smartRewriteResults" class="lyricmind-audit-results" aria-live="polite"></div></div>'
)
for path in html_paths:
    source = path.read_text(encoding="utf-8")
    if source.count(rewrite_block) != 1:
        raise SystemExit(f"Expected exactly one selected-section editor block in {path.relative_to(root)}; found {source.count(rewrite_block)}")
    source = source.replace(rewrite_block, "", 1)

    old_title = '<title>MelodiDNA 8.1.1 · Stage252 · Her şarkının kendine özgü bir DNA’sı vardır.</title>'
    new_title = f'<title>MelodiDNA {version} · Stage{stage} · Her şarkının kendine özgü bir DNA’sı vardır.</title>'
    if source.count(old_title) != 1:
        raise SystemExit(f"Expected stale title exactly once in {path.relative_to(root)}")
    source = source.replace(old_title, new_title, 1)

    old_footer = '<div class="footer">MelodiDNA 8.1.1 · Stage252 · © 2026 · Tüm hakları saklıdır</div>'
    new_footer = f'<div class="footer">MelodiDNA {version} · Stage{stage} · © 2026 · Tüm hakları saklıdır</div>'
    if source.count(old_footer) != 1:
        raise SystemExit(f"Expected stale footer exactly once in {path.relative_to(root)}")
    source = source.replace(old_footer, new_footer, 1)

    old_about = "<p>8.0.2 · Aşama 243</p>"
    new_about = f'<p id="appReleaseIdentity">{version} · Stage{stage} · Build {version_code}</p>'
    if source.count(old_about) != 1:
        raise SystemExit(f"Expected stale About identity exactly once in {path.relative_to(root)}")
    source = source.replace(old_about, new_about, 1)
    path.write_text(source, encoding="utf-8")

# Remove only the obsolete controller; keep LYRICMIND and all quality audit engines intact.
for path in js_paths:
    source = path.read_text(encoding="utf-8")
    old_state = "let musicFitRequest=0,smartRewriteRequest=0,pendingSmartRewrite=null;"
    if source.count(old_state) != 1:
        raise SystemExit(f"Unexpected smart rewrite state declaration in {path.relative_to(root)}")
    source = source.replace(old_state, "let musicFitRequest=0;", 1)

    start = source.find("async function runSmartRewrite(){")
    end_marker = "\n}\n$('runMusicFitAudit')?.addEventListener('click',runMusicFitAudit);"
    if start < 0 or source.count(end_marker) != 1:
        raise SystemExit(f"Unexpected smart rewrite function boundaries in {path.relative_to(root)}")
    end = source.find(end_marker, start)
    source = source[:start] + source[end + 2:]

    listener = "$('runSmartRewrite')?.addEventListener('click',runSmartRewrite);window.SongDnaRunSmartRewrite=runSmartRewrite;"
    if source.count(listener) != 1:
        raise SystemExit(f"Unexpected smart rewrite listener in {path.relative_to(root)}")
    source = source.replace(listener, "", 1)
    for token in ("runSmartRewrite", "smartRewriteResults", "smartRewriteRequest", "pendingSmartRewrite"):
        if token in source:
            raise SystemExit(f"Obsolete smart rewrite token remains ({token}) in {path.relative_to(root)}")
    path.write_text(source, encoding="utf-8")

# Align backup compatibility metadata in every active runtime copy.
backup_paths = [path for path in root.rglob("data-backup.js") if "checkpoints" not in path.parts]
if len(backup_paths) != 5:
    raise SystemExit(f"Expected 5 active data-backup.js mirrors, found {len(backup_paths)}")
for path in backup_paths:
    source = path.read_text(encoding="utf-8")
    updated, count = re.subn(
        r"(APP_VERSION\s*=\s*)'\d+\.\d+\.\d+'",
        rf"\g<1>'{version}'",
        source,
        count=1,
    )
    if count != 1:
        raise SystemExit(f"Could not update APP_VERSION in {path.relative_to(root)}")
    path.write_text(updated, encoding="utf-8")

# Final regression assertions.
for label, paths in [("HTML", html_paths), ("JavaScript", js_paths)]:
    digests = {hashlib.sha256(path.read_bytes()).hexdigest() for path in paths}
    if len(digests) != 1:
        raise SystemExit(f"{label} runtime mirrors diverged after Stage261 patch.")

for path in html_paths:
    source = path.read_text(encoding="utf-8")
    for required in (
        "runLyricsCoherenceAudit", "runUnifiedCreativeAudit",
        "runGeminiIndependentReview", "runCulturalDnaFitAudit",
        "runMusicFitAudit", "sunoAudit",
    ):
        if required not in source:
            raise SystemExit(f"Required quality control {required} missing from {path.relative_to(root)}")
    for obsolete in ("runSmartRewrite", "smartRewriteResults", "Seçili Bölümü Gemini ile Yeniden Yaz"):
        if obsolete in source:
            raise SystemExit(f"Obsolete UI token {obsolete} remains in {path.relative_to(root)}")
    for expected in (
        f"MelodiDNA {version} · Stage{stage}",
        f"{version} · Stage{stage} · Build {version_code}",
    ):
        if expected not in source:
            raise SystemExit(f"Missing release identity {expected} in {path.relative_to(root)}")

for path in backup_paths:
    source = path.read_text(encoding="utf-8")
    if f"APP_VERSION='{version}'" not in source:
        raise SystemExit(f"Backup version mismatch in {path.relative_to(root)}")

print(f"PASS Stage261 UI governance: {len(html_paths)} HTML mirrors, {len(js_paths)} JS mirrors, {len(backup_paths)} backup-version mirrors.")
print("PASS removed selected-section Gemini rewrite UI and controller.")
print("PASS preserved LYRICMIND, Unified Audit, Gemini Review, Cultural DNA Fit, Music Fit and Suno compatibility.")
print(f"PASS About/title/footer and backup metadata aligned to {version} / Stage{stage} / versionCode {version_code}.")
