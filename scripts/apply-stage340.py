from pathlib import Path
import json, re, shutil, sys

root = Path(sys.argv[1]).resolve()

# 1) Add a validated, last-known-good API configuration guard to the existing app.
p = root / 'app.js'
app = p.read_text(encoding='utf-8')
anchor = "$('apiBase').value=localStorage.getItem('songdna_api_base')||'';"
replacement = r'''function isValidMelodyApiBase(value){
 const raw=String(value??'').trim();if(!raw)return false;
 try{const parsed=new URL(raw);return parsed.protocol==='https:'&&!!parsed.hostname&&!parsed.username&&!parsed.password;}catch(_){return false;}
}
function isValidMelodyAppToken(value){
 const raw=String(value??'').trim();return !!raw&&raw.length<=512&&!/\s/.test(raw)&&!/[<>]/.test(raw);
}
function createMelodyApiConfigGuard(storage){
 const baseKey='songdna_api_base',tokenKey='songdna_app_token';
 let trustedBase=String(storage.getItem(baseKey)||'').trim();
 let trustedToken=String(storage.getItem(tokenKey)||'').trim();
 if(trustedBase&&!isValidMelodyApiBase(trustedBase))trustedBase='';
 if(trustedToken&&!isValidMelodyAppToken(trustedToken))trustedToken='';
 if(!trustedBase)storage.removeItem(baseKey);
 if(!trustedToken)storage.removeItem(tokenKey);
 return {
  snapshot(){return {base:trustedBase,token:trustedToken};},
  acceptBase(value){const candidate=String(value??'').trim();if(!candidate){trustedBase='';storage.removeItem(baseKey);return true;}if(!isValidMelodyApiBase(candidate))return false;trustedBase=candidate.replace(/\/+$/,'');storage.setItem(baseKey,trustedBase);return true;},
  acceptToken(value){const candidate=String(value??'').trim();if(!candidate){trustedToken='';storage.removeItem(tokenKey);return true;}if(!isValidMelodyAppToken(candidate))return false;trustedToken=candidate;storage.setItem(tokenKey,trustedToken);return true;}
 };
}
const melodyApiConfigGuard=createMelodyApiConfigGuard(localStorage);
function getProtectedMelodyApiConfig(){
 const baseField=$('apiBase'),tokenField=$('appToken');
 const trusted=melodyApiConfigGuard.snapshot();
 if(baseField){if(String(baseField.value??'').trim()){if(!melodyApiConfigGuard.acceptBase(baseField.value))baseField.value=trusted.base;}else if(trusted.base)baseField.value=trusted.base;}
 if(tokenField){if(String(tokenField.value??'').trim()){if(!melodyApiConfigGuard.acceptToken(tokenField.value))tokenField.value=trusted.token;}else if(trusted.token)tokenField.value=trusted.token;}
 return melodyApiConfigGuard.snapshot();
}
function restoreProtectedMelodyApiConfig(snapshot){
 const trusted=snapshot||melodyApiConfigGuard.snapshot();
 if($('apiBase'))$('apiBase').value=trusted.base;
 if($('appToken'))$('appToken').value=trusted.token;
}
$('apiBase').value=melodyApiConfigGuard.snapshot().base;
$('appToken').value=melodyApiConfigGuard.snapshot().token;'''
if app.count(anchor) != 1:
    raise SystemExit('Stage340 apiBase initialization anchor mismatch')
