#!/usr/bin/env python3
import json,pathlib,sys,hashlib
R=pathlib.Path(sys.argv[1]).resolve()
AUDIT=[R/'lyrics-coherence-engine.js',R/'www/lyrics-coherence-engine.js',R/'android-wrapper/app/src/main/assets/lyrics-coherence-engine.js',R/'android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js']
MULTI=[R/'multilingual-quality-engine.js',R/'www/multilingual-quality-engine.js',R/'android-wrapper/app/src/main/assets/multilingual-quality-engine.js',R/'android-wrapper/app/src/main/assets/www/multilingual-quality-engine.js']
INDEX=[R/'index.html',R/'www/index.html',R/'android-wrapper/app/src/main/assets/index.html',R/'android-wrapper/app/src/main/assets/www/index.html',R/'android-wrapper/app/src/main/assets-runtime/www/index.html']
MANIFESTS=[R/'BUILD_MANIFEST.json',R/'www/BUILD_MANIFEST.json',R/'android-wrapper/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json']
OLD="- When the selected lyric language is Turkish, inspect natural collocation and meaning in context, not grammar alone: flag only phrases whose verb–noun pairing, case suffix, possessive construction, idiom or word order sounds genuinely unnatural to a fluent speaker. Distinguish intentional poetic imagery from unclear or translated phrasing; do not penalize dialect, metaphor or unusual wording merely for being unusual."
NEW="- For EVERY selected lyric language, inspect natural collocation and meaning in context, not grammar alone. Apply that language’s own morphology, agreement, word order, idioms, collocations, register, spelling and prosody; do not transplant Turkish-specific suffix/word-order tests or English-specific stress/rhyme tests to another language. Distinguish intentional poetic imagery, dialect, register and artistic ambiguity from genuinely unnatural or unclear phrasing. If the selected language profile is unresolved or a correction cannot be justified confidently, lower confidence and do not invent a replacement."
OLD_RESOLVE=""" const norm=s=>String(s||'').trim().toLocaleLowerCase('und');
 function resolve(language){const n=norm(language);return PROFILES.find(p=>norm(p.name)===n)||PROFILES.find(p=>norm(p.name).includes(n)||n.includes(norm(p.name)))||null;}
 function analyze(context={}){const language=context.languageLabel||context.language||context.selectedLanguage||'';const p=resolve(language);if(!p)return {status:'unresolved-language',language:String(language||''),confidence:0,allowLexicalAdlib:false,notes:['Language profile could not be resolved; preserve user text and avoid invented language-specific claims.']};
  const notes=[p.guidance];"""
NEW_RESOLVE=""" const norm=s=>String(s||'').normalize('NFKC').trim().toLocaleLowerCase('und').replace(/[’']/g,'').replace(/\\s+/g,' ');
 const ALIASES=Object.freeze({'Türkçe':'Turkish','Turco':'Turkish','Turc':'Turkish','Türkisch':'Turkish','Турецкий':'Turkish','İngilizce':'English','Inglés':'English','Anglais':'English','Englisch':'English','Inglês':'English','İspanyolca':'Spanish','Español':'Spanish','Espagnol':'Spanish','Spanisch':'Spanish','Espanhol':'Spanish','Fransızca':'French','Français':'French','Francés':'French','Französisch':'French','Almanca':'German','Deutsch':'German','Allemand':'German','Alemán':'German','İtalyanca':'Italian','Italiano':'Italian','Italien':'Italian','Rusça':'Russian','Русский':'Russian','Russe':'Russian','Arapça':'Modern Standard Arabic','العربية الفصحى':'Modern Standard Arabic','Hintçe':'Hindi','हिन्दी':'Hindi','Çince':'Mandarin Chinese','中文':'Mandarin Chinese','Japonca':'Japanese','日本語':'Japanese','Korece':'Korean','한국어':'Korean','Farsça':'Persian (Farsi)','فارسی':'Persian (Farsi)','Bengalce':'Bengali','বাংলা':'Bengali','Yunanca':'Greek','Ελληνικά':'Greek','Endonezce':'Indonesian','Bahasa Indonesia':'Indonesian','Vietnamca':'Vietnamese','Tiếng Việt':'Vietnamese','Tayca':'Thai','ไทย':'Thai','Svahili':'Swahili (Kiswahili)','Kiswahili':'Swahili (Kiswahili)','Kürtçe Kurmanci':'Kurdish Kurmanji','Kürtçe Sorani':'Kurdish Sorani'});
 function resolve(language){const n=norm(language);if(!n)return null;const alias=Object.entries(ALIASES).find(([key])=>norm(key)===n)?.[1];const canonical=ALIASES[language]||alias||language;const target=norm(canonical);return PROFILES.find(p=>norm(p.name)===target)||PROFILES.find(p=>norm(p.name).includes(target)||target.includes(norm(p.name)))||null;}
 function analyze(context={}){const candidates=[context.language,context.languageLabel,context.selectedLanguage].filter(x=>String(x||'').trim());let p=null,language='';for(const candidate of candidates){p=resolve(candidate);if(p){language=candidate;break;}}if(!p)return {status:'unresolved-language',language:String(candidates[0]||''),confidence:0,allowLexicalAdlib:false,notes:['Language profile could not be resolved; preserve user text and avoid invented language-specific claims.']};
  const notes=[p.guidance];"""
