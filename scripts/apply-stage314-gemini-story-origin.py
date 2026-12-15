#!/usr/bin/env python3
"""Apply the Stage314 single-call, Gemini-originated story change to a Stage312 source tree."""
from pathlib import Path
import json, re, sys

root = Path(sys.argv[1]).resolve()
if not (root / "www/app.js").is_file() or not (root / "android-wrapper/app/build.gradle.kts").is_file():
    raise SystemExit("Not a complete MelodiDNA source tree")

def replace_once(path, old, new, label):
    text = path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"{label}: expected one exact match in {path}, found {count}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")

# 1) Remove local pre-generation of story seeds and the Stage302 local story engine.
app = root / "www/app.js"
text = app.read_text(encoding="utf-8")
text = re.sub(r"let activeAutoTopic = '';\s*", "", text, count=1)
text = re.sub(r"function commitSongThemeCycle\(\)\{[^\n]*\}\s*", "", text, count=1)
text = re.sub(r"function rememberTemplateChoice\(topic\)\{[^\n]*\}\s*", "", text, count=1)
text, n = re.subn(r"let activeAutoStorySeed=null;\s*function chooseFreshTopic\(\)\{[^\n]*\}\s*", "", text, count=1)
if n != 1:
    raise SystemExit("Stage314: could not remove the local story-seed generator")
text = text.replace("activeAutoStorySeed=null;activeAutoTopic=automaticStoryMode?chooseFreshTopic():userStoryRequest;", "")
text = text.replace("activeAutoStorySeed=null;activeAutoTopic=userStoryRequest||'Gemini-originated original human experience';", "")
text = text.replace("currentContext.autoStorySeed=automaticStoryMode?activeAutoStorySeed:null;", "currentContext.autoStorySeed=null;")
text = text.replace("currentContext.theme=userStoryRequest||activeAutoTopic;", "currentContext.theme=userStoryRequest||'Gemini-originated original human experience';")
text = text.replace("currentContext.songTheme=automaticStoryMode?(activeAutoStorySeed?.theme||'independently generated original theme'):'user-defined story premise';", "currentContext.songTheme=automaticStoryMode?'Gemini-originated original human experience':'user-defined story premise';")
text = text.replace("if(automaticStoryMode&&songThemeMode==='auto'&&normalizedOutput.text)commitSongThemeCycle();", "")
text, n = re.subn(r"if\(automaticStoryMode&&normalizedOutput\.text\)\{[\s\S]*?\}(?=if\(currentContext\.approvedStoryPlan)", "", text, count=1)
if n != 1:
    raise SystemExit("Stage314: could not remove legacy story-memory generator block")
text = re.sub(r"globalThis\.MelodyDnaStage302StoryEngine\?\.remember\(\{concept:currentContext\.stage302StoryConcept,[\s\S]*?title:last\?\.title\|\|titleMatch\?\.\[1\]\|\|''\}\);", "", text, count=1)
# Replace the old Stage302 story-plan construction block with one direct prompt build.
pattern = re.compile(
    r"// Stage257: legacy postGemini\('/api/story-plan'\) is intentionally bypassed;[\s\S]*?\nconst data=await postGemini\('/api/lyrics',prompt\);",
    re.M
)
replacement = """// Stage314: Gemini originates an unprompted story inside this one existing lyrics request.
currentContext.approvedStoryPlan=null;currentContext.autoStorySeed=null;currentContext.storyDiversityScore=null;
prompt=buildGeminiInstructionEnvelope('lyrics',currentContext,makeLyricsPrompt(currentContext));
$('aiStatus').textContent=automaticStoryMode?'Gemini özgün hikâyeyi ve sözleri tek istekte oluşturuyor…':'Kendi hikâye isteğin korunarak Gemini şarkı sözlerini oluşturuyor…';
const data=await postGemini('/api/lyrics',prompt);"""
text, n = pattern.subn(replacement, text, count=1)
if n != 1:
    raise SystemExit("Stage314: could not replace the Stage302 generation block")
if "MelodyDnaStage302StoryEngine" in text or "stage302StoryConcept" in text or "activeAutoStorySeed" in text or "chooseFreshTopic" in text:
    raise SystemExit("Stage314: obsolete local story engine references remain in app.js")
app.write_text(text, encoding="utf-8")

