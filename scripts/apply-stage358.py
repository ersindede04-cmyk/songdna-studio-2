from pathlib import Path
import sys
r=Path(sys.argv[1])
engine='stage315-editorial-story-engine.js'
for base in [r,r/'www',r/'android-wrapper/app/src/main/assets',r/'android-wrapper/app/src/main/assets/www',r/'android-wrapper/app/src/main/assets-runtime/www']:
 p=base/engine
 if p.exists():
  t=p.read_text()
  old="state.lastCategory=selection.category;return write(state);"
  assert old in t, str(p)
  t=t.replace(old,"if(!selection.custom&&!userRequest)state.lastCategory=selection.category;return write(state);")
  p.write_text(t)
 p=base/'index.html'
 if p.exists():
  t=p.read_text()
  for a,b in [('Füzyon türü','Harman türü'),('Füzyon ve ek katmanlar','Harman ve ek katmanlar'),('Füzyon yoğunluğu','Harman yoğunluğu'),('Füzyonun etkisi','Harmanın etkisi'),('Özel füzyon talimatı','Özel harman talimatı'),('Yardımcı Prodüksiyon','Yardımcı düzenleme')]:
   t=t.replace(a,b)
  p.write_text(t)
 p=base/'app.js'
 if p.exists():
  t=p.read_text()
  t=t.replace("fusion:'Fusion',dna:'Music DNA'","fusion:'Harman',dna:'Müzik DNA'")
  t=t.replace("fusionProfile:'Fusion profili'","fusionProfile:'Harman profili'")
  p.write_text(t)
g=r/'android-wrapper/app/build.gradle.kts'
t=g.read_text()
assert '8.5.94' in t
t=t.replace('versionCode = 194','versionCode = 197').replace('versionName = "8.5.94"','versionName = "8.5.97"')
g.write_text(t)
print('Stage358: custom requests no longer change automatic theme rotation; Turkish labels updated.')
