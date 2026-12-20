from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
profiles=json.loads((root/'data/music_dna_global_v1_1.json').read_text(encoding='utf-8'))['music_dna_profiles']
assert len(profiles)==79
by_id={p['id']:p for p in profiles}
assert len(by_id)==79
expected={
'MDNA-031':('Rap','Rap / hip-hop','Global contemporary hip-hop scene'),
'MDNA-032':('Drill','Drill / hip-hop subgenre','Global contemporary hip-hop scene'),
'MDNA-033':('R&B','Contemporary R&B','Global contemporary R&B scene'),
'MDNA-034':('Afro House – Vocal Layer','Afro House','Global Afro House / electronic dance scene'),
'MDNA-035':('Electronic Pop','Electronic Pop','Global contemporary electronic-pop scene'),
'MDNA-036':('Alternative / Indie','Alternative / Indie','Global alternative and indie scene'),
'MDNA-039':('Dance Pop','Dance Pop','Global contemporary dance-pop scene')}
for pid,values in expected.items():
 p=by_id[pid];assert (p['name'],p['primary_genre'],p['region_or_scene'])==values,pid
 assert 'Turkish' not in json.dumps(p,ensure_ascii=False),pid
 assert 'turkish-music' not in p.get('tags',[]),pid
assert by_id['MDNA-034']['slug']=='turkish-afro-house'
# Stable IDs/slugs remain; only profile display identity and metadata were corrected.
for pid in ['MDNA-013','MDNA-015','MDNA-027','MDNA-037','MDNA-038','MDNA-040','MDNA-067','MDNA-068','MDNA-077','MDNA-078']:
 assert pid in by_id
assert by_id['MDNA-013']['name']=='Turkish Pop'
assert by_id['MDNA-015']['name']=='Turkish Arabesk Rap'
assert by_id['MDNA-067']['name']=='Turkish Folk Music'
assert by_id['MDNA-068']['name']=='Turkish Classical Art Music'
assert by_id['MDNA-077']['name']=='Traditional Turkish Arabesk'
assert by_id['MDNA-078']['name']=='Traditional Turkish Fantazi Music'
assert all('display_name_tr' in by_id[x] for x in ['MDNA-013','MDNA-015','MDNA-027','MDNA-034','MDNA-035','MDNA-036','MDNA-038','MDNA-039','MDNA-040','MDNA-067','MDNA-068','MDNA-069','MDNA-070','MDNA-077','MDNA-078'])
app_paths=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']
apps=[(root/p).read_text(encoding='utf-8') for p in app_paths]
assert len(set(apps))==1
for app in apps:
 assert 'const DNA_LABELS_TR_BY_ID=' in app
 assert "if(lang==='tr')return technical+(turkish?' ('+turkish+')':'');if(lang==='en')return technical;" in app
 assert 'dna:gp?.name||d[0]' in app
 for label in ['Nakarat / nakarat kancası','Özgünlük ve tazelik','Music DNA uyumu']:assert label in app,label
data_paths=['data/music_dna_global_v1_1.json','www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json']
data=[(root/p).read_text(encoding='utf-8') for p in data_paths]
assert len(set(data))==1
for p in ['lyrics-coherence-engine.js','www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets-runtime/www/lyrics-coherence-engine.js','score-calibration-engine.js','www/score-calibration-engine.js','android-wrapper/app/src/main/assets/score-calibration-engine.js','android-wrapper/app/src/main/assets/www/score-calibration-engine.js','android-wrapper/app/src/main/assets-runtime/www/score-calibration-engine.js']:
 assert (root/p).exists(),p
assert 'versionCode = 196' in (root/'android-wrapper/app/build.gradle.kts').read_text()
assert 'versionName = "8.5.96"' in (root/'android-wrapper/app/build.gradle.kts').read_text()
print('Stage357 catalog PASS: 79 unique profiles; only seven universal selectors normalized; Turkish-origin identities and stable IDs preserved; mirrors synchronized.')
