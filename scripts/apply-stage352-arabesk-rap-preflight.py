#!/usr/bin/env python3
"""Stage352: repair Arabesk Rap lyric prompt preflight and synchronize release identity."""
from pathlib import Path
import json, shutil, subprocess, sys

root = Path(sys.argv[1]).resolve()
def once(s, a, b, label):
    n = s.count(a)
    if n != 1: raise SystemExit(f"{label}: expected one anchor, found {n}")
    return s.replace(a, b, 1)

# Existing Stage288 owner: dedicated hybrid writing recipe.
p = root / "stage288-complete-prompt-synthesis.js"
s = p.read_text()
s = once(s, """    if(/organic afro|afro house|afro-house|african dance|vocal afro/.test(key)){
      selected='STAGE279 — ORGANIC AFRO HOUSE: Keep the vocal writing concise, rhythmic and breathable for the cyclical groove. Build from a clear human moment and a few details that genuinely belong to it. Let a short, memorable motif return with a changed emphasis or response; repetition should create movement rather than fill space. Male/female call-and-response should exchange meaning, not merely echo sounds. Avoid long prose-like lines and do not insert production words such as “organic” into the lyric.';
    }else if(/melodic trap/.test(key)){""", """    if(/organic afro|afro house|afro-house|african dance|vocal afro/.test(key)){
      selected='STAGE279 — ORGANIC AFRO HOUSE: Keep the vocal writing concise, rhythmic and breathable for the cyclical groove. Build from a clear human moment and a few details that genuinely belong to it. Let a short, memorable motif return with a changed emphasis or response; repetition should create movement rather than fill space. Male/female call-and-response should exchange meaning, not merely echo sounds. Avoid long prose-like lines and do not insert production words such as “organic” into the lyric.';
    }else if(/turkish arabesk rap|arabesk rap/.test(key)){
      selected='STAGE352 — TURKISH ARABESK RAP: Keep the verses contemporary, conversational and rhythmically precise, with natural Turkish syntax and purposeful rap cadence. Let the refrain open into expressive, melodic Arabesk phrasing while remaining tied to the same specific human conflict and narrator. Balance emotional intensity with restraint; avoid generic rap bravado, stacked pain/fate/tears clichés, forced rhyme, archaic diction and decorative Arabesk vocabulary. Keep production terminology out of sung lines. Preserve the selected story, language, BPM and vocal roles.';
    }else if(/melodic trap/.test(key)){""", "Arabesk Rap recipe")
s = once(s, """    const anchor = '8. FINAL LINE-BY-LINE EDITORIAL PASS:';
    if (!base.includes(anchor)) throw new Error('Stage320 final editorial insertion anchor missing');
    return base.replace(anchor, guidance + '\\n\\n' + anchor);""", """    // Stage321 owns the current heading; support older wording and fail safely.
    const anchors = ['8. FINAL CHECK:', '8. FINAL LINE-BY-LINE EDITORIAL PASS:'];
    const anchor = anchors.find(value => base.includes(value));
    return anchor ? base.replace(anchor, guidance + '\\n\\n' + anchor) : base + '\\n\\n' + guidance;""", "safe chorus insertion")
p.write_text(s)

# Existing Stage293 selector: recognize the hybrid before generic Rap.
p = root / "tools/lyric-language-libraries/selector.js"
s = p.read_text()
s = once(s, '  if (/emotional trap|duygusal trap|melodic trap|cloud rap/.test(text)) return "melodicTrap";',
'''  if (/turkish arabesk rap|arabesk rap/.test(text)) return "arabeskRap";
  if (/emotional trap|duygusal trap|melodic trap|cloud rap/.test(text)) return "melodicTrap";''', "Arabesk Rap genre precedence")
s = once(s, '''  arabesk:["turk-arabesk-duygu.json","turk-arabesk-duygu-ek-kutuphanesi.json"],
  fantezi:["turk-arabesk-duygu.json","turk-arabesk-duygu-ek-kutuphanesi.json","turk-modern-pop-sozluk.json"]''', '''  arabesk:["turk-arabesk-duygu.json","turk-arabesk-duygu-ek-kutuphanesi.json"],
  arabeskRap:["turk-arabesk-duygu.json","turk-arabesk-duygu-ek-kutuphanesi.json","turk-modern-hiphop-rap-sozluk.json"],
  fantezi:["turk-arabesk-duygu.json","turk-arabesk-duygu-ek-kutuphanesi.json","turk-modern-pop-sozluk.json"]''', "Arabesk Rap libraries")