app = app.replace(anchor, replacement, 1)
old = "$('appToken').value=localStorage.getItem('songdna_app_token')||'';$('appToken').addEventListener('change',()=>localStorage.setItem('songdna_app_token',v('appToken')));\n['apiBase','aiModel'].forEach(id=>$(id).addEventListener('change',()=>{localStorage.setItem('songdna_api_base',v('apiBase').trim());localStorage.setItem('songdna_ai_model',v('aiModel'))}));"
new = "$('apiBase').addEventListener('input',()=>{melodyApiConfigGuard.acceptBase(v('apiBase'));});\n$('apiBase').addEventListener('change',()=>{if(!melodyApiConfigGuard.acceptBase(v('apiBase')))$('apiBase').value=melodyApiConfigGuard.snapshot().base;});\n$('appToken').addEventListener('input',()=>{melodyApiConfigGuard.acceptToken(v('appToken'));});\n$('appToken').addEventListener('change',()=>{if(!melodyApiConfigGuard.acceptToken(v('appToken')))$('appToken').value=melodyApiConfigGuard.snapshot().token;});\n$('aiModel').addEventListener('change',()=>localStorage.setItem('songdna_ai_model',v('aiModel')));"
if app.count(old) != 1:
    raise SystemExit('Stage340 API settings listeners anchor mismatch')
app = app.replace(old, new, 1)
app = app.replace("const base=v('apiBase').trim().replace(/\\/+$/,'');if(!base)return;", "const base=getProtectedMelodyApiConfig().base;if(!base)return;")
app = app.replace("const base=v('apiBase').trim().replace(/\\/+$/,'');if(!base){$('commandStatus')", "const base=getProtectedMelodyApiConfig().base;if(!base){$('commandStatus')")
app = app.replace("const base=v('apiBase').trim().replace(/\\/+$/,'');if(!base){$('aiStatus')", "const base=getProtectedMelodyApiConfig().base;if(!base){$('aiStatus')")
old_post = "const base=v('apiBase').trim().replace(/\\/+$/,'');\n let lastError=null;"
new_post = "const apiConfig=getProtectedMelodyApiConfig();const base=apiConfig.base;\n if(!base)throw new Error('AI sunucu adresi geçerli bir HTTPS adresi değil veya ayarlarda kayıtlı değil.');\n let lastError=null;"
if app.count(old_post) != 1:
    raise SystemExit('Stage340 postGemini base anchor mismatch')
app = app.replace(old_post, new_post, 1)
app = app.replace("'X-App-Token':v('appToken')", "'X-App-Token':apiConfig.token", 1)
old_apply = "const current=String(field.value??'');const result=engine.replaceAuditedPhrase(current,issue,replacement);if(!result.applied)return false;\n field.value=result.lyrics;window.__lyricMindApplying=true;field.dispatchEvent(new Event('input',{bubbles:true}));window.__lyricMindApplying=false;"
new_apply = "const apiConfigSnapshot=getProtectedMelodyApiConfig();const current=String(field.value??'');const result=engine.replaceAuditedPhrase(current,issue,replacement);if(!result.applied)return false;\n field.value=result.lyrics;window.__lyricMindApplying=true;try{field.dispatchEvent(new Event('input',{bubbles:true}));}finally{window.__lyricMindApplying=false;restoreProtectedMelodyApiConfig(apiConfigSnapshot);}"
if app.count(old_apply) != 1:
    raise SystemExit('Stage340 phrase replacement anchor mismatch')
app = app.replace(old_apply, new_apply, 1)
p.write_text(app, encoding='utf-8')

# 2) Sharpen the active prompt composer with everyday Turkish while respecting the prompt budget.
p = root / 'stage288-complete-prompt-synthesis.js'
s = p.read_text(encoding='utf-8')
old_language = "const languageNaturalness=/turkish|türkçe|turkce|^tr$/i.test(language)\n      ? 'TURKISH PHRASE CHECK: Use natural contemporary Turkish; reject invented collocations, broken idioms, dangling phrases and rhyme-driven inversions. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.'\n      : 'PHRASE CHECK: Reject invented collocations, broken idioms and dangling syntax. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.';"
new_language = "const languageNaturalness=/turkish|türkçe|turkce|^tr$/i.test(language)\n      ? 'TURKISH PHRASE CHECK: Use everyday Turkish a fluent speaker would say and sing. Reject invented collocations, broken idioms, dangling phrases, translated/bookish wording and rhyme-driven inversions. Preserve poetic/traditional register when idiomatic. Meaning must be clear; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.'\n      : 'PHRASE CHECK: Reject invented collocations, broken idioms and dangling syntax. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.';"
if s.count(old_language) != 1:
    raise SystemExit('Stage340 language-naturalness anchor missing')
