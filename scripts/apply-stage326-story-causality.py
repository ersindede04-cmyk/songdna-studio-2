#!/usr/bin/env python3
"""Stage326: strengthen story causality and section progression in existing prompt owners."""
from pathlib import Path
import json, shutil, sys

root = Path(sys.argv[1]).resolve()
manifest = json.loads((root / "BUILD_MANIFEST.json").read_text())
if (manifest.get("stage"), manifest.get("version"), manifest.get("android", {}).get("version_code")) != (325, "8.5.68", 168):
    raise SystemExit("Expected exact Stage325 source (8.5.68 / versionCode 168)")
mirrors = [root, root/"www", root/"android-wrapper/app/src/main/assets", root/"android-wrapper/app/src/main/assets/www", root/"android-wrapper/app/src/main/assets-runtime/www"]
if not all(p.is_dir() for p in mirrors):
    raise SystemExit("A required runtime mirror is missing")

def replace_once(text, old, new, label):
    n = text.count(old)
    if n != 1:
        raise SystemExit(f"Expected exactly one anchor for {label}; found {n}")
    return text.replace(old, new, 1)

# Edit only existing Stage307 prompt sections. No new prompt section or Gemini call.
prompt_path = root / "stage288-complete-prompt-synthesis.js"
prompt = prompt_path.read_text()
replacements = [
("      '2. COHERENT STORY BEFORE LYRICS: '+(storySeed?'DOMINANT STORY SEED (creative input, not a checklist): '+JSON.stringify(storySeed)+'. ':'No automatic story seed was selected. ')+'Use one connected human situation. Before writing, silently establish what the person wants, what changes the situation, the real obstacle, the consequential action or choice, and what follows. Keep cause and effect believable. Do not combine unrelated random prompts or default to a familiar relationship-breakup arc. For a user-provided brief, preserve its premise and build only coherent connective events. Do not show a plan; write the song in this same response.',",
 "      '2. STORY CAUSE: '+(storySeed?'DOMINANT STORY SEED: '+JSON.stringify(storySeed)+'. ':'No automatic seed. ')+'For story-led songs, clarify who is involved and their relationship, what the protagonist wants, the obstacle, the event or choice that changes things, the stakes and result. Show the chain—situation, pressure, action, result—in the lyrics. Keep motives clear; preserve user facts. No unexplained return or convenient resolution. Do not force plots onto portraits, dance vocals or emotional moments.',"),
("      '5. FORM AND HOOK: Choose only the sections and phrase density that serve this song and groove; do not force a universal structure or rhyme scheme. Give the chorus or recurring motif one specific, memorable thought. Each return must develop it, not paraphrase it. Groove-led forms may use concise motifs, call-and-response or evolving repetition.',",
 "      '5. FORM AND HOOK: Choose sections that serve the song; do not force structure or rhyme. Give the chorus or recurring motif one specific, memorable thought that is singable—not a plot summary or explanation. Each return deepens it. Groove-led forms may use concise motifs, call-and-response or evolving repetition.',"),
("      '6. STORY AND DETAIL: Let actions, choices and consequences carry the emotion. Use objects, places and sensory details only when they serve the situation; never add decorative inventories, quotas or object bans. Avoid repeating the same underlying conflict, action sequence or resolution from recent songs. Recent history: '+(c.storyDiversityGuidance||'No recent story memory is available.'),",
 "      '6. STORY PROGRESSION: For story-led songs, Verse 1 sets situation/tension; Verse 2 adds a new fact, action or consequence, not a paraphrase. Bridge, if used, shifts perspective or reveals a cost. Let the event determine the ending; avoid default reconciliation, self-liberation or new-start arcs. Details reveal character or affect events. Recent history: '+(c.storyDiversityGuidance||'No recent story memory is available.'),"),
("      '8. FINAL CHECK: Verify narrator and tense consistency, cause and effect, each section’s distinct job, hook development, natural stress, breath and singability. Repair only genuine defects and preserve strong lines. Return no plan, explanation or score.'",
 "      '8. FINAL CHECK: Can listeners follow who is involved, what happened and what changed? Check point of view, pronouns, time and cause/effect. Apply section 3; preserve strong lines and repair genuine defects. Return no plan, explanation or score.'")
]
for old, new in replacements:
    prompt = replace_once(prompt, old, new, "Stage307 story/form prompt")