# 2) Stage287 sends no local seed; it tells Gemini to originate the premise in the same response.
p = root / "www/stage287-compact-human-songwriting.js"
text = p.read_text(encoding="utf-8")
text = text.replace("""    const automaticSeed = userBrief ? '' : cap(
      c.autoStorySeed && (c.autoStorySeed.storyBrief || c.autoStorySeed.topic), 1400
    );
    const storyEditorialDirective = userBrief ? '' : cap(c.autoStorySeed && c.autoStorySeed.writerDirective, 1500);
""", "")
text = text.replace("      topic: cap(c.theme || c.songTheme, 450),", "      topic: userBrief ? cap(c.theme || c.songTheme, 450) : 'Gemini: originate a fresh, coherent human-experience story inside this lyrics response',")
text = text.replace("      automaticStorySeed: automaticSeed,\n      storyEditorialDirective,\n", "      storyOrigin: userBrief ? 'Preserve the user-supplied story idea.' : 'Gemini originates a fresh human-experience story inside this same lyrics response; no prewritten seed or separate planner.',\n")
text = text.replace("    const automaticStoryMode = !userBrief && !!automaticSeed;", "    const automaticStoryMode = !userBrief;")
text = text.replace("'HUMAN ORIGINALITY: Build freshness from human experience, action, relationship, conflict and choice, not prop substitution. Treat story seeds as direction, not a checklist.',", "'HUMAN ORIGINALITY: If the user gives no story idea, originate a fresh, coherent human-experience premise yourself inside this same lyrics response before writing. Build freshness from people, behaviour, relationships, conflict, choices and consequences—not prop substitution. Do not use a prewritten seed or external story plan.',")
if "automaticSeed" in text or "storyEditorialDirective" in text:
    raise SystemExit("Stage314: Stage287 still contains a local story seed field")
p.write_text(text, encoding="utf-8")

# 3) Stage288 makes Gemini the author of the story when no user premise is supplied.
p = root / "www/stage288-complete-prompt-synthesis.js"
text = p.read_text(encoding="utf-8")
text = text.replace(
    "if(automaticStoryMode===true) lines.push('AUTOMATIC STORY MODE: use the supplied Stage302/303 human-story concept as optional narrative grounding; preserve its people and meaningful situation, but do not let it impose a plot on a groove-led song.');",
    "if(automaticStoryMode===true) lines.push('AUTOMATIC STORY ORIGIN: The user has not supplied a story idea. Create an original, coherent human-experience premise yourself within this single lyrics-generation response, then write the song from it. First settle on a believable person or relationship, a meaningful situation or event, a genuine tension or choice, and an emotional consequence. Vary the subject, characters, conflict, point of view and narrative form across generations. Do not select or receive a prewritten story seed, do not call a separate planner, and do not create a separate story-engine step. Keep the story compact or groove-led when the primary Music DNA calls for it.');"
)
text = text.replace(
    "if(automaticStoryMode===true) sections.push('AUTOMATIC STORY MODE: Keep the supplied Stage302/311 human situation, central event, relationship and tension recognizable. Do not mechanically include every planning field or force the suggested outcome. For groove-led music, keep the human moment concise and let motif, response or emotional shift carry the song.');",
    "if(automaticStoryMode===true) sections.push('AUTOMATIC STORY ORIGIN: No user story idea was supplied. Gemini must originate the story itself inside this same response before writing the lyrics. Create a fresh, believable human situation with people, an event or meaningful circumstance, a real tension or choice, and an earned emotional movement. Vary themes, characters, relationships, conflicts, viewpoints, scenes and narrative forms; do not recycle a familiar template or swap only the objects. Objects and places are optional and must arise naturally, with no ban or quota. Do not rely on a supplied story seed, local story engine, separate planner, extra API call or second Gemini request.');"
)
text = text.replace(
    "Preserve the core human situation and tension in an automatic story seed; the seed is not a line-by-line checklist. Invent the scene, dialogue, motives, pacing and emotional movement freely.",
    "When no user premise is supplied, originate the core human situation and tension yourself inside this same response. Invent the scene, dialogue, motives, pacing and emotional movement freely; do not use a prewritten story seed."
)
if "Stage302/303 human-story concept" in text or "supplied Stage302/311 human situation" in text:
    raise SystemExit("Stage314: Stage288 contains an obsolete automatic-seed instruction")
p.write_text(text, encoding="utf-8")

