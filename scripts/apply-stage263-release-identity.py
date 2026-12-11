#!/usr/bin/env python3
"""Stage263 release identity only; Stage262 already removed the obsolete rewrite UI."""
from pathlib import Path
import hashlib, re, sys
if len(sys.argv) != 5:
    raise SystemExit("usage: apply-stage263-release-identity.py PROJECT_DIR VERSION_NAME VERSION_CODE STAGE_NUMBER")
root=Path(sys.argv[1]).resolve()
version, code, stage=sys.argv[2:]
html_rel=["index.html","www/index.html","android-wrapper/app/src/main/assets/index.html","android-wrapper/app/src/main/assets/www/index.html","android-wrapper/app/src/main/assets-runtime/www/index.html"]
backup_rel=["data-backup.js","www/data-backup.js","android-wrapper/app/src/main/assets/data-backup.js","android-wrapper/app/src/main/assets/www/data-backup.js","android-wrapper/app/src/main/assets-runtime/www/data-backup.js"]
def paths(rel):
    out=[root/p for p in rel]
    missing=[str(p) for p in out if not p.is_file()]
    if missing: raise SystemExit("Missing mirror(s): "+", ".join(missing))
    return out
html=paths(html_rel)
digests={hashlib.sha256(p.read_bytes()).hexdigest() for p in html}
if len(digests)!=1: raise SystemExit("HTML runtime mirrors diverged before release identity update.")
for p in html:
    s=p.read_text(encoding="utf-8")
    s,n=re.subn(r'<title>MelodiDNA [^<]*?</title>',f'<title>MelodiDNA {version} · Stage{stage} · Her şarkının kendine özgü bir DNA’sı vardır.</title>',s,count=1)
    if n!=1: raise SystemExit(f"Title update failed: {p}")
    s,n=re.subn(r'<div class="footer">MelodiDNA [^<]*?</div>',f'<div class="footer">MelodiDNA {version} · Stage{stage} · © 2026 · Tüm hakları saklıdır</div>',s,count=1)
    if n!=1: raise SystemExit(f"Footer update failed: {p}")
    old_about="<p>8.0.2 · Aşama 243</p>"
    new_about=f"<p id=\"appReleaseIdentity\">{version} · Stage{stage} · Build {code}</p>"
    if s.count(old_about)!=1: raise SystemExit(f"About identity update failed: {p}; found {s.count(old_about)}")
    s=s.replace(old_about,new_about,1)
    p.write_text(s,encoding="utf-8")
for p in paths(backup_rel):
    s=p.read_text(encoding="utf-8")
    s,n=re.subn(r"(APP_VERSION\s*=\s*)'\d+\.\d+\.\d+'",rf"\g<1>'{version}'",s,count=1)
    if n!=1: raise SystemExit(f"Backup version update failed: {p}")
    p.write_text(s,encoding="utf-8")
if len({hashlib.sha256(p.read_bytes()).hexdigest() for p in html})!=1:
    raise SystemExit("HTML runtime mirrors diverged after update.")
for p in html:
    s=p.read_text(encoding="utf-8")
    for token in ("runLyricsCoherenceAudit","runUnifiedCreativeAudit","runGeminiIndependentReview","runCulturalDnaFitAudit","runMusicFitAudit","sunoAudit"):
        if token not in s: raise SystemExit(f"Missing quality control {token}: {p}")
    if "Seçili Bölümü Gemini ile Yeniden Yaz" in s: raise SystemExit(f"Obsolete rewrite UI remains: {p}")
    if f"{version} · Stage{stage} · Build {code}" not in s: raise SystemExit(f"Release identity missing: {p}")
print(f"PASS Stage263 release identity: {len(html)} HTML and {len(backup_rel)} backup mirrors; existing audit UI preserved.")
