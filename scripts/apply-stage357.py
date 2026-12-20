from pathlib import Path
import json,re,sys
root=Path(sys.argv[1])
# Only change profiles whose names incorrectly nationalize universal genres.
# Preserve every profile ID, slug, all other catalog names, and Stage356 lyrics guidance.
FIX={
 'MDNA-031': {'name':'Rap','primary_genre':'Rap / hip-hop','region_or_scene':'Global contemporary hip-hop scene','tags':['selector-profile','rap','hip-hop'],'suno_styles_seed':'Contemporary rap, rhythmic flow, punchy drums, modern bass','musical_traits':['Contemporary rap','rhythmic flow','punchy drums','modern bass'],'instrument_guidance':'Build the instrument palette from contemporary rap and hip-hop traits: rhythmic flow, punchy drums and modern bass. Assign each sound a clear role only when supported by the selected production profile. Do not infer Turkish instruments, regional identity, language or subject from the genre. Preserve manual selections.'},
 'MDNA-032': {'name':'Drill','primary_genre':'Drill / hip-hop subgenre','region_or_scene':'Global contemporary hip-hop scene','tags':['selector-profile','drill'],'suno_styles_seed':'Drill rhythm, sliding 808, sharp hi-hats, dark strings, syncopated flow','musical_traits':['Drill rhythm','sliding 808','sharp hi-hats','dark strings','syncopated flow'],'instrument_guidance':'Build the instrument palette from drill traits: sliding 808, sharp hi-hats, dark strings and syncopated flow. Keep the selected drill scene/style explicit when the user chooses one; do not infer Turkish identity, language or subject. Preserve manual selections.'},
 'MDNA-033': {'name':'R&B','primary_genre':'Contemporary R&B','region_or_scene':'Global contemporary R&B scene','tags':['selector-profile','rnb'],'suno_styles_seed':'Contemporary R&B, soulful vocal runs, warm keys, deep bass, modern groove','musical_traits':['Contemporary R&B','soulful vocal runs','warm keys','deep bass','modern groove'],'instrument_guidance':'Build a vocal-led contemporary R&B palette from soulful vocal runs, warm keys, deep bass and modern groove. Do not infer Turkish identity, language or subject from the genre. Preserve manual selections.'},
 'MDNA-034': {'name':'Afro House – Vocal Layer','primary_genre':'Afro House','region_or_scene':'Global Afro House / electronic dance scene','tags':['selector-profile','afro-house','vocal-layer'],'suno_styles_seed':'Afro House, organic percussion, deep house bass, hypnotic groove, optional melodic or vocal hook','musical_traits':['Afro House','organic percussion','deep house bass','hypnotic groove','optional melodic or vocal hook'],'instrument_guidance':'Build the palette from Afro House traits: organic percussion, deep house bass and a hypnotic groove. A melodic or vocal hook is optional, not mandatory. Do not add Turkish melodic or folk elements unless the user explicitly selects them. Do not infer lyric language or subject from the genre. Preserve manual selections.'},
 'MDNA-035': {'name':'Electronic Pop','primary_genre':'Electronic Pop','region_or_scene':'Global contemporary electronic-pop scene','tags':['selector-profile','electronic-pop'],'suno_styles_seed':'Electronic pop, synth-pop production, polished dance beat, modern vocal hooks','musical_traits':['Electronic pop','synth-pop production','polished dance beat','modern vocal hooks'],'instrument_guidance':'Build the palette from electronic-pop traits: synth-pop production, a polished dance beat and modern vocal hooks. Do not infer national identity, language or subject from the genre. Preserve manual selections.'},
 'MDNA-036': {'name':'Alternative / Indie','primary_genre':'Alternative / Indie','region_or_scene':'Global alternative and indie scene','tags':['selector-profile','alternative','indie'],'suno_styles_seed':'Alternative pop, indie textures, organic guitars, atmospheric production','musical_traits':['Alternative pop','indie textures','organic guitars','atmospheric production'],'instrument_guidance':'Build the palette from alternative and indie traits: organic guitars, distinctive indie textures and atmospheric production. Do not infer national identity, language or subject from the genre. Preserve manual selections.'},
 'MDNA-039': {'name':'Dance Pop','primary_genre':'Dance Pop','region_or_scene':'Global contemporary dance-pop scene','tags':['selector-profile','dance-pop'],'suno_styles_seed':'Dance pop, bright synth hooks, club-ready kick, melodic vocal chorus','musical_traits':['Dance pop','bright synth hooks','club-ready kick','melodic vocal chorus'],'instrument_guidance':'Build the palette from dance-pop traits: bright synth hooks, a club-ready kick and a melodic vocal chorus where appropriate. Do not infer national identity, language or subject from the genre. Preserve manual selections.'}
}
TR={
 'MDNA-001':'Organik Afro','MDNA-002':'Senkoplu Afro','MDNA-004':'Afrika Dans Müziği',
 'MDNA-006':'Melodik Trap','MDNA-007':'Modern Trap','MDNA-008':'Karanlık Trap','MDNA-009':'Duygusal Trap',
 'MDNA-010':'Melodik Rap','MDNA-011':'Organik Rap','MDNA-012':'Karanlık Rap',
 'MDNA-013':'Türkçe Pop','MDNA-014':'Duygusal Türkçe Pop','MDNA-015':'Türkçe Arabesk Rap',
 'MDNA-019':'Afro House – Organik Perküsyon','MDNA-023':'Flamenko – Compás ve Gitar',
 'MDNA-024':'Balkan Bakır Üflemelileri ve Dans','MDNA-025':'Hindustani Vokal – Alaap ve Taan',
 'MDNA-026':'Karnatik – Tala ve Mridangam','MDNA-027':'Türk Makamı – Vokal Süslemeleri',
 'MDNA-028':'Ege Zeybek – Bölgesel Halk Karakteri','MDNA-029':'Arap Perküsyonu – Maqsum / Baladi',
 'MDNA-030':'Afrika Çağrı-Yanıt Vokal Katmanı','MDNA-034':'Afro House – Vokal Katmanı',
 'MDNA-035':'Elektronik Pop','MDNA-036':'Alternatif / Indie','MDNA-038':'Anadolu Rock',
 'MDNA-039':'Dans Pop','MDNA-040':'Türkçe Pop','MDNA-067':'Türk Halk Müziği',
 'MDNA-068':'Türk Sanat Müziği','MDNA-069':'Çağdaş Pop','MDNA-070':'Evrensel Pop',
 'MDNA-077':'Geleneksel Türk Arabeski','MDNA-078':'Geleneksel Türk Fantazi Müziği',
 'MDNA-079':'Batı Klasik Orkestra Müziği','MDNA-080':'Batı Klasik Oda Müziği',
 'MDNA-081':'Karadeniz Bölgesel Halk Müziği','MDNA-082':'Doğu Anadolu Bölgesel Halk Müziği'
}
def update_catalog(obj):
 profiles=obj['music_dna_profiles'];assert len(profiles)==79
 ids=[p['id'] for p in profiles];assert len(set(ids))==79
 for p in profiles:
  p.pop('display_name_tr',None)
  if p['id'] in TR:p['display_name_tr']=TR[p['id']]
  if p['id'] in FIX:p.update(FIX[p['id']])
  if p['id'] in FIX:
   replacements=[
    ('Turkish Alternative / Indie','Alternative / Indie'),('Turkish Electronic Pop','Electronic Pop'),
    ('Turkish Dance Pop','Dance Pop'),('Turkish Afro House','Afro House – Vocal Layer'),
    ('Turkish contemporary R&B','Contemporary R&B'),('Turkish R&B','R&B'),
    ('Turkish Rap','Rap'),('Turkish Drill','Drill'),
    ('Turkish alternative pop','Alternative pop'),('Turkish electronic pop','Electronic pop'),
    ('Turkish dance pop','Dance pop'),('Turkish afro house','Afro House'),
    ('Turkish drill','Drill'),('Turkish rap','Rap'),
    ('subtle Turkish melodic colors','optional melodic color')
   ]
   def scrub(value):
    if isinstance(value,str):
     for old,new in replacements:value=value.replace(old,new)
     return value
    if isinstance(value,list):return [scrub(x) for x in value]
    if isinstance(value,dict):return {k:scrub(v) for k,v in value.items()}
    return value
   for key in list(p):
    if key not in ('id','slug','display_name_tr'):p[key]=scrub(p[key])
   # Remove any remaining nationality marker from the selected profile's user-facing metadata.
   for key in ('name','primary_genre','region_or_scene'):
    assert 'Turkish' not in str(p.get(key,'')),(p['id'],key,p.get(key))
 for pid in FIX:
  p=next(x for x in profiles if x['id']==pid)
  assert p['id'] in ids and 'turkish-music' not in p.get('tags',[])
 for p in profiles:
  if p['id'] not in FIX: continue
  assert 'Turkish' not in json.dumps(p,ensure_ascii=False)