s = s.replace(old_language, new_language, 1)
p.write_text(s, encoding='utf-8')

# 3) Strengthen the existing LYRICMIND Turkish naturalness audit, without adding a new motor.
p = root / 'lyrics-coherence-engine.js'
s = p.read_text(encoding='utf-8')
needle = "SELECTED LANGUAGE PROFILE GUIDANCE: ${root.SongDnaMultilingualQualityEngine?.promptGuidance?.({language:selected})||'Use the selected language’s own grammar, idiom, register, orthography and prosody; lower confidence when uncertain.'}\\nLAYER 1"
repl = "SELECTED LANGUAGE PROFILE GUIDANCE: ${root.SongDnaMultilingualQualityEngine?.promptGuidance?.({language:selected})||'Use the selected language’s own grammar, idiom, register, orthography and prosody; lower confidence when uncertain.'}\\n${/^(turkish|türkçe|turkce|tr)$/i.test(selected)?'TURKISH DAILY-SPEECH CHECK: For contemporary Turkish songs, test whether a fluent person would naturally use this exact word combination in ordinary speech. Inspect verb–noun and adjective–noun collocations, case/possessive suffixes, idioms and natural word order in the complete line and its context. Flag grammatically possible but unnatural, translated, needlessly bookish or rhyme-inverted wording. Prefer an idiomatic everyday alternative when it preserves the narrator and genre. Do not flatten a purposeful metaphor, dialect, traditional diction or expressive Arabesk register; do not force slang or casualness.':'Use the selected language’s natural spoken register where appropriate, while preserving its genre and cultural register.'}\\nLAYER 1"
if s.count(needle) != 1:
    raise SystemExit('Stage340 audit template insertion anchor mismatch')
s = s.replace(needle, repl, 1)
p.write_text(s, encoding='utf-8')

# 4) Improve mobile field semantics without changing the settings contract.
p = root / 'index.html'
h = p.read_text(encoding='utf-8')
h = h.replace('<input id="apiBase" placeholder="https://senin-sunucun.example.com">', '<input id="apiBase" type="url" inputmode="url" autocomplete="url" autocapitalize="off" spellcheck="false" placeholder="https://senin-sunucun.example.com">')
h = h.replace('<input id="appToken" type="password" autocomplete="off" placeholder="Sunucudaki APP_ACCESS_TOKEN ile aynı olmalı">', '<input id="appToken" type="password" autocomplete="off" autocapitalize="off" spellcheck="false" placeholder="Sunucudaki APP_ACCESS_TOKEN ile aynı olmalı">')
if 'type="url" inputmode="url" autocomplete="url"' not in h:
    raise SystemExit('Stage340 API URL input semantics were not applied')
p.write_text(h, encoding='utf-8')

# 5) Synchronize all shipped runtime copies from canonical source.
for rel in ['www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js']:
    d=root/rel;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/'app.js',d)
for rel in ['www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets/www/stage288-complete-prompt-synthesis.js','android-wrapper/app/src/main/assets-runtime/www/stage288-complete-prompt-synthesis.js']:
    d=root/rel;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/'stage288-complete-prompt-synthesis.js',d)
for rel in ['www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js','android-wrapper/app/src/main/assets-runtime/www/lyrics-coherence-engine.js']:
    d=root/rel;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/'lyrics-coherence-engine.js',d)
for rel in ['www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']:
    d=root/rel;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(root/'index.html',d)

# 6) Release identity and package manifests.
gradle=root/'android-wrapper/app/build.gradle.kts'
g=gradle.read_text(encoding='utf-8')
if 'versionCode = 180' not in g or 'versionName = "8.5.80"' not in g:
    raise SystemExit('Stage339 Gradle release identity mismatch')
