from pathlib import Path
import sys,json,shutil
r=Path(sys.argv[1])
p=r/'genre-lyric-standard-engine.js'
s=p.read_text()
profiles=json.loads((r/'data/music_dna_global_v1_1.json').read_text())['music_dna_profiles']
# Individual lyric guidance, indexed by the catalog's stable profile IDs.
# Existing genre rules and universal standards remain intact.
import runpy
lines=runpy.run_path('scripts/stage356-directions.py')['DIRECTIONS']
assert len(lines)==len(profiles), (len(lines),len(profiles))
items={x['id']:{'name':x['name'],'guidance':line+' '+x.get('lyrics_guidance','')} for x,line in zip(profiles,lines)}
assert len(items)==79
pos=s.index('function resolve(c={})')
s=s[:pos]+'const STAGE356_PROFILES='+json.dumps(items,ensure_ascii=False,separators=(',',':'))+';'+chr(10)+s[pos:]
old='return RULES.find(x=>x.re.test(value))||null;'
new="""const id=p.id||(String(c.dna||'').match(/MDNA-[0-9]{3}/)||[])[0];const exact=STAGE356_PROFILES[id];const existing=RULES.find(x=>x.re.test(exact?exact.name:value))||null;if(!exact)return existing;return {name:exact.name,status:existing?existing.status:'untested-starting-profile',g:[existing?.g,exact.guidance].filter(Boolean).join(' ')};"""
assert old in s
s=s.replace(old,new)
p.write_text(s)
for base in [r,r/'www',r/'android-wrapper/app/src/main/assets',r/'android-wrapper/app/src/main/assets/www',r/'android-wrapper/app/src/main/assets-runtime/www']:
 f=base/'index.html';h=f.read_text()
 start=h.index('<div class="field"><label for="smartProductionMode">')
 end=h.index('<div class="field" id="easyPrimaryDnaField">',start)
 block=h[start:end];h=h[:start]+h[end:]
 i=h.index('<div id="stage347Workspace"');h=h[:i]+block+h[i:]
 h=h.replace('class="sub" id="smartProductionModeHelp"','class="sub" id="smartProductionModeHelp" hidden')
 h=h.replace('Şarkı dili · Gemini doğrudan bu dilde yazar','Şarkı dili')
 f.write_text(h)
 if base!=r:shutil.copy2(p,base/p.name)
g=r/'android-wrapper/app/build.gradle.kts'
v=g.read_text().replace('versionCode = 194','versionCode = 195').replace('versionName = "8.5.94"','versionName = "8.5.95"')
g.write_text(v)
print('Stage356: 79 catalog-specific guides; existing rules retained; mode moved to advanced.')