for rel in ['data/music_dna_global_v1_1.json','www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json']:
 p=root/rel;o=json.loads(p.read_text(encoding='utf-8'));update_catalog(o);p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
app_paths=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']
for rel in app_paths:
 p=root/rel;s=p.read_text(encoding='utf-8')
 marker='const GLOBAL_MUSIC_DNA=';a=s.index(marker)+len(marker);b=s.index(';\nconst TECHNIQUE_MODULES',a)
 obj=json.loads(s[a:b]);update_catalog(obj)
 s=s[:a]+json.dumps(obj,ensure_ascii=False,separators=(',',':'))+s[b:]
 labels='const DNA_LABELS_TR_BY_ID='+json.dumps(TR,ensure_ascii=False,separators=(',',':'))+';'
 if 'const DNA_LABELS_TR_BY_ID=' in s:
  s=re.sub(r'const DNA_LABELS_TR_BY_ID=\{.*?\};',lambda _:labels,s,count=1)
 else:
  idx=s.index('const DNA_LABELS_TR=');s=s[:idx]+labels+s[idx:]
 old="function localizedDnaLabel(label){const pref=localStorage.getItem('songdna_app_language')||'auto';const lang=pref==='auto'?(window.MelodyDNAI18n?.deviceLocale?.()||'en'):pref;return window.MelodyDNAI18n?.translateDnaLabel?.(label,lang)||(lang==='tr'?DNA_LABELS_TR[label]||label:label);}dna.forEach((d,i)=>$('dna').append(new Option(localizedDnaLabel(d[0]),i)));"
 new="function localizedDnaLabel(label,index){const pref=localStorage.getItem('songdna_app_language')||'auto';const lang=pref==='auto'?(window.MelodyDNAI18n?.deviceLocale?.()||'en'):pref;const profile=GLOBAL_MUSIC_DNA?.music_dna_profiles?.[index];const prefix=(String(label).match(/^\\d{2} · /)||[])[0]||'';const technical=prefix+(profile?.name||String(label).replace(/^\\d{2} · /,''));const turkish=profile?.display_name_tr||(profile?.id?DNA_LABELS_TR_BY_ID[profile.id]:'');if(lang==='tr')return technical+(turkish?' ('+turkish+')':'');if(lang==='en')return technical;return window.MelodyDNAI18n?.translateDnaLabel?.(label,lang)||technical;}dna.forEach((d,i)=>$('dna').append(new Option(localizedDnaLabel(d[0],i),i)));"
 if old in s:s=s.replace(old,new)
 elif new not in s:raise AssertionError('localizer not found: '+rel)
 s=s.replace('dna:d[0],style:d[1]','dna:gp?.name||d[0],style:d[1]')
 s=s.replace('buildFusionProfile(d[0],','buildFusionProfile(gp?.name||d[0],')
 s=s.replace('dnaName:d[0]','dnaName:gp?.name||d[0]')
 # Add the new editorial dimensions to the visible score legend.
 oldlabels="language_identity:lyricMindText('Dil kimliği','Language identity')"
 newlabels=oldlabels+",chorus_hook_strength:lyricMindText('Nakarat / nakarat kancası','Chorus / hook strength'),originality_freshness:lyricMindText('Özgünlük ve tazelik','Originality & freshness'),music_dna_fit:lyricMindText('Music DNA uyumu','Music DNA fit')"
 s=s.replace(oldlabels,newlabels)
 s=s.replace("'Dil kimliği':'Language identity',","'Dil kimliği':'Language identity','Nakarat / nakarat kancası':'Chorus / hook strength','Özgünlük ve tazelik':'Originality & freshness','Music DNA uyumu':'Music DNA fit',")
 p.write_text(s,encoding='utf-8')