prompt_path.write_text(prompt)

# Bring the canonical written standard into line with the active prompt without adding a new layer.
standard_path = root / "docs/GENERAL-SONGWRITING-AND-EDITORIAL-QUALITY-STANDARD.md"
standard = standard_path.read_text()
old = "- Dinleyicinin anlayabilmesi gereken temel bağlar: kim anlatıyor, ne istiyor, ne oldu veya ne değişti, bunun neden önemi var ve sonuçta ne farklılaştı.\n- Kıtalar aynı duyguyu eş anlamlılarla tekrar etmek yerine hikâyeye yeni bilgi, davranış, karar, bakış veya duygusal gelişim eklemelidir."
new = "- Dinleyicinin anlayabilmesi gereken temel bağlar: kim anlatıyor, kimlerle hangi ilişki içinde, ne istiyor, hangi somut olay veya karar durumu değiştiriyor, ne risk altında ve bunun sonucunda ne farklılaşıyor. Her ayrıntının açıkça söylenmesi gerekmez; ancak merkezi neden-sonuç bağı anlaşılmalıdır.\n- Hikâye ilerliyorsa her yeni bölüm öncekinin eş anlamlı tekrarı olmamalı; yeni bilgi, eylem, karar, bedel, bakış değişimi veya sonuç eklemelidir. İkinci kıta ilk kıtayı başka kelimelerle anlatmamalıdır. Bridge varsa yeni bir gerçek, sonuç, bakış açısı veya karar getirmelidir."
standard = replace_once(standard, old, new, "canonical story principles")
old = "- Verse bölümleri aynı anlatı dünyasında kalır ve gerektiğinde ilerleme sağlar.\n- Pre-chorus, nakarata duygusal veya düşünsel geçiş sunabilir; zorunlu değildir.\n- Nakarat şarkının merkezindeki tek güçlü düşünceyi/duygusal gerçeği özgün, anlaşılır, melodik ve hatırlanabilir biçimde taşır."
new = "- Verse 1, hikâye anlatılıyorsa ilişkiyi, somut durumu ve temel gerilimi kurar. Verse 2 yeni bir bilgi, eylem veya sonucu getirerek durumu ilerletir; ilk kıtayı yeniden anlatmaz. Her şarkı olay örgüsü taşımak zorunda değildir.\n- Pre-chorus, nakarata duygusal veya düşünsel geçiş sunabilir; zorunlu değildir.\n- Nakarat şarkının merkezindeki tek güçlü düşünceyi/duygusal gerçeği özgün, anlaşılır, melodik ve hatırlanabilir biçimde taşır. Olayı özetleyen uzun açıklamaya veya aynı duyguyu tekrarlayan soru dizisine dönüşmez."
standard = replace_once(standard, old, new, "canonical section functions")
old = "- Bridge bakış açısını, kararı veya duygusal anlamı geliştirmeli; yeni bir şey katmıyorsa zorunlu değildir.\n- Son nakarat, mümkünse önceki anlatının kazandırdığı yeni anlamı hissettirir; her zaman kelime değişikliği şart değildir."
new = "- Bridge, kullanılıyorsa bir bedeli, yeni bilgiyi, bakış değişimini veya kararı ortaya koymalı; yeni bir şey katmıyorsa zorunlu değildir.\n- Sonuç, olayların doğal devamı olmalıdır. Her şarkı barışma, ayrılık, kendini kurtarma veya yeni başlangıçla bitmek zorunda değildir; açık uçlu gerilim, uzlaşma, kayıp, mizah, pratik değişim veya süren bir ilişki de olayın gerçek sonucuna uygunsa kullanılabilir.\n- Son nakarat, mümkünse önceki anlatının kazandırdığı yeni anlamı hissettirir; her zaman kelime değişikliği şart değildir."
standard = replace_once(standard, old, new, "canonical outcome policy")
standard_path.write_text(standard)