def patch_audit(p):
 s=p.read_text(encoding='utf-8')
 old_call="$"+"{languageAuditLayer(c.languageLabel||c.language)}"
 new_call="$"+"{languageAuditLayer(c.language||c.languageLabel)}"
 s=s.replace(old_call,new_call,1)
 layer_profile="$"+"{root.SongDnaMultilingualQualityEngine?.promptGuidance?.({language:selected})||'Use the selected language’s own grammar, idiom, register, orthography and prosody; lower confidence when uncertain.'}"
 profile="$"+"{root.SongDnaMultilingualQualityEngine?.promptGuidance?.({language:c.language||c.languageLabel})||'Use the selected language’s own grammar, idiom, register, orthography and prosody; lower confidence when uncertain.'}"
 old_profile="Supported profiles (28 total: Turkish + 27 other profiles): "+"$"+"{LANGUAGE_PROFILES.join('; ')}.\\nLAYER 1"
 new_profile="Supported profiles (28 total): "+"$"+"{LANGUAGE_PROFILES.join('; ')}.\\nSELECTED LANGUAGE PROFILE GUIDANCE: "+layer_profile+"\\nLAYER 1"
 s=s.replace(old_profile,new_profile,1)
 if OLD in s:s=s.replace(OLD,NEW,1)
 elif NEW not in s:raise SystemExit('Turkish-only audit rule missing: '+str(p))
 s=s.replace("Selected song language: "+"$"+"{c.languageLabel||c.language||'preserve the original language'}","Selected song language: "+"$"+"{c.language||c.languageLabel||'preserve the original language'}",1)
 s=s.replace("Selected language: "+"$"+"{c.languageLabel||c.language||'preserve original language'}","Selected language: "+"$"+"{c.language||c.languageLabel||'preserve original language'}",1)
 phrase="Selected song language: "+"$"+"{c.language||c.languageLabel||'preserve the original language'}\\nSelected Music DNA:"
 s=s.replace(phrase,phrase.replace("\\nSelected Music DNA:","\\n"+profile+"\\nSelected Music DNA:"),1)
 phrase2="Selected language: "+"$"+"{c.language||c.languageLabel||'preserve original language'}\\nMusic DNA / genre:"
 s=s.replace(phrase2,phrase2.replace("\\nMusic DNA / genre:","\\n"+profile+"\\nMusic DNA / genre:"),1)
 p.write_text(s,encoding='utf-8')
def patch_multi(p):
 s=p.read_text(encoding='utf-8')
 if OLD_RESOLVE in s:s=s.replace(OLD_RESOLVE,NEW_RESOLVE,1)
 elif 'const ALIASES=Object.freeze' not in s:raise SystemExit('Language resolver pattern missing: '+str(p))
 s=s.replace("return {status:'profile-guidance-available',language:p.name,script:p.script,alignmentUnit:p.alignmentUnit,validationLevel:p.validationLevel,confidence:0.55,allowLexicalAdlib:false,notes};","return {status:'profile-guidance-available',language:p.name,script:p.script,alignmentUnit:p.alignmentUnit,validationLevel:p.validationLevel,confidence:0.55,nativeReviewRequired:p.validationLevel!=='strong-rule-guidance-native-review-for-poetry',allowLexicalAdlib:false,notes};",1)
 tick=chr(96)
 old="function promptGuidance(context={}){const a=analyze(context);return "+tick+"MULTILINGUAL PROSODY GUARD ("+"$"+"{a.language||'unresolved'}"+"): "+"$"+"{a.notes.join(' ')}"+" Treat this as a checklist, not proof of native quality. Do not invent slang, dialect or idioms. Preserve the user's original lines unless an explicitly approved correction is requested."+tick+";}"
 new="function promptGuidance(context={}){const a=analyze(context);return 'MULTILINGUAL PROSODY GUARD / EDITORIAL ('+(a.language||'unresolved')+'; script='+(a.script||'unresolved')+'; alignment='+(a.alignmentUnit||'unresolved')+'): '+a.notes.join(' ')+' Treat this as language-specific guidance, not proof of native quality. Native-speaker review is required for claims of idiomatic naturalness, dialect authenticity and final singability when the profile says so. Do not invent slang, dialect or idioms. Preserve the user original lines unless an explicitly approved correction is requested.';}"
 s=s.replace(old,new,1).replace("version:'1.0-stage229'","version:'1.1-stage304'",1)
 p.write_text(s,encoding='utf-8')