# Keep all engine mirrors byte-identical after the source changes.
for source,targets in [
 ('app.js',['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']),
 ('data/music_dna_global_v1_1.json',['www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json'])
]:
 base=(root/source).read_bytes()
 for rel in targets:(root/rel).write_bytes(base)
# Stage356 snapshots the catalog names into its 79-profile resolver. Refresh only the seven
# corrected identities after Stage356 has been applied, without touching its lyric directions.
genre_paths=['genre-lyric-standard-engine.js','www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets-runtime/www/genre-lyric-standard-engine.js']
for rel in genre_paths:
 p=root/rel;s=p.read_text(encoding='utf-8')
 marker='const STAGE356_PROFILES='
 if marker in s:
  a=s.index(marker)+len(marker);b=s.index(';\nfunction resolve(c={})',a)
  snapshot=json.loads(s[a:b])
  for pid,fix in FIX.items():
   if pid in snapshot:snapshot[pid]['name']=fix['name']
  s=s[:a]+json.dumps(snapshot,ensure_ascii=False,separators=(',',':'))+s[b:]
 p.write_text(s,encoding='utf-8')
# Keep the ad-lib profile lookup's technical names aligned with the canonical catalog.
adlib_paths=['genre-adlib-engine.js','www/genre-adlib-engine.js','android-wrapper/app/src/main/assets/genre-adlib-engine.js','android-wrapper/app/src/main/assets/www/genre-adlib-engine.js']
adlib_names={'MDNA-031':'Rap','MDNA-032':'Drill','MDNA-033':'R&B','MDNA-034':'Afro House – Vocal Layer','MDNA-035':'Electronic Pop','MDNA-036':'Alternative / Indie','MDNA-039':'Dance Pop'}
for rel in adlib_paths:
 p=root/rel;s=p.read_text(encoding='utf-8')
 for pid,name in adlib_names.items():
  s=re.sub(r"(\['"+re.escape(pid)+r"','[^']*','')[^']*(')",lambda m:m.group(1)+name+m.group(2),s)
 p.write_text(s,encoding='utf-8')
