#!/usr/bin/env python3
import pathlib, re, shutil, sys

root = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2])
export_root = pathlib.Path(sys.argv[3]).resolve() if len(sys.argv) > 3 else out.parent / "STAGE256_SOURCE_EXTRACT"
skip = {".git", "node_modules", "build", "dist", ".gradle"}
extensions = {".js", ".mjs", ".cjs", ".ts", ".json", ".py"}
terms = re.compile(r"STAGE159|STAGE160|STAGE254|story.?blend|story.?plan|lyrics.?generation|generateLyrics|lyric.?prompt|songwriter|Gemini", re.I)
files = []
for p in root.rglob("*"):
    if not p.is_file() or p.suffix.lower() not in extensions:
        continue
    if any(part in skip for part in p.parts) or p.name.startswith(".env"):
        continue
    try:
        content = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    if terms.search(content):
        files.append((p, content))

lines = [
    "# Stage256 source discovery report",
    "",
    f"Project root: {root}",
    f"Matched source files: {len(files)}",
    "",
]
for p, content in sorted(files, key=lambda x: (x[0].suffix, str(x[0]))):
    rel = p.relative_to(root)
    lines.extend([f"## {rel} ({p.stat().st_size} bytes)", ""])
    source_lines = content.splitlines()
    matches = [i for i, line in enumerate(source_lines) if terms.search(line)]
    selected = set()
    for i in matches:
        selected.update(range(max(0, i - 2), min(len(source_lines), i + 3)))
    for i in sorted(selected)[:180]:
        excerpt = source_lines[i].strip()
        if len(excerpt) > 360:
            excerpt = excerpt[:360] + " …[truncated]"
        lines.append(f"{i + 1}: {excerpt}")
    lines.append("")
out.write_text("\n".join(lines), encoding="utf-8")

# Export exact runtime entrypoints, shared data dependencies and tests.
# Tests compare the four runtime app.js copies byte-for-byte; omitting any copy
# creates false failures and makes the source artifact unsuitable for review.
candidates = [
    "app.js",
    "www/app.js",
    "android-wrapper/app/src/main/assets/app.js",
    "android-wrapper/app/src/main/assets/www/app.js",
    "android-wrapper/app/src/main/assets-runtime/www/app.js",
    "data-backup.js",
    "backend/server.js",
    "android-wrapper/app/src/main/assets-runtime/www/stage254-story-quality-engine.js",
    "android-wrapper/app/src/main/assets/stage254-story-quality-engine.js",
    "android-wrapper/app/src/main/assets/lyrics-coherence-engine.js",
    "android-wrapper/app/src/main/assets/unified-creative-intelligence.js",
    "android-wrapper/app/src/main/assets/three-layer-production-orchestrator.js",
    "tests/test-stage195-narrative-engine.js",
    "tests/test-stage256-human-story-defaults.js",
    "tests/test-stage198-story-planner-contract.js",
    "tests/test-stage204-turkish-naturalness-and-domain.js",
    "tests/test-stage233-story-request-and-output-contract.js",
    "tests/test-stage237-story-architecture.js",
    "tests/test-stage252-story-fidelity.js",
    "tests/test-stage254-runtime-integration.js",
    "tests/test-stage254-verified-fidelity-context.js",
]
export_root.mkdir(parents=True, exist_ok=True)
exported = []
# Also capture browser-loaded narrative/story modules and their script loader.
for src in root.rglob("*"):
    if not src.is_file() or src.suffix.lower() not in {".js", ".html"}:
        continue
    rel = src.relative_to(root).as_posix()
    name = src.name.lower()
    if src.suffix.lower() == ".html" and name == "index.html":
        candidates.append(rel)
    elif re.search(r"(story|narrative|original|memory|creative|lyric)", name):
        candidates.append(rel)

for rel in dict.fromkeys(candidates):
    src = root / rel
    if src.is_file():
        dst = export_root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
        exported.append(f"{rel} ({src.stat().st_size} bytes)")
    elif rel in {"www/app.js", "android-wrapper/app/src/main/assets/app.js",
                 "android-wrapper/app/src/main/assets/www/app.js",
                 "android-wrapper/app/src/main/assets-runtime/www/app.js",
                 "data-backup.js"}:
        print(f"WARNING: expected test dependency missing from source: {rel}")

(export_root / "EXPORT_MANIFEST.txt").write_text(
    "Stage256 exact source export from verified Stage254 baseline\n" +
    "\n".join(exported) + "\n",
    encoding="utf-8",
)
print(f"Wrote {out} ({len(files)} matching files)")
print(f"Exported {len(exported)} exact runtime/test files to {export_root}")
