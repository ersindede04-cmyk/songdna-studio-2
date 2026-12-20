from pathlib import Path
import json,re,sys
r=Path(sys.argv[1])
ROWS='''
MDNA-001|Organic Afro House|Organik Afro House
MDNA-002|Syncopated Afro|Senkoplu Afro
MDNA-003|Evolving Afro|Gelişen Afro
MDNA-004|African Dance|Afrika Dansı
MDNA-005|Vocal Afro|Vokal Afro
MDNA-006|Melodic Trap|Melodik Trap
MDNA-007|Modern Trap|Modern Trap
MDNA-008|Dark Trap|Karanlık Trap
MDNA-009|Emotional Trap|Duygusal Trap
MDNA-010|Melodic Rap|Melodik Rap
MDNA-011|Organic Rap|Organik Rap
MDNA-012|Dark Rap|Karanlık Rap
MDNA-013|Turkish Pop|Türkçe Pop
MDNA-014|Turkish Emotional Pop|Duygusal Türkçe Pop
MDNA-015|Turkish Arabesk Rap|Türkçe Arabesk Rap
MDNA-016|Bollywood Cinematic|Bollywood Sinematik
MDNA-017|Desi Rhythm|Desi Ritmi
MDNA-018|Indian Emotional|Hint Duygusal
MDNA-019|Afro House – Organic Percussion|Afro House – Organik Perküsyon
MDNA-020|Amapiano – Log Drum Groove|
MDNA-021|Dancehall / Reggae Groove|Dancehall / Reggae Ritmi
MDNA-022|Drill – Sliding 808|Kaydırmalı 808 Drill
MDNA-023|Flamenco – Compás & Guitar|Flamenko – Compás ve Gitar
MDNA-024|Balkan Brass & Dance|Balkan Bakır Üflemeli ve Dans
MDNA-025|Hindustani Vocal – Alaap & Taan|Hindustani Vokal – Alaap ve Taan
MDNA-026|Carnatic – Tala & Mridangam|Karnatik – Tala ve Mridangam
MDNA-027|Turkish Makam – Vocal Ornamentation|Türk Makamı – Vokal Süslemeleri
MDNA-028|Aegean Zeybek – Regional Folk Character|Ege Zeybek – Bölgesel Halk Karakteri
MDNA-029|Arabic Percussion – Maqsum / Baladi|Arap Perküsyonu – Maqsum / Baladi
MDNA-030|African Call-and-Response Vocal Layer|Afrika Çağrı-Yanıt Vokal Katmanı
MDNA-031|Rap|
MDNA-032|Drill|
MDNA-033|R&B|
MDNA-034|Afro House – Vocal Layer|Afro House – Vokal Katmanı
MDNA-035|Electronic Pop|Elektronik Pop
MDNA-036|Alternative / Indie|Alternatif / Indie
MDNA-037|Modern Arabesk|
MDNA-038|Anatolian Rock|Anadolu Rock
MDNA-039|Dance Pop|Dans Pop
MDNA-040|Turkish Pop|Türkçe Pop
MDNA-041|Gamelan|
MDNA-042|Gnawa|
MDNA-043|Pansori|
MDNA-044|Urtiin Duu|
MDNA-045|Georgian Polyphonic Singing|Gürcü Çok Sesli Şarkı Söyleme
MDNA-046|Samba de Roda|
MDNA-047|Maloya|
MDNA-048|Morin Khuur|
MDNA-049|Albanian Folk Iso-Polyphony|Arnavut Halk Iso-Polifonisi
MDNA-050|Mugham|Muğam
MDNA-051|Cuban Son|Küba Sonu
MDNA-052|Baul Songs|Baul Şarkıları
MDNA-053|Canto a Tenore|
MDNA-054|Ahellil of Gourara|Gourara Ahellil’i
MDNA-055|Detroit Techno|Detroit Tekno
MDNA-056|UK Garage|
MDNA-057|Highlife|
MDNA-058|Soukous|
MDNA-059|Mbalax|
MDNA-060|Amapiano|
MDNA-061|Raï|
MDNA-062|Bomba|
MDNA-063|Plena|
MDNA-064|Son Jarocho|
MDNA-065|Jungle|
MDNA-066|Drum & Bass|Davul ve Bas
MDNA-067|Turkish Folk Music|Türk Halk Müziği
MDNA-068|Turkish Classical Art Music|Türk Sanat Müziği
MDNA-069|Contemporary Pop|Çağdaş Pop
MDNA-070|Global Pop|Evrensel Pop
MDNA-071|Mainstream Pop|Ana Akım Pop
MDNA-072|Contemporary Pop|Çağdaş Pop
MDNA-073|K-Pop|
MDNA-074|J-Pop|
MDNA-075|Latin Pop|
MDNA-077|Turkish Arabesk|Türk Arabesk
MDNA-078|Turkish Fantasy Music|Türk Fantazi Müziği
MDNA-079|Classical Orchestral Music|Klasik Orkestra Müziği
MDNA-080|Classical Chamber Music|Klasik Oda Müziği
MDNA-081|Karadeniz Regional Folk|Karadeniz Bölgesel Halk Müziği
MDNA-082|Eastern Anatolian Regional Folk|Doğu Anadolu Bölgesel Halk Müziği
'''
M={}
for line in ROWS.strip().splitlines():
 pid,en,tr=line.split('|');M[pid]=(en,tr)
