#!/usr/bin/env python3
"""Stage351: add independent Turkish folk-form routing to the existing lexical selector."""
from pathlib import Path
import json, shutil, subprocess, sys

root=Path(sys.argv[1]).resolve()
def once(s,a,b,label):
    n=s.count(a)
    if n!=1: raise SystemExit(f"{label}: expected one anchor, found {n}")
    return s.replace(a,b,1)

p=root/"tools/lyric-language-libraries/selector.js"
s=p.read_text()
s=once(s,
'''  if (/turkish folk|anatolian folk|turk halk muzigi|türk halk müziği|\\bthm\\b|zeybek|karadeniz|bozlak|deyiş|deyis|nefes|ozan|âşık|asik/.test(text)) return "folk";''',
'''  if (/turkish folk|anatolian folk|turk halk muzigi|türk halk müziği|\\bthm\\b|bozlak|zeybek|horon|atma turku|atma türkü|maya|hoyrat|barak|halay|karsilama|karşılama|roman havası|karadeniz|deyiş|deyis|nefes|ozan|âşık|asik/.test(text)) return "folk";''',"THM form genre recognition")
anchor='''function detectFolkProfile(tradition="", requestText="", region="") {'''
insert='''const FOLK_FORM_GUIDANCE = {
  bozlak:"Bozlak: uzun hava karakterini, serbest/uzun soluklu söyleyiş alanını ve güçlü iç gerilimi koru. Yöre belirtilmişse yalnızca o yörenin doğrulanmış dil özelliklerini kullan.",
  turku:"Türkü: halk anlatısının, doğal söyleyişin ve ezgiye uygun yalın/özgün ifadenin dengesini kur. Zorunlu kafiye veya tek tip türkü kalıbı dayatma.",
  zeybek:"Zeybek: Ege zeybek geleneğinin ağırbaşlı ve onurlu söyleyiş alanını koru; bunu otomatik olarak savaş/efelik klişesine dönüştürme.",
  horon:"Horon: Karadeniz horonunun canlı, hareketli ve toplu icraya elverişli ritmik söyleyişini gözet. Yerel sözleri bağlam olmadan uydurma.",
  atmaTurku:"Atma türkü: karşılıklı, anlık ve nükteli söz atışması mantığını kullan; cevaplar doğal, kısa ve duruma bağlı olsun.",
  maya:"Maya: uzun hava geleneğindeki ağır, içli ve geniş nefesli söyleyişe alan aç; serbest ezgisel yapıyı sabit ölçü/kafiye zorlamasıyla bozma.",
  hoyrat:"Hoyrat: kısa, yoğun, çağrışımlı ve güçlü söyleyişe öncelik ver; ağız özelliklerini yalnızca seçilen yöreyle doğrula.",
  barak:"Barak havası: Barak Türkmen geleneğine ait tavır ve yöresel söyleyiş alanını gözet; başka yöre ağızlarını karıştırma.",
  halay:"Halay: toplu katılım, ritmik tekrar ve çağrı-cevap işlevini gözet; müzikal tekrarları koru, zorunlu hikâye örgüsü ekleme.",
  karsilama:"Karşılama/Roman: canlı, oyun ve karşılıklı söyleyiş enerjisini koru; Roman kültürünü klişeleştirme veya taklit ağız üretme."
};
function detectFolkForm(tradition="", musicDNA="", requestText="") {
  const text=normalize([tradition,musicDNA,requestText].join(" "));
  if (/atma turku/.test(text)) return "atmaTurku";
  if (/bozlak/.test(text)) return "bozlak";
  if (/zeybek/.test(text)) return "zeybek";
  if (/horon/.test(text)) return "horon";
  if (/maya/.test(text)) return "maya";
  if (/hoyrat/.test(text)) return "hoyrat";
  if (/barak/.test(text)) return "barak";
  if (/halay/.test(text)) return "halay";
  if (/karsilama|roman havasi/.test(text)) return "karsilama";
  if (/turku|turkish folk|anatolian folk|turk halk muzigi|thm/.test(text)) return "turku";
  return null;
}
function detectFolkProfile(tradition="", requestText="", region="") {'''
s=once(s,anchor,insert,"folk form guidance")
s=once(s,
'''    if (reqTradition && !folkProfile && tags.length && !tags.some(tag => tag.includes(reqTradition)) && !tags.some(tag => ["modern","pop","rap","trap","rock","house","electronic","dance-pop"].includes(tag))) return false;''',
'''    if (reqTradition && !folkProfile && !folkForm && tags.length && !tags.some(tag => tag.includes(reqTradition)) && !tags.some(tag => ["modern","pop","rap","trap","rock","house","electronic","dance-pop"].includes(tag))) return false;''',"form is not a named tradition")
s=once(s,
'''  const folkProfile = genre === "folk" ? detectFolkProfile(tradition, requestText, region) : null;
  const keys = genre === "folk" && folkProfile''',
'''  const folkProfile = genre === "folk" ? detectFolkProfile(tradition, requestText, region) : null;
  const folkForm = genre === "folk" ? detectFolkForm(tradition, musicDNA, requestText) : null;
  const keys = genre === "folk" && folkProfile''',"folk form resolution")
