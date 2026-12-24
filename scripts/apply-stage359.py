"""Stage358: append 21 electronic profiles; preserve all Stage357 identities."""
from pathlib import Path
import json,sys
root=Path(sys.argv[1])
rows=json.loads("[[\"Melodic Techno\",\"Melodik Tekno\",124,\"rolling kick, evolving arpeggios, emotional synth motifs, spacious builds\",\"Use sparse evocative vocal motifs; let instrumental tension and release lead.\"],[\"Hard Techno\",\"Sert Tekno\",145,\"distorted kick, driving percussion, industrial stabs, high energy\",\"Use short forceful rhythmic chants only when requested; avoid forced verses.\"],[\"Dark Techno\",\"Karanlık Tekno\",132,\"dark drones, pulsing bass, metallic percussion, tense atmosphere\",\"Use restrained unsettling imagery and short processed phrases; avoid stock menace.\"],[\"Minimal Techno\",\"Minimal Tekno\",126,\"stripped percussion, subtle microvariation, dry kick, sparse bass\",\"Use minimal meaningful fragments with space; repetition must be intentional.\"],[\"Acid Techno\",\"Asit Tekno\",135,\"resonant acid bass sequence, squelching filter sweeps, driving drums\",\"Use clipped rhythmic hooks around the acid sequence; avoid dense lyrics.\"],[\"Progressive Trance\",\"Progresif Trans\",132,\"rolling bass, gradual harmonic builds, evolving arpeggios, trance leads\",\"Use flowing melodic lines and a recurring emotional hook with instrumental space.\"],[\"Uplifting Trance\",\"Yükselen Trans\",138,\"bright supersaw leads, soaring melody, euphoric breakdown, driving kick\",\"Use clear uplifting imagery and a singable sustained hook; avoid empty motivational slogans.\"],[\"Psytrance\",\"Psikedelik Trans\",145,\"psychedelic synth sequences, rolling bass, fast four-on-the-floor, modulated effects\",\"Prefer instrumental development; if vocals requested use brief rhythmic phrases.\"],[\"Liquid Drum & Bass\",\"Akışkan Davul ve Bas\",174,\"fluid breakbeats, warm sub bass, soulful keys, airy pads\",\"Use intimate flowing soulful phrasing with space over fast breaks.\"],[\"Neurofunk\",\"Nörofunk\",174,\"modulated bass design, precise breakbeats, dark futuristic textures\",\"Use sparse clipped vocal samples or short rhythmic lines; leave bass passages open.\"],[\"Dubstep\",\"Dabstep\",140,\"half-time drums, heavy sub bass, wobble bass, drop contrast\",\"Use short hook phrases and clear pauses around drops; avoid mandatory full verses.\"],[\"Future Bass\",\"Gelecek Bas\",150,\"bright detuned chords, sidechain movement, melodic bass drops, vocal chops\",\"Use simple melodic hooks with natural emotional phrasing; allow vocal chops.\"],[\"Future House\",\"Gelecek House\",126,\"bouncy bass synth, punchy house kick, bright plucks, club drops\",\"Use concise catchy rhythmic vocal hooks and purposeful repetition.\"],[\"Bass House\",\"Bas House\",128,\"heavy bass riffs, four-on-the-floor kick, crisp percussion, syncopated drops\",\"Use short punchy club phrases with space for bass responses.\"],[\"Funky House\",\"Funk House\",125,\"funk guitar chops, syncopated bass, house kick, bright percussion\",\"Use playful conversational dance hooks and rhythmic call-and-response.\"],[\"Disco House\",\"Disko House\",124,\"disco bassline, string stabs, filtered guitar, steady house drums\",\"Use warm dancefloor refrains and soulful group responses without filler.\"],[\"Synthwave\",\"Sentez Dalgası\",100,\"retro analog synths, gated drums, pulsing arpeggios, cinematic pads\",\"Use evocative scene-based lines and a clear melodic hook; avoid generic nostalgia.\"],[\"Future Garage\",\"Gelecek Garaj\",130,\"shuffled two-step drums, atmospheric pads, deep sub bass, chopped vocals\",\"Use intimate fragmented vocal lines with space and emotional continuity.\"],[\"Ambient Electronic\",\"Ambient Elektronik\",80,\"slow evolving pads, granular textures, spacious reverb, subtle electronic pulse\",\"Default to instrumental; if vocals requested use sparse spacious meaningful lines.\"],[\"Breakbeat\",\"Kırık Ritim\",132,\"syncopated break drums, punchy bass, chopped percussion, energetic edits\",\"Use rhythmically agile short phrases with deliberate gaps and repeatable hooks.\"],[\"UK Garage – 2-Step\",\"İngiliz Garajı – 2 Adım\",132,\"two-step shuffled drums, swung hi-hats, deep bass, chopped soulful vocals\",\"Use syncopated short vocal hooks, natural soulful phrasing and call-and-response; leave room for the two-step groove.\"]]")
paths=['data/music_dna_global_v1_1.json','www/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/data/music_dna_global_v1_1.json','android-wrapper/app/src/main/assets/www/data/music_dna_global_v1_1.json']
obj=json.loads((root/paths[0]).read_text())
profiles=obj['music_dna_profiles']
assert len(profiles)==79
ids={p['id'] for p in profiles}
assert 'MDNA-056' in ids
import subprocess, re, copy
ui=json.loads(subprocess.check_output(['node','-e',"const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');eval(s.slice(0,s.indexOf('const GLOBAL_MUSIC_DNA='))+';console.log(JSON.stringify(dna))');",str(root/'app.js')],text=True))
restored=[]
for label,traits,bpm in ui:
 m=re.match(r'MDNA-(\d{3})\s*[·-]\s*(.*)',label)
 if not m or 'MDNA-'+m.group(1) in ids: continue
 pid='MDNA-'+m.group(1); name=m.group(2)
 p=copy.deepcopy(profiles[0])
 p.update(id=pid,slug='restored-'+pid.lower(),name=name,display_name_tr=name,primary_genre=name,subgenre_or_scene=None,region_or_scene='Existing profile',tags=['restored'],musical_traits=[traits],mood_atmosphere=['User selected'],arrangement_guidance=traits,prompt_guidance='Preserve selected genre and user choices. '+traits,suno_styles_seed=traits,lyrics_guidance='Use natural genre-appropriate language, coherent scenes and intentional repetition. Preserve user choices.',classic_arrangement_guidance=traits,modern_arrangement_guidance=traits,hybrid_arrangement_guidance=traits,instrument_guidance=traits,music_domain='traditional' if int(m.group(1)) in (81,82) else 'modern')
 profiles.append(p);restored.append(p);ids.add(pid)