# Advance historical regression tests to the new active release identity.
identity_files = [
    "tests/test-stage320-editorial-reliability.js",
    "tests/test-stage321-prompt-ownership.js",
    "tests/test-stage322-styles-core-prompt.js",
    "tests/test-stage323-audit-reuse.js",
    "tests/test-stage324-prompt-deduplication.js",
    "tests/test-stage325-natural-expression-governance.js",
]
for rel in identity_files:
    f = root / rel
    s = f.read_text()
    s = s.replace("manifest.stage,324", "manifest.stage,326").replace("m.stage,324", "m.stage,326")
    s = s.replace("manifest.stage,325", "manifest.stage,326").replace("m.stage,325", "m.stage,326")
    s = s.replace("manifest.version,'8.5.67'", "manifest.version,'8.5.69'").replace("m.version,'8.5.67'", "m.version,'8.5.69'")
    s = s.replace("manifest.version,'8.5.68'", "manifest.version,'8.5.69'").replace("m.version,'8.5.68'", "m.version,'8.5.69'")
    s = s.replace("manifest.android.version_code,167", "manifest.android.version_code,169").replace("m.android.version_code,167", "m.android.version_code,169")
    s = s.replace("manifest.android.version_code,168", "manifest.android.version_code,169").replace("m.android.version_code,168", "m.android.version_code,169")
    s = s.replace("versionCode = 167", "versionCode = 169").replace("versionCode = 168", "versionCode = 169")
    s = s.replace('versionName = "8\\.5\\.67"', 'versionName = "8\\.5\\.69"').replace('versionName = "8\\.5\\.68"', 'versionName = "8\\.5\\.69"')
    s = s.replace("Stage324 release identity", "Stage326 release identity").replace("Stage325 release identity", "Stage326 release identity")
    if rel.endswith("test-stage320-editorial-reliability.js"):
        s = s.replace("2. COHERENT STORY BEFORE LYRICS", "2. STORY CAUSE")
        s = s.replace("same underlying conflict, action sequence or resolution", "avoid default reconciliation, self-liberation or new-start arcs")
        s = s.replace("Verify narrator and tense consistency", "Check point of view, pronouns, time and cause/effect")
        s = s.replace("assert.match(prompt,/Check point of view, pronouns, time and cause/effect/);", "assert.ok(prompt.includes('Check point of view, pronouns, time and cause/effect'));")
        s = s.replace("8\\.5\\.67 · Stage324 · Build 167", "8\\.5\\.69 · Stage326 · Build 169")
        s = s.replace("8\\.5\\.68 · Stage325 · Build 168", "8\\.5\\.69 · Stage326 · Build 169")
    if rel.endswith("test-stage324-prompt-deduplication.js"):
        s = s.replace("6. STORY AND DETAIL:", "6. STORY PROGRESSION:")
    if rel.endswith("test-stage325-natural-expression-governance.js"):
        s = s.replace("BUILD_PACKAGE_MANIFEST_STAGE325.json", "BUILD_PACKAGE_MANIFEST_STAGE326.json")
    f.write_text(s)

# Keep Stage288 byte-identical in every shipped webview mirror.
for d in mirrors[1:]:
    shutil.copy2(prompt_path, d / prompt_path.name)