s=once(s,
'''    GENRE_INSTRUCTIONS[genre],
    "Kullanım zorunlu değildir;''',
'''    GENRE_INSTRUCTIONS[genre],
    folkForm ? FOLK_FORM_GUIDANCE[folkForm] : "",
    "Bölge (Ege, Karadeniz, İç Anadolu vb.) müzik formuyla aynı şey değildir. Seçilen formu ve belirtilen yöreyi ayrı değerlendir; yöre verilmemişse ağız/şive uydurma.",
    "Kullanım zorunlu değildir;''',"folk form prompt guidance")
s=once(s,
'''  return {genre, traditionProfile:folkProfile, themes, records:packet, instruction};''',
'''  return {genre, traditionProfile:folkProfile, formProfile:folkForm, themes, records:packet, instruction};''',"folk form metadata")
s=once(s,
'''module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };''',
'''module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket };''',"selector export")
p.write_text(s)

builder=root/"scripts/build-stage293-lexical-runtime.py"
b=builder.read_text()
old="detectFolkProfile, retrieveLexicalPacket };"
if b.count(old)!=2: raise SystemExit("Stage293 browser builder export anchor mismatch")
builder.write_text(b.replace(old,"detectFolkProfile, detectFolkForm, retrieveLexicalPacket };" ))
subprocess.run([sys.executable,str(builder),str(root)],check=True)

prompt_path=root/"stage288-complete-prompt-synthesis.js"
prompt=prompt_path.read_text()
prompt=once(prompt,
'''    const tradition = c.tradition || c.selectedTradition || '';''',
'''    const tradition = [c.tradition, c.selectedTradition, c.subgenre_or_scene, c.subgenre, c.selectedForm, c.musicForm]
      .filter(value => typeof value === 'string' && value.trim()).join(' ');''',"Stage288 selected form context")
prompt_path.write_text(prompt)

readme=root/"tools/lyric-language-libraries/README.md"
doc=readme.read_text()
marker="## Research method and limits"
addition="""## Stage351 folk-form routing

Stage351 distinguishes selected folk music form from regional identity and named ozan/deyiş tradition. Existing curated collections remain the vocabulary source; no new dialect corpus is invented and no terms are mandatory. Supported form guidance: bozlak, türkü, zeybek, horon, atma türkü, maya, hoyrat, Barak, halay and karşılama/Roman. Region is passed separately and never inferred from form. Form guidance changes phrasing, performance/form expectations and repetition only; it adds no audit engine or Gemini request.

"""
if doc.count(marker)!=1: raise SystemExit("README insertion anchor mismatch")
readme.write_text(doc.replace(marker,addition+marker,1))

old=(350,"8.5.89",189); new=(351,"8.5.90",190)
old_label="8.5.89 · Stage350 · Build 189"; new_label="8.5.90 · Stage351 · Build 190"
dirs=[root,root/"www",root/"android-wrapper/app/src/main/assets",root/"android-wrapper/app/src/main/assets/www",root/"android-wrapper/app/src/main/assets-runtime/www"]
for d in dirs:
    html=d/"index.html"; t=html.read_text()
    if t.count(old_label)!=1: raise SystemExit(f"Stage350 label mismatch: {html}")
    html.write_text(t.replace(old_label,new_label,1))
    if d!=root:
        for name in ["stage288-complete-prompt-synthesis.js","stage293-lyric-language-libraries.js"]:
            shutil.copy2(root/name,d/name)