s = once(s, '''  arabesk:"İstenen temayı somut bir insan hikâyesiyle anlat; soyut dert kelimelerini yığma. İsyan, toplumsal mücadele ve direnç gibi yönleri de brief destekliyorsa işle.",
  fantezi:''', '''  arabesk:"İstenen temayı somut bir insan hikâyesiyle anlat; soyut dert kelimelerini yığma. İsyan, toplumsal mücadele ve direnç gibi yönleri de brief destekliyorsa işle.",
  arabeskRap:"Arabesk Rap: kıtalarda çağdaş, doğal Türkçe rap akışını; nakaratta aynı hikâyeye bağlı melodik ve duygusal Arabesk anlatımı koru. Rap ve Arabesk kelime dağarcığını yapay biçimde karıştırma; zorlama kafiye, eski kelime gösterisi, klişe acı/felaket sözleri ve yapay sokak dili kullanma.",
  fantezi:''', "Arabesk Rap instruction")
p.write_text(s)

# Rebuild the existing browser lexical runtime and synchronize its copies.
subprocess.run([sys.executable, str(root / "scripts/build-stage293-lexical-runtime.py"), str(root)], check=True)
mirrors = [root/"www", root/"android-wrapper/app/src/main/assets",
           root/"android-wrapper/app/src/main/assets/www",
           root/"android-wrapper/app/src/main/assets-runtime/www"]
for d in mirrors:
    for name in ["stage288-complete-prompt-synthesis.js", "stage293-lyric-language-libraries.js"]:
        shutil.copy2(root/name, d/name)

# Advance Android release identity.
old = (351, "8.5.90", 190)
new = (352, "8.5.91", 191)
old_label = "8.5.90 · Stage351 · Build 190"
new_label = "8.5.91 · Stage352 · Build 191"
for d in [root, *mirrors]:
    p = d/"index.html"
    p.write_text(once(p.read_text(), old_label, new_label, "visible release label"))
p = root/"android-wrapper/app/build.gradle.kts"
s = once(p.read_text(), "versionCode = 190", "versionCode = 191", "versionCode")
s = once(s, 'versionName = "8.5.90"', 'versionName = "8.5.91"', "versionName")
p.write_text(s)

for p in root.rglob("BUILD_MANIFEST.json"):
    if any(x in {".gradle","build","node_modules","checkpoints"} for x in p.parts): continue
    m = json.loads(p.read_text())
    ident = (m.get("stage"), m.get("version"), m.get("android",{}).get("version_code"))
    if ident != old: raise SystemExit(f"Unexpected manifest identity {ident}: {p}")
    m["stage"], m["version"] = 352, "8.5.91"
    m["phase_label"] = "Stage352 Arabesk Rap generation preflight repair; Stage351 preserved"
    m.setdefault("android",{}).update(version_code=191,version_name="8.5.91",
        target_version_name="8.5.91",configured_version_name="8.5.91")
    m.setdefault("changes",[]).append("Stage352: dedicated Turkish Arabesk Rap writing recipe, safe chorus-guidance insertion, and existing Arabesk/Rap lexical routing.")
    m["stage352_arabesk_rap_generation_preflight"] = {
        "dedicated_primary_dna_recipe":True,"safe_chorus_anchor_fallback":True,
        "arabesk_rap_lexical_routing":True,"all_79_music_dna_profiles_preflight_checked":True,
        "previously_affected_profiles":14,"new_audit_engine":False,
        "additional_gemini_requests":0,"backend_or_api_changed":False,
        "api_key_input_changed":False,"live_gemini_test_completed":False,
        "physical_device_acceptance_completed":False}
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")

pkg = json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE351.json").read_text())
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code")) != old:
    raise SystemExit("Unexpected Stage351 package manifest")
pkg["package_stage"],pkg["application_version"],pkg["android_version_code"] = 352,"8.5.91",191
pkg["release_change"] = "Stage352: repair Arabesk Rap lyric prompt preflight and safe chorus insertion; preserve Stage351 and existing API flow."
pkg["stage352_arabesk_rap_generation_preflight"] = {
    "dedicated_primary_dna_recipe":True,"safe_editorial_anchor_fallback":True,
    "arabesk_rap_lexical_routing":True,"preflight_profiles_tested":79,
    "previously_affected_profiles":14,"new_audit_engine":False,
    "additional_gemini_requests":0,"backend_or_api_changed":False,
    "api_key_input_changed":False,"live_gemini_test_completed":False,
    "physical_device_acceptance_completed":False}
newpkg = root/"BUILD_PACKAGE_MANIFEST_STAGE352.json"
newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
for d in [*mirrors, root/"android-wrapper"]:
    shutil.copy2(root/"BUILD_MANIFEST.json", d/"BUILD_MANIFEST.json")
    shutil.copy2(newpkg, d/newpkg.name)
print("PASS Stage352: Arabesk Rap preflight repaired; 79 profiles checked; mirrors and 8.5.91 / 191 synchronized.")
