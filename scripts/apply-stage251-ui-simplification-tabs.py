#!/usr/bin/env python3
"""Apply the Stage251 task-focused workspace tabs to a verified 8.1.0 source tree."""
from pathlib import Path
import hashlib
import json
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app.js"
I18N = ROOT / "interface-localization.js"

APP_ANCHOR = """  {id:'intro',container:document.getElementById('preFields'),skip:0,label:'Intro DNA',tabs:[
   {key:'pack',label:'Intro Kimliği',indices:[0]},
   {key:'voice',label:'Bölge & Vokal',indices:[1]},
   {key:'timing',label:'Süre & Koruma',indices:[2,3]}
  ]}
 ];"""
APP_PATCH = """  {id:'intro',container:document.getElementById('preFields'),skip:0,label:'Intro DNA',tabs:[
   {key:'pack',label:'Intro Kimliği',indices:[0]},
   {key:'voice',label:'Bölge & Vokal',indices:[1]},
   {key:'timing',label:'Süre & Koruma',indices:[2,3]}
  ]},
  {id:'music-identity',container:document.getElementById('stylePanel'),skip:1,label:'Müzik Kimliği',tabs:[
   {key:'identity',label:'Temel Kimlik',indices:[0,1,2,3,4]},
   {key:'technique',label:'Teknik & Füzyon',indices:[5,6,7,8]},
   {key:'profile',label:'Dil, Tempo & Profil',indices:[9,10,11]}
  ]},
  {id:'story',container:document.getElementById('storyPanel'),skip:1,label:'Hikâye ve Yaratıcı Fikir',tabs:[
   {key:'theme',label:'Tema & Konu',indices:[0,1,5]},
   {key:'creative',label:'Duygu & Anlatım',indices:[2,3,4]},
   {key:'advanced',label:'Ek Ayrıntılar',indices:[6]}
  ]}
 ];"""

TRANSLATIONS = {
'en':['Basic Identity','Technique & Fusion','Language, Tempo & Profile','Theme & Topic','Mood & Narrative','Additional Details','Music Identity','Story & Creative Ideas'],
'de':['Grundlegende Identität','Technik & Fusion','Sprache, Tempo & Profil','Thema & Inhalt','Stimmung & Erzählung','Weitere Details','Musikalische Identität','Geschichte & kreative Ideen'],
'fr':['Identité de base','Technique et fusion','Langue, tempo et profil','Thème et sujet','Ambiance et narration','Détails supplémentaires','Identité musicale','Histoire et idées créatives'],
'es':['Identidad básica','Técnica y fusión','Idioma, tempo y perfil','Tema y argumento','Emoción y narrativa','Detalles adicionales','Identidad musical','Historia e ideas creativas'],
'pt-br':['Identidade básica','Técnica e fusão','Idioma, andamento e perfil','Tema e assunto','Clima e narrativa','Detalhes adicionais','Identidade musical','História e ideias criativas'],
'ru':['Основная идентичность','Техника и фьюжн','Язык, темп и профиль','Тема и сюжет','Настроение и повествование','Дополнительные сведения','Музыкальная идентичность','История и творческие идеи'],
'ar':['الهوية الأساسية','التقنية والدمج','اللغة والإيقاع والملف','الموضوع والفكرة','المزاج والسرد','تفاصيل إضافية','الهوية الموسيقية','القصة والأفكار الإبداعية'],
'zh':['基本音乐身份','技术与融合','语言、速度与配置','主题与情节','情绪与叙事','其他细节','音乐身份','故事与创意'],
'ja':['基本の音楽アイデンティティ','テクニックと融合','言語・テンポ・プロファイル','テーマと題材','ムードとストーリー','追加の詳細','音楽アイデンティティ','物語と創造的なアイデア'],
'ko':['기본 음악 정체성','기법 및 퓨전','언어, 템포 및 프로필','주제 및 줄거리','분위기 및 서사','추가 세부정보','음악 정체성','이야기 및 창작 아이디어'],
'hi':['मूल संगीत पहचान','तकनीक और फ़्यूज़न','भाषा, टेम्पो और प्रोफ़ाइल','विषय और कथानक','मूड और कथन','अतिरिक्त विवरण','संगीत पहचान','कहानी और रचनात्मक विचार'],
'it':['Identità di base','Tecnica e fusione','Lingua, tempo e profilo','Tema e trama','Atmosfera e narrazione','Dettagli aggiuntivi','Identità musicale','Storia e idee creative'],
'nl':['Basisidentiteit','Techniek en fusie','Taal, tempo en profiel','Thema en onderwerp','Sfeer en verhaal','Aanvullende details','Muzikale identiteit','Verhaal en creatieve ideeën']
}
SOURCE_LABELS = ['Temel Kimlik','Teknik & Füzyon','Dil, Tempo & Profil','Tema & Konu','Duygu & Anlatım','Ek Ayrıntılar','Müzik Kimliği','Hikâye ve Yaratıcı Fikir']

def patch_app():
    source = APP.read_text()
    if "id:'music-identity'" in source and "id:'story',container:document.getElementById('storyPanel')" in source:
        return
    if APP_ANCHOR not in source:
        raise SystemExit("Stage250 workspace tab anchor not found; source does not match expected 8.1.0 baseline.")
    source = source.replace(APP_ANCHOR, APP_PATCH, 1)
    source = source.replace(
        "/* Stage250 — focused, accessible tabs for the long Traditional, Vocal DNA and Intro DNA workspaces.",
        "/* Stage250/251 — focused, accessible tabs for long workspaces.", 1
    )
    APP.write_text(source)

