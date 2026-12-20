#!/usr/bin/env python3
"""Stage351: add selected-form routing to the existing Turkish lexical selector."""
from pathlib import Path
import json, shutil, subprocess, sys
root=Path(sys.argv[1]).resolve()
def once(s,a,b,label):
    n=s.count(a)
    if n!=1: raise SystemExit(f'{label}: expected exactly one anchor, found {n}')
    return s.replace(a,b,1)
# Extend only THM recognition; modern primary genre precedence stays intact.
p=root/'tools/lyric-language-libraries/selector.js';s=p.read_text()
s=once(s,
'''if (/turkish folk|anatolian folk|turk halk muzigi|türk halk müziği|\\bthm\\b|zeybek|karadeniz|bozlak|deyiş|deyis|nefes|ozan|âşık|asik/.test(text)) return "folk";''',
'''if (/turkish folk|anatolian folk|turk halk muzigi|türk halk müziği|\\bthm\\b|zeybek|karadeniz|bozlak|horon|atma turku|atma türkü|maya|hoyrat|barak|halay|karsilama|karşılama|roman havası|deyiş|deyis|nefes|ozan|âşık|asik/.test(text)) return "folk";''','THM form recognition')
# Keep folk form distinct from named ozan/deyiş profiles.
anchor='''  return null;
}
const FOLK_PROFILE_TAGS = {'''
forms='''  return null;
}
const FOLK_FORM_GUIDANCE = {
  bozlak:"Bozlak: uzun hava karakterini, serbest ve uzun soluklu söyleyişi, güçlü iç gerilimi koru. Yöre belirtilmişse yalnızca o yörenin doğrulanmış dil özelliklerini kullan.",
  turku:"Türkü: halk anlatısının, doğal söyleyişin ve ezgiye uygun yalın/özgün ifadenin dengesini kur. Zorunlu kafiye veya tek tip türkü kalıbı dayatma.",
  zeybek:"Zeybek: Ege zeybek geleneğinin ağırbaşlı ve onurlu söyleyişini koru; bunu otomatik olarak savaş/efelik klişesine dönüştürme.",
  horon:"Horon: Karadeniz horonunun canlı, hareketli ve toplu icraya elverişli ritmik söyleyişini gözet. Yerel sözleri bağlam olmadan uydurma.",
  atmaTurku:"Atma türkü: karşılıklı, anlık ve nükteli söz atışması mantığını kullan; cevaplar doğal, kısa ve duruma bağlı olsun.",
  maya:"Maya: uzun hava geleneğindeki ağır, içli ve geniş nefesli söyleyişe alan aç; serbest yapıyı sabit ölçü/kafiye zorlamasıyla bozma.",
  hoyrat:"Hoyrat: kısa, yoğun ve çağrışımlı söyleyişe öncelik ver; ağız özelliklerini yalnızca seçilen yöreyle doğrula.",
  barak:"Barak havası: Barak Türkmen geleneğine ait tavrı gözet; başka yöre ağızlarını karıştırma.",
  halay:"Halay: toplu katılım, ritmik tekrar ve çağrı-cevap işlevini gözet; tekrarları müzikal ve işlevsel tut.",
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
const FOLK_PROFILE_TAGS = {'''
s=once(s,anchor,forms,'folk form resolver')
s=once(s,
'''  const folkProfile = genre === "folk" ? detectFolkProfile(tradition, requestText, region) : null;
  const keys =''',
'''  const folkProfile = genre === "folk" ? detectFolkProfile(tradition, requestText, region) : null;
  const folkForm = genre === "folk" ? detectFolkForm(tradition, musicDNA, requestText) : null;
  const keys =''','folk form selection')
s=once(s,
'''if (reqTradition && !folkProfile && tags.length && !tags.some(tag => tag.includes(reqTradition))''',
'''if (reqTradition && !folkProfile && !folkForm && tags.length && !tags.some(tag => tag.includes(reqTradition))''','folk form retrieval filter')
s=once(s,
'''    GENRE_INSTRUCTIONS[genre],
    "Kullanım zorunlu değildir;''',
'''    GENRE_INSTRUCTIONS[genre],
    folkForm ? FOLK_FORM_GUIDANCE[folkForm] : "",
    "Bölge, müzik formu ve ozan/deyiş geleneği ayrı boyutlardır. Seçilen formdan yöre veya ağız çıkarımı yapma; yöre belirtilmemişse ağız/şive uydurma.",
    "Kullanım zorunlu değildir;''','folk form prompt guidance')
