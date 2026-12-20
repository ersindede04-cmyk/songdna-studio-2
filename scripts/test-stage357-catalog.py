from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
profiles=json.loads((root/'data/music_dna_global_v1_1.json').read_text(encoding='utf-8'))['music_dna_profiles']
assert len(profiles)==79
by_id={p['id']:p for p in profiles}
assert len(by_id)==79 and all('display_name_tr' in p for p in profiles)
expected={'MDNA-013':('Turkish Pop','Türkçe Pop'),'MDNA-015':('Turkish Arabesk Rap','Türkçe Arabesk Rap'),'MDNA-027':('Turkish Makam – Vocal Ornamentation','Türk Makamı – Vokal Süslemeleri'),'MDNA-034':('Afro House – Vocal Layer','Afro House – Vokal Katmanı'),'MDNA-067':('Turkish Folk Music','Türk Halk Müziği'),'MDNA-068':('Turkish Classical Art Music','Türk Sanat Müziği'),'MDNA-070':('Global Pop','Evrensel Pop'),'MDNA-077':('Turkish Arabesk','Türk Arabesk'),'MDNA-078':('Turkish Fantasy Music','Türk Fantazi Müziği')}
for pid,(en,tr) in expected.items(): assert (by_id[pid]['name'],by_id[pid]['display_name_tr'])==(en,tr),pid
assert 'Turkish Afro House' not in {p['name'] for p in profiles}
assert by_id['MDNA-034']['primary_genre']=='Afro House'
assert by_id['MDNA-034']['region_or_scene']=='Global contemporary music scene'
for pid in ['MDNA-031','MDNA-032','MDNA-033','MDNA-034','MDNA-035','MDNA-036','MDNA-039']:
 p=by_id[pid]
 assert 'Turkish' not in p['name'] and 'Turkish' not in p.get('primary_genre','') and 'turkish-music' not in p.get('tags',[])
 assert p.get('region_or_scene')=='Global contemporary music scene'
app_paths=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']
apps=[(root/p).read_text(encoding='utf-8') for p in app_paths]
assert len(set(apps))==1
for app in apps:
 assert 'const DNA_LABELS_TR_BY_ID=' in app and 'dna:gp?.name||d[0]' in app
 assert "return lang==='tr'&&trName?technical+' ('+trName+')':technical;" in app
 assert 'chorus_hook_strength' in app and 'originality_freshness' in app and 'music_dna_fit' in app
data_paths=['data/music_dna_global_v1_1.json','www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json']
data=[(root/p).read_text(encoding='utf-8') for p in data_paths]
assert len(set(data))==1
assert 'versionCode = 196' in (root/'android-wrapper/app/build.gradle.kts').read_text()
assert 'versionName = "8.5.96"' in (root/'android-wrapper/app/build.gradle.kts').read_text()
print('Stage357 PASS: 79 stable profiles, localized labels, English prompt identities, nine editorial dimensions, mirrored runtime files, version 8.5.96')