import json, pathlib, shutil, sys
root, overlay = map(pathlib.Path, sys.argv[1:])
script = overlay / 'stage294-lyricmind-selected-rewrite.js'
test = overlay / 'tests/test-stage294-lyricmind-selected-rewrite.js'
if not script.is_file() or not test.is_file(): raise SystemExit('Missing Stage294 overlay or regression test.')
for rel in ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']:
    p=root/rel; html=p.read_text()
    tag='<script src="stage293-lyric-language-libraries.js" defer></script>'
    new='<script src="stage294-lyricmind-selected-rewrite.js" defer></script>'
    if html.count(tag)!=1: raise SystemExit('Stage293 script anchor mismatch: '+rel)
    if new in html: raise SystemExit('Stage294 script already present: '+rel)
    p.write_text(html.replace(tag,tag+'\n'+new,1))
for rel in ['stage294-lyricmind-selected-rewrite.js','www/stage294-lyricmind-selected-rewrite.js','android-wrapper/app/src/main/assets/stage294-lyricmind-selected-rewrite.js','android-wrapper/app/src/main/assets/www/stage294-lyricmind-selected-rewrite.js','android-wrapper/app/src/main/assets-runtime/www/stage294-lyricmind-selected-rewrite.js']:
    dst=root/rel; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(script,dst)
dst=root/'tests/test-stage294-lyricmind-selected-rewrite.js'; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(test,dst)
gradle=root/'android-wrapper/app/build.gradle.kts'; g=gradle.read_text()
if g.count('versionCode = 135')!=1 or g.count('versionName = "8.5.35"')!=1: raise SystemExit('Stage293 Android version identity mismatch.')
gradle.write_text(g.replace('versionCode = 135','versionCode = 136',1).replace('versionName = "8.5.35"','versionName = "8.5.36"',1))
manifest=root/'BUILD_MANIFEST.json'; data=json.loads(manifest.read_text())
data.update({'version':'8.5.36','stage':294})
data.setdefault('android',{}).update({'application_id':'com.songdna.studio','version_code':136,'version_name':'8.5.36','configured_version_name':'8.5.36','target_version_name':'8.5.36','build_ready':False,'version_code_status':'CONFIGURED_NOT_YET_CI_VERIFIED'})
data.setdefault('changes',[]).append('Stage294: user-selected LYRICMIND passage rewrite with Gemini preview and explicit accept/reject; no automatic edits and no new API endpoint.')
manifest.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
for rel in ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']:
    p=root/rel; html=p.read_text().replace('8.5.35','8.5.36').replace('Stage293','Stage294').replace('Build 135','Build 136'); p.write_text(html)
legacy=root/'tests/test-stage285-best-genre-approaches.js'; t=legacy.read_text()
t=t.replace(r'versionCode\s*=\s*135',r'versionCode\s*=\s*136').replace(r'versionName\s*=\s*"8\.5\.35"',r'versionName\s*=\s*"8\.5\.36"').replace(r'8\.5\.35',r'8\.5\.36').replace("Stage293","Stage294").replace("Build 135","Build 136"); legacy.write_text(t)
print('PASS: Stage294 selected-rewrite overlay applied; Android identity configured as 8.5.36 / 136.')