from pathlib import Path
import json,re,sys
r=Path(sys.argv[1])
EMPTY=['MDNA-020','MDNA-031','MDNA-032','MDNA-033','MDNA-037','MDNA-041','MDNA-042','MDNA-043','MDNA-044','MDNA-046','MDNA-047','MDNA-048','MDNA-053','MDNA-056','MDNA-057','MDNA-058','MDNA-060','MDNA-061','MDNA-062','MDNA-063','MDNA-064','MDNA-065','MDNA-073','MDNA-074','MDNA-075']
TR={'MDNA-034':'Afro House – Vokal Katmanı','MDNA-035':'Elektronik Pop','MDNA-036':'Alternatif / Indie','MDNA-039':'Dans Pop'}
ADJUST={
'MDNA-031':('Rap',['selector-profile','rap','hip-hop'],['Contemporary hip-hop rap','rhythmic flow','punchy drums','modern bass']),
'MDNA-032':('Drill',['selector-profile','drill'],['Drill rhythm','sliding 808','sharp hi-hats','dark strings','syncopated flow']),
'MDNA-033':('R&B',['selector-profile','rnb'],['Contemporary R&B','soulful vocal runs','warm keys','deep bass','modern groove']),
'MDNA-034':('Afro House',['selector-profile','afro-house'],['Afro House','organic percussion','deep house bass','hypnotic groove','selected melodic colors']),
'MDNA-035':('Electronic Pop',['selector-profile','electronic-pop'],['Electronic pop','synth-pop production','polished dance beat','modern vocal hooks']),
'MDNA-036':('Alternative / Indie',['selector-profile','alternative','indie'],['Alternative pop','indie textures','organic guitars','atmospheric production']),
'MDNA-039':('Dance Pop',['selector-profile','dance-pop'],['Dance pop','bright synth hooks','club-ready kick','melodic vocal chorus'])}
def update(x):
 pid=x['id']
 if pid in EMPTY:x['display_name_tr']=''
 if pid in TR:x['display_name_tr']=TR[pid]
 if pid in ADJUST:
  primary,tags,traits=ADJUST[pid]
  if pid=='MDNA-034':x['name']='Afro House – Vocal Layer'
  x['primary_genre']=primary;x['region_or_scene']='Global contemporary music scene';x['tags']=tags;x['musical_traits']=traits
  x['instrument_guidance']="Build the instrument palette from this profile's documented musical traits ("+'; '.join(traits)+") and any instruments explicitly named elsewhere in its profile. Assign each selected sound a clear lead, rhythmic, bass, harmonic or atmospheric role only when that role is supported by the profile. Do not invent culturally specific instruments, treat every listed sound as mandatory, or let secondary layers replace the primary identity. Keep optional sounds optional and preserve manual selections."
for rel in ['data/music_dna_global_v1_1.json','www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json']:
 p=r/rel;o=json.loads(p.read_text(encoding='utf-8'))
 for x in o['music_dna_profiles']:update(x)
 p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for rel in ['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']:
 p=r/rel;s=p.read_text(encoding='utf-8');marker='const GLOBAL_MUSIC_DNA=';a=s.index(marker)+len(marker);b=s.index(';\nconst TECHNIQUE_MODULES',a);o=json.loads(s[a:b])
 for x in o['music_dna_profiles']:update(x)
 s=s[:a]+json.dumps(o,ensure_ascii=False,separators=(',',':'))+s[b:]
 match=re.search(r'const DNA_LABELS_TR_BY_ID=(\{.*?\});',s);assert match,rel
 labels=json.loads(match.group(1))
 for pid in EMPTY:labels[pid]=''
 labels.update(TR)
 s=s[:match.start(1)]+json.dumps(labels,ensure_ascii=False,separators=(',',':'))+s[match.end(1):]
 s=s.replace('MDNA-034 · Afro House – Turkish Vocal Layer','MDNA-034 · Afro House – Vocal Layer')
 p.write_text(s,encoding='utf-8')
for rel in ['genre-lyric-standard-engine.js','www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets-runtime/www/genre-lyric-standard-engine.js']:
 p=r/rel
 if not p.exists():continue
 s=p.read_text(encoding='utf-8');s=re.sub(r'("MDNA-034":\{"name":")[^"]*(")',lambda m:m.group(1)+'Afro House – Vocal Layer'+m.group(2),s);p.write_text(s,encoding='utf-8')
for rel in ['genre-adlib-engine.js','www/genre-adlib-engine.js','android-wrapper/app/src/main/assets/genre-adlib-engine.js','android-wrapper/app/src/main/assets/www/genre-adlib-engine.js']:
 p=r/rel
 if not p.exists():continue
 s=p.read_text(encoding='utf-8');s=re.sub(r"(\['MDNA-034','[^']*','[^']*)'",lambda m:m.group(1).replace('Afro House – Turkish Vocal Layer','Afro House – Vocal Layer')+"'",s);p.write_text(s,encoding='utf-8')
print('Stage357 profile refinements applied: no forced translations, universal genre metadata corrected.')
