#!/usr/bin/env python3
"""Stage325: enforce phrase-level natural-language guidance in the existing lyric prompt."""
from pathlib import Path
import json, shutil, sys

root = Path(sys.argv[1]).resolve()
m = json.loads((root / "BUILD_MANIFEST.json").read_text())
if (m.get("stage"), m.get("version"), m.get("android", {}).get("version_code")) != (324, "8.5.67", 167):
    raise SystemExit("Expected exact Stage324 source (8.5.67 / versionCode 167)")
dirs = [root, root/"www", root/"android-wrapper/app/src/main/assets", root/"android-wrapper/app/src/main/assets/www", root/"android-wrapper/app/src/main/assets-runtime/www"]
if not all(d.is_dir() for d in dirs):
    raise SystemExit("Runtime mirror missing")

def replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one anchor for {label}; found {count}")
    return text.replace(old, new, 1)

# Stage288 remains the single owner of language instructions: no extra Gemini call.
p = root / "stage288-complete-prompt-synthesis.js"
s = p.read_text()
old = "      '3. LANGUAGE: Write directly in '+language+' with native grammar, idiom, natural word order and believable collocations. Every line must mean what it says and sound like something this narrator could naturally say or sing. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice to complete a rhyme. Keep the voice vivid and adult, not flat or simplistic.',"
new = "      '3. LANGUAGE: Write directly in '+language+' with native grammar, idiom, natural word order and believable collocations. Every line must mean what it says and sound like something this narrator could naturally say or sing in this context. A grammatically possible line can still be unnatural: judge the complete phrase and sentence, not isolated words. Never use a strained collocation, unclear/decorative metaphor or inversion merely to sound poetic, fill meter or rhyme. If a native speaker would not naturally say or sing it here, rewrite the whole phrase or sentence rather than patching one word. Keep poetic imagery when its meaning is clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice to complete a rhyme. Keep the voice vivid and adult, not flat or simplistic.',"
s = replace_once(s, old, new, "Stage288 natural-language owner")
p.write_text(s)

# Update prior release-identity assertions to Stage325 while preserving their behavioral coverage.
updates = {
 "tests/test-stage320-editorial-reliability.js": [
  ("assert.equal(manifest.stage,324);assert.equal(manifest.version,'8.5.67');assert.equal(manifest.android.version_code,167);", "assert.equal(manifest.stage,325);assert.equal(manifest.version,'8.5.68');assert.equal(manifest.android.version_code,168);"),
  ('assert.match(gradle,/versionCode = 167/);assert.match(gradle,/versionName = "8\\.5\\.67"/);', 'assert.match(gradle,/versionCode = 168/);assert.match(gradle,/versionName = "8\\.5\\.68"/);'),
  ('/8\\.5\\.67 · Stage324 · Build 167/', '/8\\.5\\.68 · Stage325 · Build 168/')
 ],
 "tests/test-stage321-prompt-ownership.js": [
  ("assert.equal(m.stage,324);assert.equal(m.version,'8.5.67');assert.equal(m.android.version_code,167);", "assert.equal(m.stage,325);assert.equal(m.version,'8.5.68');assert.equal(m.android.version_code,168);"),
  ('assert.match(g,/versionCode = 167/);assert.match(g,/versionName = "8\\.5\\.67"/);', 'assert.match(g,/versionCode = 168/);assert.match(g,/versionName = "8\\.5\\.68"/);')
 ],
 "tests/test-stage322-styles-core-prompt.js": [
  ("assert.equal(m.stage,324);assert.equal(m.version,'8.5.67');assert.equal(m.android.version_code,167);", "assert.equal(m.stage,325);assert.equal(m.version,'8.5.68');assert.equal(m.android.version_code,168);"),
  ('assert.match(g,/versionCode = 167/);assert.match(g,/versionName = "8\\.5\\.67"/);', 'assert.match(g,/versionCode = 168/);assert.match(g,/versionName = "8\\.5\\.68"/);')
 ],
 "tests/test-stage323-audit-reuse.js": [
  ("assert.equal(m.stage,324);assert.equal(m.version,'8.5.67');assert.equal(m.android.version_code,167);", "assert.equal(m.stage,325);assert.equal(m.version,'8.5.68');assert.equal(m.android.version_code,168);"),
  ('assert.match(g,/versionCode = 167/);assert.match(g,/versionName = "8\\.5\\.67"/);', 'assert.match(g,/versionCode = 168/);assert.match(g,/versionName = "8\\.5\\.68"/);')
 ],
 "tests/test-stage324-prompt-deduplication.js": [
  ("assert.equal(m.stage,324);assert.equal(m.version,'8.5.67');assert.equal(m.android.version_code,167);", "assert.equal(m.stage,325);assert.equal(m.version,'8.5.68');assert.equal(m.android.version_code,168);"),
  ('assert.match(g,/versionCode = 167/);assert.match(g,/versionName = "8\\.5\\.67"/);', 'assert.match(g,/versionCode = 168/);assert.match(g,/versionName = "8\\.5\\.68"/);')
 ]
}
for rel, pairs in updates.items():
    f = root / rel
    text = f.read_text()
    for old_text, new_text in pairs:
        text = replace_once(text, old_text, new_text, rel + " release identity")
    if rel.endswith("test-stage320-editorial-reliability.js"):
        text = replace_once(text, "Stage324 release identity and five active runtime mirrors are synchronized", "Stage325 release identity and five active runtime mirrors are synchronized", rel + " title")
    elif "test-stage321" in rel or "test-stage322" in rel or "test-stage323" in rel:
        text = replace_once(text, "Stage324 release identity is synchronized", "Stage325 release identity is synchronized", rel + " title")
    f.write_text(text)