g=g.replace('versionCode = 180','versionCode = 181').replace('versionName = "8.5.80"','versionName = "8.5.81"')
gradle.write_text(g,encoding='utf-8')
manifest_path=root/'BUILD_MANIFEST.json'
m=json.loads(manifest_path.read_text(encoding='utf-8'))
if m.get('version')!='8.5.80' or m.get('stage')!=339 or m.get('android',{}).get('version_code')!=180:
    raise SystemExit('Stage339 manifest release identity mismatch')
m['version']='8.5.81';m['stage']=340
m['phase_label']='Preserve Stage339 songwriting gains; protect API settings and strengthen natural everyday Turkish'
m['android'].update({'version_code':181,'version_name':'8.5.81','target_version_name':'8.5.81','configured_version_name':'8.5.81'})
m['render_target']='Stage340: preserve Stage339 songwriting and review architecture; add protected API configuration and natural everyday Turkish. Backend unchanged; no Render deployment.'
m.setdefault('changes',[]).append('Stage340: validated last-known-good API base URL and access token; LYRICMIND phrase edits restore protected API settings and all production requests use validated configuration.')
m['changes'].append('Stage340: strengthen contemporary everyday Turkish phrasing in the existing primary-DNA prompt composer and LYRICMIND naturalness audit; preserve traditional and poetic genre registers.')
manifest_path.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
pkg_path=root/'BUILD_PACKAGE_MANIFEST_STAGE339.json'
pkg=json.loads(pkg_path.read_text(encoding='utf-8'))
pkg['package_stage']=340;pkg['application_version']='8.5.81';pkg['android_version_code']=181
pkg['release_change']='Preserves Stage339 gains; adds validated API configuration guard and natural everyday Turkish guidance to the existing songwriting and LYRICMIND review paths.'
pkg['api_config_guard']={'enabled':True,'base_url':'HTTPS URL validation','access_token':'opaque single-line token validation','fallback':'last-known-good local setting','lyricmind_edit_isolation':True}
pkg['natural_language']={'turkish_daily_speech_guidance':True,'existing_engine':'primary Music DNA prompt composer + LYRICMIND','preserve_traditional_register':True,'new_scoring_motor':False}
pkg_path.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
for rel in ['www','android-wrapper','android-wrapper/app/src/main/assets','android-wrapper/app/src/main/assets/www','android-wrapper/app/src/main/assets-runtime/www']:
    d=root/rel;d.mkdir(parents=True,exist_ok=True)
    shutil.copy2(manifest_path,d/'BUILD_MANIFEST.json')
    shutil.copy2(pkg_path,d/'BUILD_PACKAGE_MANIFEST_STAGE339.json')
shutil.copy2(manifest_path,root/'android-wrapper/BUILD_MANIFEST.json')
shutil.copy2(pkg_path,root/'android-wrapper/BUILD_PACKAGE_MANIFEST_STAGE339.json')
for rel in ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']:
    p=root/rel;h=p.read_text(encoding='utf-8')
    h=re.sub(r'(<p\s+id="appReleaseIdentity"[^>]*>).*?(</p>)',r'\g<1>8.5.81 · Stage340 · Build 181\g<2>',h,count=1,flags=re.S)
    p.write_text(h,encoding='utf-8')

# 7) Update inherited release-identity assertions while retaining historical test names.
for test_file in (root / 'tests').glob('test-*.js'):
    value = test_file.read_text(encoding='utf-8')
    value = value.replace('manifest.stage,339', 'manifest.stage,340').replace('m.stage,339', 'm.stage,340')
    value = value.replace('pkg.package_stage,339', 'pkg.package_stage,340')
    value = value.replace('version_code,180', 'version_code,181').replace('android_version_code,180', 'android_version_code,181')
    value = value.replace('versionCode = 180', 'versionCode = 181')
    value = value.replace('versionName = "8\\.5\\.80"', 'versionName = "8\\.5\\.81"')
    value = value.replace('versionName = "8.5.80"', 'versionName = "8.5.81"')
    value = value.replace('8\\.5\\.80 · Stage339', '8\\.5\\.81 · Stage340')
    value = value.replace('8.5.80 · Stage339', '8.5.81 · Stage340')
    value = value.replace("manifest.version,'8.5.80'", "manifest.version,'8.5.81'")
    value = value.replace("m.version,'8.5.80'", "m.version,'8.5.81'")
    value = value.replace("pkg.application_version,'8.5.80'", "pkg.application_version,'8.5.81'")
    test_file.write_text(value, encoding='utf-8')

