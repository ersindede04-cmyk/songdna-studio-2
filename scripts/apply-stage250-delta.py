#!/usr/bin/env python3
"""Overlay the verified Stage250 delta onto the Stage249 source base."""
from pathlib import Path
import argparse,hashlib,json,shutil
p=argparse.ArgumentParser(); p.add_argument("stage250_dir",type=Path); p.add_argument("stage249_target",type=Path); a=p.parse_args()
src=a.stage250_dir.resolve(); dst=a.stage249_target.resolve()
if not src.is_dir() or not dst.is_dir(): raise SystemExit("Both extracted source directories are required")
m=json.loads((src/"BUILD_PACKAGE_MANIFEST_STAGE250.json").read_text(encoding="utf-8"))
if (m.get("package_stage"),m.get("application_version"),m.get("android_version_code"))!=(250,"8.0.9",95): raise SystemExit("Stage250 reference manifest identity mismatch")
changes=[]
for f in sorted(src.rglob("*")):
 if not f.is_file(): continue
 rel=f.relative_to(src); target=dst/rel
 if not target.exists() or hashlib.sha256(f.read_bytes()).digest()!=hashlib.sha256(target.read_bytes()).digest():
  target.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(f,target); changes.append(rel.as_posix())
if len(changes)!=49: raise SystemExit(f"Unexpected Stage250 delta size: expected 49 changed/added files, got {len(changes)}")
report={"base_archive":"MELODYDNA_8_0_8_STAGE249_FINAL_SOURCE.zip","base_sha256":"c9d50097a5ec480e5dbb9c880a53a424bae456ba39c13a3314c931e9b7784680","overlay_archive":"MELODYDNA_8_0_9_STAGE250_SOURCE.zip","overlay_sha256":"34436649ac38118281b13d0139b22db62fde8c576e47be205896a7838120a4f1","changed_or_added_file_count":len(changes),"changed_or_added_files":changes,"removed_files":[],"note":"Stage250 source delta overlaid onto Stage249 by exact file bytes. Stage250 historical tests are not rerun."}
(dst/"STAGE250_DELTA_APPLIED.json").write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
print(f"PASS Stage250 delta overlay: {len(changes)} files copied onto Stage249 base; no Stage249 files removed.")