s=once(s,
'''return {genre, traditionProfile:folkProfile, themes, records:packet, instruction};''',
'''return {genre, traditionProfile:folkProfile, formProfile:folkForm, themes, records:packet, instruction};''','folk form packet metadata')
s=once(s,
'''module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };''',
'''module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket };''','selector export')
p.write_text(s)
# Stage288 receives the actual selected form/subgenre through the existing call.
p=root/'stage288-complete-prompt-synthesis.js';s=p.read_text()
s=once(s,"const tradition = c.tradition || c.selectedTradition || '';","""const tradition = [c.tradition, c.selectedTradition, c.subgenre_or_scene, c.subgenre, c.selectedForm, c.musicForm]
      .filter(value => typeof value === 'string' && value.trim()).join(' ');""",'Stage288 selected form context')
p.write_text(s)
# Teach the browser runtime builder about the extended selector export.
builder=root/'scripts/build-stage293-lexical-runtime.py';bs=builder.read_text()
old_export='if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };'
new_export='if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket };'
bs=once(bs,old_export,new_export,'browser runtime builder export');builder.write_text(bs)
subprocess.run([sys.executable,str(builder),str(root)],check=True)
runtime_dirs=[root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
# Stage351 visibility fix: the cultural-profile selector existed only inside
# dnaPanel, which the phone/tablet workspace hides. Move the existing control
# beside the primary Music DNA selector in the visible generator.
folk_marker='<div class="field stage347-folk-profile">'
folk_end='</div></div><div class="field"><label>Yerel enstrümanlar'
primary_anchor='<div class="field" id="easyPrimaryDnaField"><label for="dna">Ana müzik türü / Müzik DNA’sı</label><select id="dna"></select></div>'
visibility_script='''<script id="stage351-folk-profile-visibility">(function(){const field=document.getElementById('stage351FolkProfileField');const dna=document.getElementById('dna');const select=document.getElementById('folkTraditionProfile');if(!field||!dna||!select)return;const isTurkishFolk=()=>/turkish folk|anatolian folk|türk halk müziği|turk halk muzigi|thm/i.test([dna.value,dna.selectedOptions?.[0]?.textContent||''].join(' '));const sync=()=>{const visible=isTurkishFolk();field.hidden=!visible;if(!visible)select.value='';};dna.addEventListener('change',sync);sync();})();</script>'''
for d in [root,*runtime_dirs]:
    html=d/'index.html';h=html.read_text()
    if folk_marker in h:
        start=h.index(folk_marker)
        end=h.index(folk_end,start)+len('</div></div>')
        field=h[start:end]
        h=h[:start]+h[end:]
    elif 'id="stage351FolkProfileField"' in h:
        start=h.index('<div class="field stage347-folk-profile"')
        end=h.index('</div>',h.index('<div class="sub">',start))+len('</div></div>')
        field=h[start:end]
    else:
        raise SystemExit(f'Stage346 folk profile control missing: {html}')
    field=field.replace('<div class="field stage347-folk-profile">','<div class="field stage347-folk-profile" id="stage351FolkProfileField" hidden>',1)
    field=field.replace('Türk Halk Müziği kültürel profili · İsteğe bağlı','Türk Halk Müziği alt türü / kültürel geleneği')
    field=field.replace('Yalnızca açıkça seçildiğinde ilgili halk söyleyiş sözlüğü üretim ve Cultural DNA Fit denetimine aktarılır. Genel THM seçimi bu profilleri kendiliğinden eklemez.','Seçtiğin geleneğin söz varlığı Gemini’ye anlamı ve kullanım bağlamıyla aktarılır. Gemini bu ifadeleri yalnızca hikâyeye doğal biçimde uyuyorsa kullanır; genel Türk Halk Müziği seçimi özel profilleri otomatik etkinleştirmez.')
    if field not in h:
        if h.count(primary_anchor)!=1: raise SystemExit(f'Primary Music DNA anchor missing/ambiguous: {html}')
        h=h.replace(primary_anchor,primary_anchor+field,1)
    if 'id="stage351-folk-profile-visibility"' not in h:
        if h.count('</body>')!=1: raise SystemExit(f'Body close anchor missing/ambiguous: {html}')
        h=h.replace('</body>',visibility_script+'</body>',1)
    html.write_text(h)
for d in runtime_dirs:
    shutil.copy2(root/'stage288-complete-prompt-synthesis.js',d/'stage288-complete-prompt-synthesis.js')
    shutil.copy2(root/'stage293-lyric-language-libraries.js',d/'stage293-lyric-language-libraries.js')
p=root/'tools/lyric-language-libraries/README.md';s=p.read_text();marker='## Research method and limits'
addition="""## Stage351 folk-form routing

Stage351 passes the selected subgenre/form into the existing Stage288 lexical selector. Supported THM forms include Bozlak, türkü, zeybek, horon, atma türkü, maya, hoyrat, Barak, halay and karşılama/Roman. Music form, geographic region and named ozan/deyiş tradition remain separate dimensions. Do not invent regional dialect or imitate a named tradition. Existing TSM, Arabesk and Fantezi collections remain distinct. Guidance is contextual, never mandatory lyric wording; no new audit engine or Gemini request is added.

"""
s=once(s,marker,addition+marker,'Stage351 library documentation');p.write_text(s)
old=(350,'8.5.89',189);new=(351,'8.5.90',190)
old_label='8.5.89 · Stage350 · Build 189';new_label='8.5.90 · Stage351 · Build 190'
for d in [root,*runtime_dirs]:
    f=d/'index.html';t=f.read_text()
    if old_label not in t: raise SystemExit(f'Missing Stage350 release identity: {f}')
    f.write_text(t.replace(old_label,new_label,1))
gradle=root/'android-wrapper/app/build.gradle.kts';g=gradle.read_text()
if g.count('versionCode = 189')!=1 or g.count('versionName = "8.5.89"')!=1: raise SystemExit('Unexpected Gradle version identity')
gradle.write_text(g.replace('versionCode = 189','versionCode = 190',1).replace('versionName = "8.5.89"','versionName = "8.5.90"',1))
manifests=sorted(p for p in root.rglob('BUILD_MANIFEST.json') if not any(x in {'.gradle','build','node_modules','checkpoints'} for x in p.parts))
if len(manifests)<5: raise SystemExit(f'Expected mirrored manifests, found {len(manifests)}')
for f in manifests:
    m=json.loads(f.read_text());ident=(m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))
    if ident!=old: raise SystemExit(f'Unexpected manifest identity {ident}: {f}')
    m['stage']=351;m['version']='8.5.90';m['phase_label']='Stage351 Turkish folk form routing: form, region and named tradition remain distinct'
    m.setdefault('android',{}).update(version_code=190,version_name='8.5.90',target_version_name='8.5.90',configured_version_name='8.5.90')
    m.setdefault('changes',[]).append('Stage351: selected folk form reaches the existing lexical selector; selected cultural profile is visible in the main generator and its library guidance reaches Gemini; Stage350 behavior preserved.')
    m['stage351_traditional_form_routing']={'folk_forms':['bozlak','turku','zeybek','horon','atmaTurku','maya','hoyrat','barak','halay','karsilama'],'region_is_separate_dimension':True,'existing_lexical_collections_reused':True,'profile_selector_visible_in_main_generator':True,'profile_selector_conditional_on_turkish_folk':True,'selected_profile_lexicon_passed_to_gemini':True,'new_audit_engine':False,'additional_gemini_requests':0,'api_or_backend_changed':False,'tablet_layout_redesign':False,'api_key_input_changed':False}
    f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
