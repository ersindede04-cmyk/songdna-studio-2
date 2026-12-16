#!/usr/bin/env python3
"""Apply the Stage318 unified story-loop overlay to a verified Stage317 source tree."""
from pathlib import Path
import json
import shutil
import sys

root = Path(sys.argv[1]).resolve()
manifest_path = root / "BUILD_MANIFEST.json"
manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
if (manifest.get("stage") != 317 or manifest.get("version") != "8.5.60"
        or manifest.get("android", {}).get("version_code") != 160):
    raise SystemExit("Stage318 requires verified Stage317 / 8.5.60 / versionCode 160 source")
if manifest.get("android", {}).get("application_id") != "com.songdna.studio":
    raise SystemExit("Unexpected Android application ID")

dirs = [
    root,
    root / "www",
    root / "android-wrapper/app/src/main/assets",
    root / "android-wrapper/app/src/main/assets/www",
    root / "android-wrapper/app/src/main/assets-runtime/www",
]
for directory in dirs:
    if not directory.is_dir():
        raise SystemExit("Missing runtime mirror: " + str(directory))

source = root / "stage315-editorial-story-engine.js"
if not source.is_file():
    raise SystemExit("Missing Stage318 story-loop engine")
for directory in dirs[1:]:
    shutil.copy2(source, directory / source.name)

# Amend the existing Stage288 story-design paragraph in place; do not add a new prompt layer.
composer_path = root / "stage288-complete-prompt-synthesis.js"
composer = composer_path.read_text(encoding="utf-8")
old_story = "'5. STORY EDITORIAL DESIGN: Originality comes from a believable human situation, motive, relationship, conflict, choice and consequence. '+(automaticStoryMode===true?'The user supplied no story premise. Use the following MelodiDNA creative territory as ingredients, not as a fixed plot or checklist; Gemini invents the actual people, events, dialogue, scenes and emotional movement in this same lyrics response.':'The user supplied the story premise. Preserve its people, facts, relationships, requested events and intent; do not replace it with an automatic concept.')+' '+(c.editorialStory?.writerBrief||''),"
new_story = "'5. STORY EDITORIAL DESIGN: Originality comes from a believable human situation, motive, relationship, conflict, choice and consequence. '+(automaticStoryMode===true?'The user supplied no story premise. Use the following concise story-loop cues as optional ingredients, not a fixed plot or checklist. Vary narrative form and emotional movement as well as subject; do not default to silence, distance, regret, separation or acceptance when another human experience fits. Gemini invents the actual people, events and scenes in this same lyrics response.':'The user supplied the story premise. Preserve its people, facts, relationships, requested events and intent; do not replace it with an automatic concept or narrative template.')+' '+(c.editorialStory?.writerBrief||''),"
if old_story not in composer:
    raise SystemExit("Stage318 could not find the single Stage317 story-design paragraph")
composer = composer.replace(old_story, new_story, 1)
composer_path.write_text(composer, encoding="utf-8")
for directory in dirs[1:]:
    shutil.copy2(composer_path, directory / composer_path.name)

identity_pairs = [
    ("8.5.60 · Stage317 · Build 160", "8.5.61 · Stage318 · Build 161"),
    ("MelodiDNA 8.5.60 · Stage317", "MelodiDNA 8.5.61 · Stage318"),
]
for directory in dirs:
    html_path = directory / "index.html"
    html = html_path.read_text(encoding="utf-8")
    for old, new in identity_pairs:
        if old not in html:
            raise SystemExit("Missing Stage317 release identity in " + str(html_path) + ": " + old)
        html = html.replace(old, new)
    html_path.write_text(html, encoding="utf-8")

gradle_path = root / "android-wrapper/app/build.gradle.kts"
gradle = gradle_path.read_text(encoding="utf-8")
if 'versionCode = 160' not in gradle or 'versionName = "8.5.60"' not in gradle:
    raise SystemExit("Gradle identity is not Stage317")
gradle = gradle.replace("versionCode = 160", "versionCode = 161", 1)
gradle = gradle.replace('versionName = "8.5.60"', 'versionName = "8.5.61"', 1)
gradle_path.write_text(gradle, encoding="utf-8")

manifest["stage"] = 318
manifest["version"] = "8.5.61"
manifest["phase_label"] = "Stage318 — unify Stage270 natural songwriting with a broader story loop for narrative-form and emotional-register diversity"
manifest["render_target"] = "Stage318 client-side story-loop refinement only. Backend, API, Render and deployment settings remain unchanged."
manifest.setdefault("android", {}).update({
    "version_code": 161,
    "version_name": "8.5.61",
    "target_version_name": "8.5.61",
    "configured_version_name": "8.5.61",
    "build_ready": True,
})
change = ("Stage318: combine Stage270 meaning-first natural-language writing with Stage315/317 story selection; "
          "add cooldown-controlled narrative form, emotional register and dramatic movement; use up to three "
          "recent suggested story directions as a soft anti-repeat hint; keep one existing story-design prompt "
          "section, one Lyrics request, user-story priority, and no object bans.")
manifest.setdefault("changes", []).append(change)
manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

package = {
    "package_stage": 318,
    "application_version": "8.5.61",
    "android_version_code": 161,
    "application_id": "com.songdna.studio",
    "base": {
        "stage": 317,
        "version": "8.5.60",
        "workflow_run_id": 49695218246,
        "artifact_id": 16951423715,
    },
    "model": {
        "name": "MelodiDNA Unified Story Loop",
        "narrative_form_options": 12,
        "emotional_register_options": 12,
        "dramatic_movement_options": 12,
        "recent_mode_cooldown": 5,
        "recent_story_guidance_items": 3,
        "recent_guidance_max_characters": 480,
        "story_axes_are_optional_cues": True,
        "user_story_overrides_automatic_cues": True,
        "no_fixed_plot_or_story_arc": True,
        "no_object_bans": True,
        "confirmed_lyric_derived_memory_priority": True,
    },
    "preserved": {
        "stage270_natural_language_and_meaning_before_rhyme": True,
        "stage287_compact_single_lyrics_envelope": True,
        "stage288_single_primary_music_dna_and_story_design_section": True,
        "lyrics_api_calls_added": 0,
        "extra_generation_passes": 0,
        "new_prompt_layers_added": 0,
        "score_gate": False,
        "automatic_full_song_rewrite": False,
        "backend_changed": False,
        "render_deployed": False,
        "styles_plus_lyrics_contract_preserved": True,
    },
}
package_text = json.dumps(package, ensure_ascii=False, indent=2) + "\n"
for directory in dirs:
    (directory / "BUILD_MANIFEST.json").write_text(manifest_path.read_text(encoding="utf-8"), encoding="utf-8")
    (directory / "BUILD_PACKAGE_MANIFEST_STAGE318.json").write_text(package_text, encoding="utf-8")

print("PASS: Stage318 overlay applied to all five runtime mirrors.")
print("PASS: Stage270/287/288 writing core preserved; one story-design section and one Lyrics request retained.")
print("PASS: Android release identity advanced to 8.5.61 / Stage318 / Build 161.")
print("PASS: Backend, API and Render remain unchanged.")