def main():
 for p in AUDIT:
  if not p.is_file():raise SystemExit('Missing audit mirror '+str(p))
  patch_audit(p)
 for p in MULTI:
  if not p.is_file():raise SystemExit('Missing multilingual mirror '+str(p))
  patch_multi(p)
 for group,name in [(AUDIT,'audit'),(MULTI,'multilingual')]:
  if len({hashlib.sha256(p.read_bytes()).hexdigest() for p in group})!=1:raise SystemExit('Runtime mirrors diverged: '+name)
 for p in INDEX:
  s=p.read_text(encoding='utf-8')
  for a,b in [('8.5.46','8.5.47'),('Stage303','Stage304'),('Build 146','Build 147')]:s=s.replace(a,b)
  p.write_text(s,encoding='utf-8')
 gp=R/'android-wrapper/app/build.gradle.kts';g=gp.read_text(encoding='utf-8')
 if 'versionCode = 146' not in g or 'versionName = "8.5.46"' not in g:raise SystemExit('Stage303 Gradle identity missing')
 gp.write_text(g.replace('versionCode = 146','versionCode = 147',1).replace('versionName = "8.5.46"','versionName = "8.5.47"',1),encoding='utf-8')
 m=json.loads(MANIFESTS[0].read_text(encoding='utf-8'))
 if m.get('stage')!=303 or m.get('version')!='8.5.46' or m.get('android',{}).get('version_code')!=146:raise SystemExit('Stage303 manifest identity missing')
 m['stage']=304;m['version']='8.5.47';m['phase_label']='Universal multilingual editorial quality and language-aware audit'
 m['android'].update({'version_code':147,'version_name':'8.5.47','target_version_name':'8.5.47','configured_version_name':'8.5.47'})
 m['render_target']='Stage304 updates client-side multilingual editorial guidance and audit prompts only. No backend, API, Render service, environment, secret or deployment setting is changed.'
 m.setdefault('changes',[]).append('Stage304: make LYRICMIND apply the selected language profile rather than a Turkish-only naturalness rule; resolve canonical language IDs before localized labels and include language-specific prosody guidance in audits and user-selected corrections.')
 m['stage304_multilingual_editorial']={'profile_count':28,'audit_language_rule':'language-specific; no Turkish-only universal checks','native_review_claims':'not asserted without native-speaker validation','score_policy':'advisory; independent dimensions unchanged','generation_api_calls_added':0,'story_engine_changed':False}
 for p in MANIFESTS:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 package={'package_stage':304,'application_version':'8.5.47','android_version_code':147,'application_id':'com.songdna.studio','source_base':{'stage':303,'workflow_run_id':49408152431,'artifact_id':16815919076,'source_zip_sha256':'1ce6e3a5f5275ee39f8b2e2f3341851db633338c99507d601110bf70df8935ed'},'multilingual_editorial':{'profiles':28,'canonical_language_preferred_over_localized_label':True,'language_specific_audit_guidance':True,'turkish_only_audit_rule_removed':True,'native_speaker_claims':'not asserted without native review'},'preserved':{'stage303_story_diversity':True,'independent_scoring_dimensions':True,'advisory_scores_only':True,'low_score_delivery_gate':False,'automatic_full_song_rewrite':False,'user_selected_section_editing':True,'additional_gemini_calls':0,'render_changed':False,'render_deployed':False},'android':{'gradle':'8.9','sdk':35,'java':17}}
 (R/'BUILD_PACKAGE_MANIFEST_STAGE304.json').write_text(json.dumps(package,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('PASS Stage304 multilingual editorial overlay; 28-language profile routing and runtime mirrors synchronized.')
if __name__=='__main__':main()