p=root/'BUILD_PACKAGE_MANIFEST_STAGE350.json';pkg=json.loads(p.read_text())
if (pkg.get('package_stage'),pkg.get('application_version'),pkg.get('android_version_code'))!=old: raise SystemExit('Unexpected Stage350 package manifest')
pkg['package_stage']=351;pkg['application_version']='8.5.90';pkg['android_version_code']=190
pkg['release_change']='Stage351: selected folk form/subgenre reaches existing lexical selector; form, region and named tradition remain distinct.'
pkg['stage351_traditional_form_routing']={'folk_forms':['bozlak','turku','zeybek','horon','atmaTurku','maya','hoyrat','barak','halay','karsilama'],'profile_selector_visible_in_main_generator':True,'profile_selector_conditional_on_turkish_folk':True,'selected_profile_lexicon_passed_to_gemini':True,'new_audit_engine':False,'additional_gemini_requests':0,'api_or_backend_changed':False,'tablet_layout_redesign':False,'api_key_input_changed':False}
newpkg=root/'BUILD_PACKAGE_MANIFEST_STAGE351.json';newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n')
for d in [*runtime_dirs,root/'android-wrapper']:
    shutil.copy2(root/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json');shutil.copy2(newpkg,d/newpkg.name)
for d in [root,*runtime_dirs]:
    m=json.loads((d/'BUILD_MANIFEST.json').read_text())
    if (m['stage'],m['version'],m['android']['version_code'])!=new: raise SystemExit(f'Manifest mirror mismatch: {d}')
    if new_label not in (d/'index.html').read_text(): raise SystemExit(f'Release identity mismatch: {d}')
if 'applicationId = "com.songdna.studio"' not in gradle.read_text(): raise SystemExit('Application ID changed')
print('PASS Stage351: THM forms routed, Stage288 context passed, runtime mirrors synchronized, 8.5.90 / 190')