TR={k:v[1] for k,v in M.items()}
ADJUST={
'MDNA-031':('Rap',['selector-profile','rap','hip-hop'],['Contemporary hip-hop rap','rhythmic flow','punchy drums','modern bass']),
'MDNA-032':('Drill',['selector-profile','drill'],['Drill rhythm','sliding 808','sharp hi-hats','dark strings','syncopated flow']),
'MDNA-033':('R&B',['selector-profile','rnb'],['Contemporary R&B','soulful vocal runs','warm keys','deep bass','modern groove']),
'MDNA-034':('Afro House',['selector-profile','afro-house'],['Afro House','organic percussion','deep house bass','hypnotic groove','selected melodic colors']),
'MDNA-035':('Electronic Pop',['selector-profile','electronic-pop'],['Electronic pop','synth-pop production','polished dance beat','modern vocal hooks']),
'MDNA-036':('Alternative / Indie',['selector-profile','alternative','indie'],['Alternative pop','indie textures','organic guitars','atmospheric production']),
'MDNA-039':('Dance Pop',['selector-profile','dance-pop'],['Dance pop','bright synth hooks','club-ready kick','melodic vocal chorus'])}
def normalize_profile(x):
 pid=x['id'];en,tr=M[pid];x['name']=en;x['display_name_tr']=tr
 if pid in ADJUST:
  primary,tags,traits=ADJUST[pid];x['primary_genre']=primary;x['region_or_scene']='Global contemporary music scene';x['tags']=tags;x['musical_traits']=traits
  x['instrument_guidance']="Build the instrument palette from this profile's documented musical traits ("+'; '.join(traits)+") and any instruments explicitly named elsewhere in its profile. Assign each selected sound a clear lead, rhythmic, bass, harmonic or atmospheric role only when that role is supported by the profile. Do not invent culturally specific instruments, treat every listed sound as mandatory, or let secondary layers replace the primary identity. Keep optional sounds optional and preserve manual selections."
