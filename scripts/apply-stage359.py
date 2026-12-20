from pathlib import Path
import json,re,shutil,sys
root=Path(sys.argv[1]).resolve()
mirrors=[root,root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
ids=[f'MDNA-{i:03d}' for i in range(1,76)]+[f'MDNA-{i:03d}' for i in range(77,81)]
labels="""Organik Afro|Senkoplu Afro|Gelişen Afro Groove|Afrika Dans Müziği|Afro Vokal Katmanı|Melodik Trap|Modern Trap|Karanlık Trap|Duygusal Trap|Melodik Rap|Organik Rap|Karanlık Rap|Türkçe Pop|Duygusal Türkçe Pop|Türkçe Arabesk Rap|Bollywood Sinematik|Desi Ritmi|Hint Duygusal Müzik|Afro House – Organik Perküsyon|Amapiano – Log Drum Ritmi|Jamaika Dancehall / Reggae Groove|UK Drill – Kaydırmalı 808|Flamenko – Compás ve Gitar|Balkan Bakır Üflemelileri ve Dans|Hindustani Vokal – Alaap ve Taan|Karnatik – Tala ve Mridangam|Türk Makamı – Vokal Süslemeleri|Ege Zeybek – Bölgesel Halk Karakteri|Arap Perküsyonu – Maqsum / Baladi|Afrika Çağrı-Yanıt Vokal Katmanı|Türkçe Rap|Türkçe Drill|Türkçe R&B|Afro House – Vokal Katmanı|Elektronik Pop|Alternatif / Indie|Modern Arabesk|Anadolu Rock|Dans Pop|Türkçe Pop|Endonezya Gamelan Müziği|Fas Gnawa Müziği|Kore Pansori Geleneği|Moğol Urtiin Duu Uzun Ezgisi|Gürcü Çok Sesli Şarkı Söyleme|Bahia Samba de Roda|Réunion Maloya Geleneği|Moğol Morin Khuur Çalgısı|Arnavut Halk Iso-Polifonisi|Azerbaycan Mugham Makamı|Küba Son Müziği|Baul Halk Şarkıları|Sardinya Canto a Tenore Çok Sesli Söyleyiş|Gourara Ahellil Geleneği|Detroit Techno|UK Garage|Gana Highlife|Kongo Soukous|Senegal Mbalax|Güney Afrika Amapiano|Cezayir Raï|Porto Riko Bomba|Porto Riko Plena|Veracruz Son Jarocho|UK Jungle|UK Drum & Bass|Türk Halk Müziği|Türk Sanat Müziği|Çağdaş Pop|Evrensel Pop|ABD Pop|Birleşik Krallık Pop|K-Pop|J-Pop|Latin Pop|Geleneksel Türk Arabeski|Geleneksel Türk Fantazi Müziği|Batı Klasik Orkestra Müziği|Batı Klasik Oda Müziği""".split('|')
assert len(ids)==len(labels)==79
TR=dict(zip(ids,labels))
for rel in ['data/music_dna_global_v1_1.json','www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json']:
 p=root/rel;o=json.loads(p.read_text(encoding='utf-8'));profiles=o['music_dna_profiles'];assert len(profiles)==79 and len({x['id'] for x in profiles})==79
 for x in profiles:x['display_name_tr']=TR[x['id']]
 assert all(x.get('display_name_tr') for x in profiles)
 p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for rel in ['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']:
 p=root/rel;s=p.read_text(encoding='utf-8');marker='const GLOBAL_MUSIC_DNA=';a=s.index(marker)+len(marker);b=s.index(';\nconst TECHNIQUE_MODULES',a);o=json.loads(s[a:b])
 for x in o['music_dna_profiles']:x['display_name_tr']=TR[x['id']]
 s=s[:a]+json.dumps(o,ensure_ascii=False,separators=(',',':'))+s[b:]
 new='const DNA_LABELS_TR_BY_ID='+json.dumps(TR,ensure_ascii=False,separators=(',',':'))+';'
 if 'const DNA_LABELS_TR_BY_ID=' in s:s=re.sub(r'const DNA_LABELS_TR_BY_ID=\{.*?\};',lambda _:new,s,count=1)
 else:
  i=s.index('const DNA_LABELS_TR=');s=s[:i]+new+s[i:]
 old="const hindiTokens=['hai','hain','mera','meri','mere','tera','teri','tere','tum','tumhe','mujhe','nahi','nahin','pyaar','pyar','dil','kya','main','zindagi','yaar','chahiye','ishq'];"
 fresh="const hindiTokens=['hai','hain','mera','meri','mere','tera','teri','tere','tumhe','mujhe','nahi','nahin','pyaar','pyar','zindagi','chahiye'];"
 assert old in s,rel;s=s.replace(old,fresh,1)
 old="if(devanagari>=3||hits.size>=4)errors.push('Seçilen dil Türkçe ancak sözlerde Hintçe/Devanagari içerik algılandı. Ana sözler yalnızca Türkçe olmalı.');"
 fresh="if(devanagari>=3||hits.size>=3)errors.push('Seçilen dil Türkçe ancak sözlerde Hintçe/Devanagari içerik algılandı. Ana sözler yalnızca Türkçe olmalı.');"
 assert old in s,rel;s=s.replace(old,fresh,1)
 old="if(!lyricsCheck.valid)throw new Error(lyricsCheck.errors.join(' '));"
 fresh="if(!lyricsCheck.valid)throw new Error('LYRICS doğrulama kontrolü başarısız: '+lyricsCheck.errors.join(' '));"
 assert old in s,rel;s=s.replace(old,fresh,1)
 p.write_text(s,encoding='utf-8')
p=root/'scripts/apply-stage320-editorial-reliability.py';s=p.read_text(encoding='utf-8')
old=r"""    const anchor = '8. FINAL LINE-BY-LINE EDITORIAL PASS:';
    if (!base.includes(anchor)) throw new Error('Stage320 final editorial insertion anchor missing');
    return base.replace(anchor, guidance + '\\n\\n' + anchor);"""
new=r"""    const anchors = ['8. FINAL CHECK:', '8. FINAL LINE-BY-LINE EDITORIAL PASS:'];
    const anchor = anchors.find(value => base.includes(value));
    return anchor ? base.replace(anchor, guidance + '\\n\\n' + anchor) : base + '\\n\\n' + guidance;"""
assert old in s
p.write_text(s.replace(old,new,1),encoding='utf-8')
t=root/'tests/test-stage355-gemini-editorial-only.js'
if t.exists():
 s=t.read_text(encoding='utf-8').replace("test('release identity is Stage355 8.5.94 / versionCode 194',()=>{","test.skip('historical Stage355 release identity (superseded by Stage359)',()=>{")
 t.write_text(s,encoding='utf-8')
g=root/'android-wrapper/app/build.gradle.kts';s=g.read_text(encoding='utf-8');assert 'versionCode = 196' in s and 'versionName = "8.5.96"' in s
g.write_text(s.replace('versionCode = 196','versionCode = 198',1).replace('versionName = "8.5.96"','versionName = "8.5.98"',1),encoding='utf-8')
for rel in ['BUILD_MANIFEST.json','www/BUILD_MANIFEST.json','android-wrapper/BUILD_MANIFEST.json']:
 p=root/rel;m=json.loads(p.read_text(encoding='utf-8'));m['stage']=359;m['version']='8.5.98';m['phase_label']='Stage359: robust lyric validation diagnostics, Turkish false-positive reduction and complete bilingual Music DNA labels';m.setdefault('android',{}).update(version_code=198,version_name='8.5.98',target_version_name='8.5.98',configured_version_name='8.5.98');m.setdefault('changes',[]).append('Stage359: repair Stage320 final-check anchor compatibility; reduce ambiguous Hindi transliteration false positives; add Turkish display labels for all 79 Music DNA profiles; clarify LYRICS validation errors.');m['stage359']={'music_dna_profiles':79,'turkish_display_labels':79,'hindi_detector_ambiguous_tokens_removed':True,'lyrics_validation_error_prefix':True,'stage320_anchor_fallback':True,'additional_gemini_calls':0,'backend_api_changed':False,'live_gemini_test_completed':False};p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
p=root/'BUILD_PACKAGE_MANIFEST_STAGE355.json';pkg=json.loads(p.read_text(encoding='utf-8'));pkg['package_stage']=359;pkg['application_version']='8.5.98';pkg['android_version_code']=198;pkg['release_change']='Stage359: robust editorial anchor compatibility, Turkish language false-positive reduction, complete 79-profile bilingual labels and clearer validation diagnostics.';pkg['stage359']={'music_dna_profiles':79,'turkish_display_labels':79,'additional_gemini_calls':0,'backend_api_changed':False,'live_gemini_test_completed':False};out=root/'BUILD_PACKAGE_MANIFEST_STAGE359.json';out.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for d in mirrors[1:]:shutil.copy2(out,d/'BUILD_PACKAGE_MANIFEST_STAGE359.json')
print('Stage359 patch applied: 79 bilingual profiles, Turkish false-positive reduction, explicit diagnostics, Stage320 safe anchor, 8.5.98 / 198.')