gradle=root/"android-wrapper/app/build.gradle.kts"; g=gradle.read_text()
if g.count("versionCode = 189")!=1 or g.count('versionName = "8.5.89"')!=1: raise SystemExit("Unexpected Stage350 Gradle identity")
gradle.write_text(g.replace("versionCode = 189","versionCode = 190",1).replace('versionName = "8.5.89"','versionName = "8.5.90"',1))
manifests=sorted(p for p in root.rglob("BUILD_MANIFEST.json") if not any(x in {".gradle","build","node_modules","checkpoints"} for x in p.parts))
if len(manifests)<5: raise SystemExit(f"Expected mirrored manifests, found {len(manifests)}")
for p in manifests:
    m=json.loads(p.read_text()); ident=(m.get("stage"),m.get("version"),m.get("android",{}).get("version_code"))
    if ident!=old: raise SystemExit(f"Unexpected manifest identity {ident}: {p}")
    m["stage"]=351; m["version"]="8.5.90"; m["phase_label"]="Stage351 Turkish folk form routing: form, region and named tradition kept distinct"
    m.setdefault("android",{}).update(version_code=190,version_name="8.5.90",target_version_name="8.5.90",configured_version_name="8.5.90")
    m.setdefault("changes",[]).append("Stage351: adds form-aware routing to existing Turkish lexical selector; preserves libraries, Gemini call order, audit architecture, API and tablet UI.")
    m["stage351_traditional_form_routing"]={"folk_forms":["bozlak","turku","zeybek","horon","atmaTurku","maya","hoyrat","barak","halay","karsilama"],"region_is_separate_dimension":True,"named_ozan_and_deyis_profiles_preserved":True,"existing_lexical_collections_reused":True,"new_lexical_corpus_added":False,"new_audit_engine":False,"additional_gemini_requests":0,"api_or_backend_changed":False,"tablet_layout_changed":False,"api_key_input_changed":False}
    p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+"\n")
pkgp=root/"BUILD_PACKAGE_MANIFEST_STAGE350.json"; pkg=json.loads(pkgp.read_text())
if (pkg.get("package_stage"),pkg.get("application_version"),pkg.get("android_version_code"))!=old: raise SystemExit("Unexpected Stage350 package manifest")
pkg["package_stage"]=351;pkg["application_version"]="8.5.90";pkg["android_version_code"]=190
pkg["release_change"]="Stage351: form-aware Turkish folk lexical routing; region, form and named tradition remain distinct."
pkg["stage351_traditional_form_routing"]={"folk_forms":["bozlak","turku","zeybek","horon","atmaTurku","maya","hoyrat","barak","halay","karsilama"],"region_is_separate_dimension":True,"new_audit_engine":False,"additional_gemini_requests":0,"api_or_backend_changed":False,"tablet_layout_changed":False,"api_key_input_changed":False}
newpkg=root/"BUILD_PACKAGE_MANIFEST_STAGE351.json";newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+"\n")
for d in dirs[1:]:
    shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json");shutil.copy2(newpkg,d/newpkg.name)
shutil.copy2(root/"BUILD_MANIFEST.json",root/"android-wrapper/BUILD_MANIFEST.json");shutil.copy2(newpkg,root/"android-wrapper"/newpkg.name)
for d in dirs:
    m=json.loads((d/"BUILD_MANIFEST.json").read_text())
    if (m["stage"],m["version"],m["android"]["version_code"])!=new: raise SystemExit(f"Manifest mirror mismatch: {d}")
    if new_label not in (d/"index.html").read_text(): raise SystemExit(f"Release label mismatch: {d}")
if 'applicationId = "com.songdna.studio"' not in gradle.read_text(): raise SystemExit("Application ID changed")
print("PASS Stage351 traditional folk form routing: 8.5.90 / versionCode 190")