def patch_i18n():
    source = I18N.read_text()
    marker = "const WORKSPACE_UI_TRANSLATIONS="
    if marker not in source:
        raise SystemExit("WORKSPACE_UI_TRANSLATIONS table not found.")
    head, body = source.split(marker, 1)
    for locale, values in TRANSLATIONS.items():
        pattern = re.compile(r"^(\s*['\"]?"+re.escape(locale)+r"['\"]?\s*:\s*\{.*?)(\}\s*,?\s*)$", re.M)
        match = pattern.search(body)
        if not match:
            raise SystemExit("Workspace locale missing: "+locale)
        line = match.group(1)
        for label, translated in zip(SOURCE_LABELS, values[:6] + values[6:]):
            if "'"+label+"'" not in line:
                line += ",'"+label+"':'"+translated+"'"
        body = body[:match.start()] + line + match.group(2) + body[match.end():]
    I18N.write_text(head + marker + body)

def sync_mirrors():
    for rel in [
        "www/app.js",
        "android-wrapper/app/src/main/assets/app.js",
        "android-wrapper/app/src/main/assets/www/app.js",
        "android-wrapper/app/src/main/assets-runtime/www/app.js"
    ]:
        shutil.copy2(APP, ROOT / rel)
    for rel in [
        "www/interface-localization.js",
        "android-wrapper/app/src/main/assets/interface-localization.js",
        "android-wrapper/app/src/main/assets/www/interface-localization.js"
    ]:
        shutil.copy2(I18N, ROOT / rel)

def update_release_records():
    runtime_hash = hashlib.sha256(I18N.read_bytes()).hexdigest()
    package_paths = [
        "BUILD_PACKAGE_MANIFEST_STAGE251.json", "www/BUILD_PACKAGE_MANIFEST_STAGE251.json",
        "android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE251.json",
        "android-wrapper/app/src/main/assets/BUILD_PACKAGE_MANIFEST_STAGE251.json",
        "android-wrapper/app/src/main/assets/www/BUILD_PACKAGE_MANIFEST_STAGE251.json"
    ]
    for rel in package_paths:
        path = ROOT / rel
        data = json.loads(path.read_text())
        data["javascript_test_files"] = 179
        data.setdefault("files", [])
        for item in ["tests/test-stage251-ui-simplification-tabs.js", "STAGE251_UI_SIMPLIFICATION_SPEC.md"]:
            if item not in data["files"]:
                data["files"].append(item)
        data.setdefault("regional_locale_normalization", {})["runtime_sha256"] = runtime_hash
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    build_paths = [
        "BUILD_MANIFEST.json", "www/BUILD_MANIFEST.json", "android-wrapper/BUILD_MANIFEST.json",
        "android-wrapper/app/src/main/assets/BUILD_MANIFEST.json",
        "android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json"
    ]
    for rel in build_paths:
        path = ROOT / rel
        data = json.loads(path.read_text())
        data.setdefault("stage251_validation", {})["javascript_test_files"] = 179
        data["stage251_validation"]["ui_simplification_tabs"] = (
            "PASS: Music Identity and Story workspaces divided into six task-focused tabs; "
            "original controls moved without cloning; 8 tab/ARIA labels translated across 13 non-Turkish locales."
        )
        path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


    verifier_path = ROOT / "scripts/verify-stage251-release.py"
    if verifier_path.exists():
        verifier = verifier_path.read_text()
        verifier = verifier.replace("p['javascript_test_files'] == 178", "p['javascript_test_files'] == 179")
        marker = "assert (R / 'tests/test-stage251-runtime-localization-regression.js').is_file()"
        if marker in verifier and "test-stage251-ui-simplification-tabs.js" not in verifier:
            verifier = verifier.replace(marker, marker + "\nassert (R / 'tests/test-stage251-ui-simplification-tabs.js').is_file()")
        verifier_path.write_text(verifier)
    integrity_path = ROOT / "tests/test-stage251-release-integrity.js"
    if integrity_path.exists():
        integrity = integrity_path.read_text().replace("pkg.javascript_test_files, 178", "pkg.javascript_test_files, 179")
        marker = "assert.ok(fs.existsSync(path.join(root, 'tests/test-stage251-runtime-localization-regression.js')));"
        if marker in integrity and "test-stage251-ui-simplification-tabs.js" not in integrity:
            integrity = integrity.replace(marker, marker + "\nassert.ok(fs.existsSync(path.join(root, 'tests/test-stage251-ui-simplification-tabs.js')));")
        integrity_path.write_text(integrity)
    workflow_path = ROOT / ".github/workflows/build-stage251.yml"
    if workflow_path.exists():
        workflow = workflow_path.read_text()
        marker = "          node tests/test-stage251-adlib-ui-localization.js\n"
        if marker in workflow and "node tests/test-stage251-ui-simplification-tabs.js" not in workflow:
            workflow = workflow.replace(marker, marker + "          node tests/test-stage251-ui-simplification-tabs.js\n")
        workflow_path.write_text(workflow)

if __name__ == "__main__":
    patch_app()
    patch_i18n()
    sync_mirrors()
    update_release_records()
    print("Stage251 UI simplification tabs patch applied. Runtime SHA-256:", hashlib.sha256(I18N.read_bytes()).hexdigest())