# Keep the five runtime copies byte-identical.
for d in dirs[1:]:
    shutil.copy2(p, d / p.name)

# Release identity and manifests.
gpath = root / "android-wrapper/app/build.gradle.kts"
g = gpath.read_text()
g = replace_once(g, "versionCode = 167", "versionCode = 168", "Gradle versionCode")
g = replace_once(g, 'versionName = "8.5.67"', 'versionName = "8.5.68"', "Gradle versionName")
gpath.write_text(g)

manifest_paths = [root/"BUILD_MANIFEST.json", root/"www/BUILD_MANIFEST.json", root/"android-wrapper/BUILD_MANIFEST.json", root/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json", root/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json", root/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
m = json.loads(manifest_paths[0].read_text())
m.update(stage=325, version="8.5.68", phase_label="Strict natural expression governance")
m.setdefault("android", {}).update(version_code=168, version_name="8.5.68", target_version_name="8.5.68", configured_version_name="8.5.68")
m["stage325_natural_expression_governance"] = {
 "prompt_owner":"stage288-complete-prompt-synthesis.js / section 3 LANGUAGE",
 "phrase_level_native_naturalness":True,
 "checks_complete_collocations_and_sentences":True,
 "rewrites_whole_phrase_when_one_word_patch_is_insufficient":True,
 "poetic_imagery_allowed_when_clear_and_earned":True,
 "preserves_primary_music_dna_and_selected_language":True,
 "additional_gemini_calls":0,
 "new_delivery_gate":False,
 "automatic_full_song_rewrite":False,
 "backend_changed":False,
 "render_changed":False,
 "render_deployed":False
}
m.setdefault("changes", []).append("Stage325: strengthen the existing Stage288 language instruction with phrase-level native-speaker plausibility, collocation and sentence naturalness checks; no new Gemini call or delivery gate.")
for f in manifest_paths:
    f.write_text(json.dumps(m, ensure_ascii=False, indent=2) + "\n")

pkg = json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE324.json").read_text())
pkg.update(package_stage=325, application_version="8.5.68", android_version_code=168, base_stage=324, focus="Phrase-level natural expression governance in the existing lyric prompt")
pkg.setdefault("preserved", {}).update({
 "phrase_level_natural_language_rule":True,"native_speaker_plausibility_check":True,
 "whole_phrase_repair_when_needed":True,"poetic_language_not_banned":True,
 "primary_music_dna_preserved":True,"selected_language_preserved":True,
 "additional_gemini_calls":0,"new_delivery_gate":False,"automatic_full_song_rewrite":False,
 "backend_changed":False,"render_changed":False,"render_deployed":False
})
pkg.setdefault("verification", {}).update({"node_tests":"pending CI","android_debug_apk":"pending CI","real_gemini_lyric_quality":"requires matched live generations","real_gemini_prompt_tokens":"requires live usage telemetry","physical_device_install":"not tested"})
for d in [root, root/"www", root/"android-wrapper", *dirs[1:]]:
    (d/"BUILD_PACKAGE_MANIFEST_STAGE325.json").write_text(json.dumps(pkg, ensure_ascii=False, indent=2) + "\n")

for d in dirs:
    h = d/"index.html"
    html = h.read_text()
    html = replace_once(html, "MelodiDNA 8.5.67 · Stage324", "MelodiDNA 8.5.68 · Stage325", "HTML title " + str(d))
    html = replace_once(html, "8.5.67 · Stage324 · Build 167", "8.5.68 · Stage325 · Build 168", "HTML About identity " + str(d))
    h.write_text(html)

print("Stage325 natural-expression overlay applied.")
