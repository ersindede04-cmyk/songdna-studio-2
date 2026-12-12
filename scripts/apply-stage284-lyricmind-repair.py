#!/usr/bin/env python3
from pathlib import Path
import sys
root=Path(sys.argv[1]).resolve()
replacement=(root/'patches/stage284-lyricmind-function.js.txt').read_text()
app=root/'app.js'; source=app.read_text()
start=source.index('async function runLyricsCoherenceAudit(options={}){')
end=source.index("$('runLyricsCoherenceAudit')?.addEventListener",start)
source=source[:start]+replacement+source[end:]
needle=""" const field=$('naturalCommand'),count=$('userStoryRequestCount'),mode=$('userStoryRequestMode'),help=$('userStoryRequestHelp');
 if(!field)return;"""
insert=""" const field=$('naturalCommand'),count=$('userStoryRequestCount'),mode=$('userStoryRequestMode'),help=$('userStoryRequestHelp');
 if(!field)return;
 $('clearNaturalCommand')?.addEventListener('click',()=>{field.value='';field.dispatchEvent(new Event('input',{bubbles:true}));field.focus();refresh();});"""
assert needle in source
app.write_text(source.replace(needle,insert,1))
html=root/'index.html'; page=html.read_text()
textarea='''    <textarea id="naturalCommand" rows="4" maxlength="1200" enterkeyhint="done" placeholder="Örn. Yağmurlu bir şehir gecesinde yıllar sonra karşılaşan iki kişinin geçmişle yüzleşip yeniden başlayan hikâyesini anlatan duygusal bir şarkı istiyorum."></textarea>'''
assert textarea in page
page=page.replace(textarea,textarea+'\n    <div class="actions"><button class="btn secondary" id="clearNaturalCommand" type="button">Temizle</button></div>',1)
page=page.replace('8.5.27','8.5.28').replace('Stage283','Stage284').replace('Build 127','Build 128')
html.write_text(page)
g=root/'android-wrapper/app/build.gradle.kts'; gradle=g.read_text().replace('versionCode = 127','versionCode = 128').replace('versionName = "8.5.27"','versionName = "8.5.28"');g.write_text(gradle)
for f in ['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']:(root/f).write_text(source)
for f in ['www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']:(root/f).write_text(page)