assert len(restored)==13, len(restored)
new=[]
for i,(name,tr,bpm,traits,lyric) in enumerate(rows,94):
 pid=f'MDNA-{i:03d}'
 assert pid not in ids
 seed=f'{name}, {traits}'
 p=dict(id=pid,slug='stage358-'+name.lower().replace(' ','-').replace('–','').replace('&','and'),name=name,display_name_tr=tr,primary_genre=name,subgenre_or_scene=None,region_or_scene='Global electronic music',tags=['selector-profile','electronic'],musical_traits=[traits],mood_atmosphere=['User-selected mood; do not impose a fixed emotional character.'],prompt_guidance='Preserve the selected primary genre, lyric language and manual choices. '+traits,suno_styles_seed=seed,lyrics_guidance=lyric+' Apply the universal natural lyric standard; avoid forced rhyme, filler and accidental repetition. Instrumental when requested; do not force verse/chorus.',evidence_status='Editorial starting profile; not yet listening-tested.',source_refs=[],arrangement_guidance='Build a coherent arrangement around '+traits+'. '+lyric,classic_arrangement_guidance='Preserve defining genre rhythm and sound: '+traits,modern_arrangement_guidance='Use contemporary production while retaining '+traits,hybrid_arrangement_guidance='Blend optional layers without replacing '+traits,music_domain='modern',instrument_guidance='Assign distinct roles to '+traits+'; preserve manual selections.',quality_standard={'standard_id':'SONGDNA-UNIVERSAL-MUSIC-CONTENT-STANDARD','version':'1.0','review_status':'editorial starting profile'})
 profiles.append(p);new.append(p)
assert len(profiles)==113 and len({p['id'] for p in profiles})==100
for rel in paths:(root/rel).write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
apps=['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']
for rel in apps:
 f=root/rel;s=f.read_text();marker='const GLOBAL_MUSIC_DNA=';a=s.index(marker)+len(marker);b=s.index(';\nconst TECHNIQUE_MODULES',a)
 embedded=json.loads(s[a:b]);assert len(embedded['music_dna_profiles'])==79
 embedded['music_dna_profiles'].extend(restored+new)
 s=s[:a]+json.dumps(embedded,ensure_ascii=False,separators=(',',':'))+s[b:]
 pos=s.index(marker)
 entries=[[p['id']+' · '+p['name'],p['suno_styles_seed'],row[2]] for p,row in zip(new,rows)]
 missing=[p for p in embedded['music_dna_profiles'] if p['id'] not in {('MDNA-'+v[0][:2].zfill(3) if v[0][:2].isdigit() else v[0][:8]) for v in ui} and p['id'] not in {n['id'] for n in new}]
 entries=[ [p['id']+' · '+p['name'],p.get('suno_styles_seed') or p.get('arrangement_guidance') or p['name'],110] for p in missing ]+entries
 s=s[:pos]+'dna.push(...'+json.dumps(entries,ensure_ascii=False,separators=(',',':'))+');\n'+s[pos:]
 f.write_text(s)
engines=['genre-lyric-standard-engine.js','www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets/www/genre-lyric-standard-engine.js','android-wrapper/app/src/main/assets-runtime/www/genre-lyric-standard-engine.js']
for rel in engines:
 f=root/rel;s=f.read_text();pos=s.index('function resolve(c={})')
 mapping={p['id']:{'name':p['name'],'guidance':p['lyrics_guidance']} for p in restored+new}
 s=s[:pos]+'Object.assign(STAGE356_PROFILES,'+json.dumps(mapping,ensure_ascii=False,separators=(',',':'))+');\n'+s[pos:];f.write_text(s)
g=root/'android-wrapper/app/build.gradle.kts';s=g.read_text().replace('versionCode = 196','versionCode = 198').replace('versionName = "8.5.96"','versionName = "8.5.98"');assert 'versionCode = 198' in s;g.write_text(s)
print('Stage359: 113 catalog profiles; 21 new electronic profiles.')
