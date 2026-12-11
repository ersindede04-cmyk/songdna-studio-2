#!/usr/bin/env python3
import pathlib, re, sys

root = pathlib.Path(sys.argv[1]).resolve()
out = pathlib.Path(sys.argv[2])
skip = {".git", "node_modules", "build", "dist", ".gradle", "android-wrapper"}
extensions = {".js", ".mjs", ".cjs", ".ts", ".json", ".py"}
terms = re.compile(r"STAGE159|STAGE160|STAGE254|story.?blend|story.?plan|lyrics.?generation|generateLyrics|lyric.?prompt|songwriter|Gemini", re.I)
files = []
for p in root.rglob("*"):
    if not p.is_file() or p.suffix.lower() not in extensions:
        continue
    if any(part in skip for part in p.parts) or p.name.startswith(".env"):
        continue
    try:
        text = p.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        continue
    if terms.search(text):
        files.append((p, text))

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
print(f"Wrote {out} ({len(files)} matching files)")