# Update the inherited Stage339 API test to assert the stronger validated configuration contract.
p = root / 'tests/test-stage339-api-config-isolation.js'
t = p.read_text(encoding='utf-8')
old = " assert.match(app,/\\$\\('appToken'\\)\\.addEventListener\\('change'/);\n assert.match(app,/\\['apiBase','aiModel'\\]\\.forEach\\(id=>\\$\\(id\\)\\.addEventListener\\('change'/);"
new = " assert.match(app,/function createMelodyApiConfigGuard\\(/);\n assert.match(app,/function getProtectedMelodyApiConfig\\(/);\n assert.match(app,/function restoreProtectedMelodyApiConfig\\(/);\n assert.match(app,/melodyApiConfigGuard\\.acceptBase/);\n assert.match(app,/melodyApiConfigGuard\\.acceptToken/);"
if old not in t:
    raise SystemExit('Stage340 inherited API test assertion anchor mismatch')
t = t.replace(old, new, 1)
p.write_text(t, encoding='utf-8')

# Copy the two Stage340 regression suites from the overlay checkout into the package source.
for name in ['test-stage340-api-config-guard.js','test-stage340-natural-turkish-register.js']:
    source=Path(__file__).resolve().parents[1] / 'tests' / name
    destination=root / 'tests' / name
    if source.resolve()!=destination.resolve(): shutil.copy2(source,destination)

# 8) Documentation.
doc='''# MelodiDNA Stage340 — Preserve Stage339, protect API settings, improve everyday Turkish

## Baseline preserved
Stage340 is a narrow continuation of the verified Stage339 / 8.5.80 source and package. It does not replace the lyric engines, story architecture, scoring policy, primary-DNA genre recipes, or Gemini request order.

## API configuration protection
- The API base field is validated as an HTTPS URL; lyric text cannot be accepted as a server address.
- The app access code is validated as a single-line opaque token; whitespace and lyric-like multi-line content are rejected.
- Valid settings are persisted as the last-known-good values. Invalid values are rejected and the trusted value is restored.
- Production requests use the validated configuration object rather than reading raw form fields.
- LYRICMIND phrase replacement snapshots and restores the trusted API settings around the lyric input event.
- API URL and token controls have mobile-appropriate input semantics.

## Natural Turkish improvement
The existing Stage288 primary-DNA prompt composer gives everyday Turkish a clearer role: natural contemporary expressions, familiar collocations and believable spoken phrasing. It avoids invented collocations, broken idioms, translated/bookish wording and rhyme-driven inversions without flattening poetic or traditional register.

The existing LYRICMIND language audit adds a matching spoken-register check. It remains the same engine and independent scoring policy; no new motor or score gate is introduced.

## Validation
Regression coverage checks URL/token validation, last-known-good fallback, request isolation, LYRICMIND edit isolation, Turkish prompt guidance, genre-register preservation and all runtime mirror copies. Live Gemini output and physical-device interaction still require separate confirmation.

## Release
- Stage 340; version 8.5.81; Android versionCode 181.
- Application ID: com.songdna.studio.
- Backend unchanged; no Render deployment.
'''
q=root/'docs/quality-reports/STAGE340-API-CONFIG-AND-NATURAL-TURKISH.md'
q.parent.mkdir(parents=True,exist_ok=True);q.write_text(doc,encoding='utf-8')

print('Stage340 overlay applied to',root)