# 4) Stop loading the local story generator; remove it from shipped runtime mirrors.
html = root / "www/index.html"
text = html.read_text(encoding="utf-8")
text = text.replace('<script src="stage302-human-story-engine.js" defer></script>', "")
text = text.replace("8.5.55", "8.5.57").replace("Stage312", "Stage314").replace("Build 155", "Build 157")
html.write_text(text, encoding="utf-8")

mirrors = [
    root,
    root / "www",
    root / "android-wrapper/app/src/main/assets",
    root / "android-wrapper/app/src/main/assets/www",
    root / "android-wrapper/app/src/main/assets-runtime/www",
]
for name in ["app.js", "index.html", "stage287-compact-human-songwriting.js", "stage288-complete-prompt-synthesis.js"]:
    source = root / "www" / name
    for directory in mirrors:
        target = directory / name
        if directory != root / "www":
            target.write_bytes(source.read_bytes())
for directory in mirrors:
    old = directory / "stage302-human-story-engine.js"
    if old.exists():
        old.unlink()

# 5) Release identity and synchronized manifests.
gradle = root / "android-wrapper/app/build.gradle.kts"
g = gradle.read_text(encoding="utf-8")
g = g.replace("versionCode = 155", "versionCode = 157").replace('versionName = "8.5.55"', 'versionName = "8.5.57"')
gradle.write_text(g, encoding="utf-8")

for manifest_path in [
    root / "BUILD_MANIFEST.json",
    root / "www/BUILD_MANIFEST.json",
    root / "android-wrapper/BUILD_MANIFEST.json",
    root / "android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",
    root / "android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",
    root / "android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json",
]:
    data = json.loads(manifest_path.read_text(encoding="utf-8"))
    data["version"] = "8.5.57"
    data["stage"] = 314
    data["phase_label"] = "Stage314 Gemini-originated story in the single lyrics request"
    data["android"].update({"version_code": 157, "version_name": "8.5.57", "target_version_name": "8.5.57", "configured_version_name": "8.5.57", "version_code_status": "VERIFIED"})
    data["render_target"] = "Stage314 client-only prompt and story-origin change. Render backend, API routes, secrets and deployment settings remain unchanged."
    data.setdefault("changes", []).append("Stage314 removes the local Stage302 story-seed generator from the active runtime. When no story idea is supplied, Gemini originates a coherent human-experience premise inside the existing single /api/lyrics response; user-provided story ideas remain authoritative. No extra Gemini call, planner, local story engine, score gate or automatic full-song rewrite.")
    data.setdefault("preserved", []).append("Stage314 preserves the seven Stage285 genre recipes, Stage288 ordered editorial, selected language and primary Music DNA, Styles + Lyrics contract, advisory scoring and user-controlled section rewrite.")
    manifest_path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

package = {
    "package_stage": 314,
    "application_version": "8.5.57",
    "android_version_code": 157,
    "application_id": "com.songdna.studio",
    "source_base": {
        "stage": 312,
        "workflow_run_id": 49634365205,
        "source_zip_sha256": "b0fc1247e5b5b4bc126db155ac4b095635d645a6987fed89869f62086a9d3618"
    },
    "prompt_architecture": {
        "active_composer": "Stage288 ordered editorial with Stage285 primary-genre recipes",
        "automatic_story_origin": "Gemini authors the premise and lyrics within one existing /api/lyrics request",
        "user_story_priority": True,
        "prompt_calls": 1,
        "local_story_generator": False,
        "extra_planner": False,
        "score_gate": False,
        "automatic_full_song_rewrite": False
    },
    "preserved": {
        "primary_music_dna": True,
        "selected_song_language": True,
        "seven_stage285_genre_recipes": True,
        "styles_and_lyrics_output_contract": True,
        "advisory_scoring": True,
        "user_selected_section_editing": True,
        "render_changed": False,
        "backend_changed": False
    }
}
(root / "BUILD_PACKAGE_MANIFEST_STAGE314.json").write_text(json.dumps(package, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# Synchronize manifests to all mirrored runtime locations.
for manifest_path in [
    root / "www/BUILD_MANIFEST.json",
    root / "android-wrapper/BUILD_MANIFEST.json",
    root / "android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",
    root / "android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json",
    root / "android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json",
]:
    manifest_path.write_bytes((root / "BUILD_MANIFEST.json").read_bytes())

print("Stage314 patch applied and runtime mirrors synchronized.")