manifest_paths = [root/"BUILD_MANIFEST.json", root/"www/BUILD_MANIFEST.json", root/"android-wrapper/BUILD_MANIFEST.json", root/"android-wrapper/app/src/main/assets/BUILD_MANIFEST.json", root/"android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json", root/"android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json"]
manifest = json.loads(manifest_paths[0].read_text())
manifest.update(stage=326, version="8.5.69", phase_label="Story causality and natural expression")
manifest.setdefault("android", {}).update(version_code=169, version_name="8.5.69", target_version_name="8.5.69", configured_version_name="8.5.69")
manifest["stage326_story_causality"] = {
    "prompt_owner": "existing Stage307 sections 2, 5, 6 and 8 in stage288-complete-prompt-synthesis.js",
    "explicit_character_relationship_motivation_stakes": True,
    "causal_chain_situation_pressure_action_result": True,
    "section_progression_and_consequences": True,
    "ending_not_forced_to_reconcile_or_start_over": True,
    "chorus_not_plot_summary_or_repeated_question_list": True,
    "natural_language_owner_preserved": "Stage325 section 3 LANGUAGE",
    "additional_gemini_calls": 0,
    "new_prompt_layer": False,
    "new_delivery_gate": False,
    "automatic_full_song_rewrite": False,
    "backend_changed": False,
    "render_changed": False,
    "render_deployed": False
}
manifest.setdefault("changes", []).append("Stage326: strengthen existing story-causality, hook, section-progression and final-check instructions; retain Stage325 natural-expression rule; add zero Gemini calls.")
for f in manifest_paths:
    f.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n")

pkg = json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE325.json").read_text())
pkg.update(package_stage=326, application_version="8.5.69", android_version_code=169, base_stage=325, focus="Clear story causality, section progression and natural expression in existing prompt")
pkg.setdefault("preserved", {}).update({
    "story_causality_and_character_motivation": True,
    "specific_stakes_and_consequences": True,
    "verse_two_adds_new_development": True,
    "bridge_optional_and_changes_story": True,
    "ending_not_forced": True,
    "chorus_concise_and_song_specific": True,
    "stage325_phrase_level_natural_language": True,
    "additional_gemini_calls": 0,
    "new_prompt_layer": False,
    "new_delivery_gate": False,
    "automatic_full_song_rewrite": False,
    "backend_changed": False,
    "render_changed": False,
    "render_deployed": False
})
pkg.setdefault("verification", {}).update({"node_tests": "pending CI", "android_debug_apk": "pending CI", "real_gemini_lyric_quality": "requires matched live generations", "real_gemini_prompt_tokens": "requires live usage telemetry", "physical_device_install": "not tested"})
package_paths = [root/"BUILD_PACKAGE_MANIFEST_STAGE326.json", root/"www/BUILD_PACKAGE_MANIFEST_STAGE326.json", root/"android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE326.json", root/"android-wrapper/app/src/main/assets/BUILD_PACKAGE_MANIFEST_STAGE326.json", root/"android-wrapper/app/src/main/assets/www/BUILD_PACKAGE_MANIFEST_STAGE326.json", root/"android-wrapper/app/src/main/assets-runtime/www/BUILD_PACKAGE_MANIFEST_STAGE326.json"]
for f in package_paths:
    f.write_text(json.dumps(pkg, ensure_ascii=False, indent=2) + "\n")

gradle_path = root/"android-wrapper/app/build.gradle.kts"
gradle = gradle_path.read_text()
gradle = replace_once(gradle, "versionCode = 168", "versionCode = 169", "Gradle versionCode")
gradle = replace_once(gradle, 'versionName = "8.5.68"', 'versionName = "8.5.69"', "Gradle versionName")
gradle_path.write_text(gradle)

for d in mirrors:
    html_path = d/"index.html"
    html = html_path.read_text()
    html = replace_once(html, "MelodiDNA 8.5.68 · Stage325", "MelodiDNA 8.5.69 · Stage326", "HTML title " + str(d))
    html = replace_once(html, "8.5.68 · Stage325 · Build 168", "8.5.69 · Stage326 · Build 169", "HTML About identity " + str(d))
    html_path.write_text(html)

print("Stage326 story-causality revision applied to existing prompt owners; no new Gemini call or prompt layer.")