for source,targets in [
 ('genre-lyric-standard-engine.js',['www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets-runtime/www/genre-lyric-standard-engine.js']),
 ('genre-adlib-engine.js',['www/genre-adlib-engine.js','android-wrapper/app/src/main/assets/genre-adlib-engine.js','android-wrapper/app/src/main/assets/www/genre-adlib-engine.js'])
]:
 base=(root/source).read_bytes()
 for rel in targets:(root/rel).write_bytes(base)

oldkeys="['language_naturalness','meaning_story','rhyme_flow','singability','genre_fit','language_identity']"
newkeys="['language_naturalness','meaning_story','rhyme_flow','singability','genre_fit','language_identity','chorus_hook_strength','originality_freshness','music_dna_fit']"
old_schema='"scores":{"language_naturalness":9,"meaning_story":9,"rhyme_flow":8,"singability":8,"genre_fit":9,"language_identity":10}'
new_schema='"scores":{"language_naturalness":9,"meaning_story":9,"rhyme_flow":8,"singability":8,"genre_fit":9,"language_identity":10,"chorus_hook_strength":8,"originality_freshness":8,"music_dna_fit":9}'
extra='- Score chorus_hook_strength for the actual chorus, refrain or recurring vocal anchor; do not demand a conventional chorus from forms that do not use one. For non-chorus forms, assess the strongest recurring structural or vocal anchor.\n- Score originality_freshness from narrator, viewpoint, conflict, emotional turn and language. Do not reward merely swapping one repeated prop for another; do not require unusual objects or forced plot twists.\n- Score music_dna_fit separately from genre vocabulary: assess phrasing, vocal density, refrain behavior, section delivery and register against the selected PRIMARY Music DNA. Secondary fusion is only a layer; lyric language is independent of genre identity.'
for rel in ['lyrics-coherence-engine.js','www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets-runtime/www/lyrics-coherence-engine.js']:
 p=root/rel;s=p.read_text(encoding='utf-8')
 s=s.replace(oldkeys,newkeys).replace(old_schema,new_schema)
 s=s.replace("const scoreKeys=Array.isArray(meta.scoreKeys)&&meta.scoreKeys.length?meta.scoreKeys:['language_naturalness','meaning_story','rhyme_flow','singability','genre_fit','language_identity'];","const scoreKeys=Array.isArray(meta.scoreKeys)&&meta.scoreKeys.length?meta.scoreKeys:['language_naturalness','meaning_story','rhyme_flow','singability','genre_fit','language_identity','chorus_hook_strength','originality_freshness','music_dna_fit'];")
 needle='Do not award high scores because the theme is clear'
 if extra not in s:
  s=s.replace(needle,extra+'\n'+needle)
 p.write_text(s,encoding='utf-8')
oldweights='weights:{language_naturalness:25,meaning_story:30,rhyme_flow:10,singability:10,genre_fit:10,language_identity:15},minDimensions:6'
newweights='weights:{language_naturalness:18,meaning_story:18,rhyme_flow:8,singability:8,genre_fit:8,language_identity:8,chorus_hook_strength:12,originality_freshness:10,music_dna_fit:10},minDimensions:9'
for rel in ['score-calibration-engine.js','www/score-calibration-engine.js','android-wrapper/app/src/main/assets/score-calibration-engine.js','android-wrapper/app/src/main/assets/www/score-calibration-engine.js','android-wrapper/app/src/main/assets-runtime/www/score-calibration-engine.js']:
 p=root/rel;s=p.read_text(encoding='utf-8')
 assert oldweights in s,rel
 p.write_text(s.replace(oldweights,newweights),encoding='utf-8')
g=root/'android-wrapper/app/build.gradle.kts';s=g.read_text(encoding='utf-8')
s=s.replace('versionCode = 195','versionCode = 196').replace('versionName = "8.5.95"','versionName = "8.5.96"')
assert 'versionCode = 196' in s and 'versionName = "8.5.96"' in s
g.write_text(s,encoding='utf-8')
print('Stage357 applied: precise profile scope, 79 stable IDs, bilingual display labels, English Gemini identities, nine LYRICMIND dimensions, version 8.5.96.')