for rel in ['data/music_dna_global_v1_1.json','www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json']:
 p=r/rel;o=json.loads(p.read_text(encoding='utf-8'));assert len(o['music_dna_profiles'])==79
 for x in o['music_dna_profiles']:normalize_profile(x)
 p.write_text(json.dumps(o,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for rel in ['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']:
 p=r/rel;s=p.read_text(encoding='utf-8');marker='const GLOBAL_MUSIC_DNA=';a=s.index(marker)+len(marker);b=s.index(';\nconst TECHNIQUE_MODULES',a);o=json.loads(s[a:b])
 old={x['id']:x['name'] for x in o['music_dna_profiles']}
 for x in o['music_dna_profiles']:normalize_profile(x)
 s=s[:a]+json.dumps(o,ensure_ascii=False,separators=(',',':'))+s[b:]
 for pid,(en,tr) in M.items():
  if pid in old:s=s.replace(pid+' · '+old[pid],pid+' · '+en)
 maptext='const DNA_LABELS_TR_BY_ID='+json.dumps(TR,ensure_ascii=False,separators=(',',':'))+';\n'
 if 'const DNA_LABELS_TR_BY_ID=' not in s:
  i=s.index('const DNA_LABELS_EN=');s=s[:i]+maptext+s[i:]
 oldfn="function localizedDnaLabel(label){const pref=localStorage.getItem('songdna_app_language')||'auto';const lang=pref==='auto'?(window.MelodyDNAI18n?.deviceLocale?.()||'en'):pref;return window.MelodyDNAI18n?.translateDnaLabel?.(label,lang)||(lang==='tr'?DNA_LABELS_TR[label]||label:label);}dna.forEach((d,i)=>$('dna').append(new Option(localizedDnaLabel(d[0]),i)));"
 newfn="function localizedDnaLabel(label,index){const lang=currentInterfaceLocale();const raw=String(label);const id=(raw.match(/MDNA-\\d{3}/)||[])[0]||GLOBAL_MUSIC_DNA?.music_dna_profiles?.[index]?.id;const profile=id?GLOBAL_MUSIC_DNA?.music_dna_profiles?.find(x=>x.id===id):GLOBAL_MUSIC_DNA?.music_dna_profiles?.[index];const prefix=(raw.match(/^(?:\\d{2} · |MDNA-\\d{3} · )/)||[])[0]||'';const technical=prefix+(profile?.name||raw.replace(/^(?:\\d{2} · |MDNA-\\d{3} · )/,''));const trName=profile?.display_name_tr||DNA_LABELS_TR_BY_ID[id];return lang==='tr'&&trName?technical+' ('+trName+')':technical;}dna.forEach((d,i)=>$('dna').append(new Option(localizedDnaLabel(d[0],i),i)));"
 if oldfn in s:s=s.replace(oldfn,newfn)
 elif newfn not in s:raise AssertionError('localizedDnaLabel missing: '+rel)
 s=s.replace("const baseContext={recentAdlibIds:readRecentAdlibIds(),dna:d[0],style:d[1]","const baseContext={recentAdlibIds:readRecentAdlibIds(),dna:gp?.name||d[0],style:d[1]")
 s=s.replace('baseContext.fusionProfile=buildFusionProfile(d[0],','baseContext.fusionProfile=buildFusionProfile(gp?.name||d[0],')
 s=s.replace('dnaName:d[0]','dnaName:gp?.name||d[0]')
 oldlabels="language_identity:lyricMindText('Dil kimliği','Language identity')}"
 newlabels="language_identity:lyricMindText('Dil kimliği','Language identity'),chorus_hook_strength:lyricMindText('Nakarat / nakarat kancası','Chorus / hook strength'),originality_freshness:lyricMindText('Özgünlük ve tazelik','Originality & freshness'),music_dna_fit:lyricMindText('Music DNA uyumu','Music DNA fit')}"
 if oldlabels in s:s=s.replace(oldlabels,newlabels)
 p.write_text(s,encoding='utf-8')
for rel in ['genre-lyric-standard-engine.js','www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets-runtime/www/genre-lyric-standard-engine.js']:
 p=r/rel
 if not p.exists():continue
 s=p.read_text(encoding='utf-8')
 for pid,(en,tr) in M.items():s=re.sub(r'("'+re.escape(pid)+r'":\{"name":")[^"]*(")',lambda m:m.group(1)+en+m.group(2),s)
 p.write_text(s,encoding='utf-8')
for rel in ['genre-adlib-engine.js','www/genre-adlib-engine.js','android-wrapper/app/src/main/assets/genre-adlib-engine.js','android-wrapper/app/src/main/assets/www/genre-adlib-engine.js']:
 p=r/rel
 if not p.exists():continue
 s=p.read_text(encoding='utf-8')
 for pid,(en,tr) in M.items():s=re.sub(r"\['"+re.escape(pid)+r"','([^']*)','([^']*)'",lambda m:"['"+pid+"','"+m.group(1)+"','"+en+"'",s)
 p.write_text(s,encoding='utf-8')
oldkeys="['language_naturalness','meaning_story','rhyme_flow','singability','genre_fit','language_identity']";newkeys="['language_naturalness','meaning_story','rhyme_flow','singability','genre_fit','language_identity','chorus_hook_strength','originality_freshness','music_dna_fit']"
oldschema='"scores":{"language_naturalness":9,"meaning_story":9,"rhyme_flow":8,"singability":8,"genre_fit":9,"language_identity":10}'
newschema='"scores":{"language_naturalness":9,"meaning_story":9,"rhyme_flow":8,"singability":8,"genre_fit":9,"language_identity":10,"chorus_hook_strength":8,"originality_freshness":8,"music_dna_fit":9}'
extra="Score chorus_hook_strength for the actual chorus, refrain or recurring vocal anchor; do not demand a conventional chorus from forms that do not use one. In a genuinely non-chorus form, assess the strongest recurring structural/vocal anchor instead.\n- Score originality_freshness from narrator, viewpoint, conflict, emotional turn and language. Do not reward merely swapping one repeated prop for another; do not require unusual objects or forced plot twists.\n- Score music_dna_fit separately from genre vocabulary: assess phrasing, vocal density, refrain behavior, section delivery and register against the selected PRIMARY Music DNA. Secondary fusion is only a layer; lyric language is independent of genre identity.\n- Keep genre_fit focused on idiomatic register and artistic conventions; keep music_dna_fit focused on profile-specific vocal and structural behavior."
for rel in ['lyrics-coherence-engine.js','www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets-runtime/www/lyrics-coherence-engine.js']:
 p=r/rel;s=p.read_text(encoding='utf-8');s=s.replace(oldkeys,newkeys).replace(oldschema,newschema);s=s.replace('Evaluate six dimensions: language identity/grammar, natural word choice and idiom, semantic/story coherence, rhyme and sound pattern where the selected form uses them, syllabic/rhythmic singability, and selected genre/tradition fit.','Evaluate nine dimensions: language identity/grammar, natural word choice and idiom, semantic/story coherence, rhyme and sound pattern where the selected form uses them, syllabic/rhythmic singability, selected genre/tradition fit, chorus/refrain strength, originality/freshness and primary Music DNA fit.\n- '+extra);p.write_text(s,encoding='utf-8')
weights='{language_naturalness:18,meaning_story:18,rhyme_flow:8,singability:8,genre_fit:8,language_identity:8,chorus_hook_strength:12,originality_freshness:10,music_dna_fit:10}'
for rel in ['score-calibration-engine.js','www/score-calibration-engine.js','android-wrapper/app/src/main/assets/score-calibration-engine.js','android-wrapper/app/src/main/assets/www/score-calibration-engine.js','android-wrapper/app/src/main/assets-runtime/www/score-calibration-engine.js']:
 p=r/rel;s=p.read_text(encoding='utf-8');s=re.sub(r"lyricsEditorial:\{weights:\{[^}]+\},minDimensions:6,minCoverage:1\.0",'lyricsEditorial:{weights:'+weights+',minDimensions:9,minCoverage:1.0',s,count=1);p.write_text(s,encoding='utf-8')
g=r/'android-wrapper/app/build.gradle.kts';s=g.read_text();assert 'versionCode = 195' in s and 'versionName = "8.5.95"' in s;s=s.replace('versionCode = 195','versionCode = 196').replace('versionName = "8.5.95"','versionName = "8.5.96"');g.write_text(s)
print('Stage357 applied: 79 profiles, bilingual selector names, English prompt identity, 9 LYRICMIND dimensions, version 8.5.96.')
