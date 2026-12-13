import json, pathlib, shutil, sys
root, overlay = map(pathlib.Path, sys.argv[1:])


def patch_once(path, old, new, label):
    text = path.read_text(encoding='utf-8')
    count = text.count(old)
    if count == 1:
        path.write_text(text.replace(old, new, 1), encoding='utf-8')
        return
    if count == 0 and new in text:
        return
    raise SystemExit(f'{label}: expected one source anchor or an already-applied patch; found {count}')

coordinator = root / 'smart-production-coordinator.js'
patches = [
("  const c={...context};\n  const originalAdlibPhraseIds", "  const c={...context};\n  const manual=context.stage295ManualOverrides||{};\n  const originalAdlibPhraseIds", 'read explicit manual override flags'),
("const preset={...(c.productionProfile?.preset||{}),userOverrides:[]};\n  if(c.productionProfile)c.productionProfile={...c.productionProfile,preset,bpmOverridden:false};", "const preset={...(c.productionProfile?.preset||{}),userOverrides:[...(c.productionProfile?.preset?.userOverrides||[])]};\n  const manualBpm=!!(c.bpmOverridden||c.productionProfile?.bpmOverridden);\n  if(c.productionProfile)c.productionProfile={...c.productionProfile,preset,bpmOverridden:manualBpm};", 'preserve preset mixer and manual BPM'),
("const balancedVariant=globalThis.SongDnaProductionPresetEngine?.resolveVariant?.(preset,'balanced');", "const selectedVariant=manual.productionVariant?(preset.variant?.id||'balanced'):'balanced';\n  const balancedVariant=globalThis.SongDnaProductionPresetEngine?.resolveVariant?.(preset,selectedVariant);", 'respect selected production variant'),
("if(balancedVariant?.bpmRange?.length===2){c.bpm=Math.round((balancedVariant.bpmRange[0]+balancedVariant.bpmRange[1])/2);if(c.productionProfile){c.productionProfile.suggestedBpm=c.bpm;c.productionProfile.tempoFeel='automatic balanced profile tempo';}}\n  c.bpmOverridden=false;\n  c.fusion='none';\n  c.fusionProfile={active:false,layers:[],promptText:'No secondary genre selected in Easy Production.'};\n  c.technique=null;\n  c.mainVoice='automatic, genre-appropriate lead';\n  c.back='automatic, genre-appropriate support';\n  c.adlib='automatic, genre- and section-aware';\n  c.adlibSource='automatic';c.adlibCustom='';c.personalAdlibs='';\n  c.adlibPhraseIds=[];c.adlibJargonIds=[];c.adlibCultureSources=[];c.regionalVocalMode='Otomatik / seçme';\n  c.pureTraditionalProduction=false;\n  c.vocalDelivery='Auto / türüne göre';c.vocalTexture='Doğal / dengeli';\n  c.adlibPlacement='section-aware';c.adlibArrangementMode='Akıllı / bölüm odaklı';\n  c.threeLayerProduction={layers:[],sharedPrompt:'',mode:'easy-primary-only'};\n  c.threeLayerProductionPrompt='';\n  c.threeLayerCompatibility={level:'compatible',label:'UYUMLU',notes:[],alternatives:[],canProceed:true,advisoryOnly:true};\n  c.threeLayerOutputRoutingAudit=null;c.sectionLayerPlacement=null;",
 "if(!manualBpm&&balancedVariant?.bpmRange?.length===2){c.bpm=Math.round((balancedVariant.bpmRange[0]+balancedVariant.bpmRange[1])/2);if(c.productionProfile){c.productionProfile.suggestedBpm=c.bpm;c.productionProfile.tempoFeel='automatic balanced profile tempo';}}\n  c.bpmOverridden=manualBpm;\n  // Smart mode owns the automatic baseline. Only controls changed by the user become overlays.\n  c.fusion=manual.fusion?(c.fusion??'none'):'none';\n  c.fusionProfile=manual.fusionProfile?(c.fusionProfile||{active:false,layers:[],promptText:'No secondary genre selected.'}):{active:false,layers:[],promptText:'No secondary genre selected in Smart Production.'};\n  c.technique=manual.technique?(c.technique??null):null;\n  c.mainVoice=manual.mainVoice?(c.mainVoice||'automatic, genre-appropriate lead'):'automatic, genre-appropriate lead';\n  c.back=manual.back?(c.back||'automatic, genre-appropriate support'):'automatic, genre-appropriate support';\n  c.adlib=manual.adlib?(c.adlib||'automatic, genre- and section-aware'):'automatic, genre- and section-aware';\n  c.adlibSource=manual.adlibSource?(c.adlibSource||'automatic'):'automatic';\n  c.adlibCustom=manual.adlibCustom?(c.adlibCustom||''):'';\n  c.personalAdlibs=manual.personalAdlibs?(c.personalAdlibs||''):'';\n  c.adlibPhraseIds=manual.adlibPhraseIds&&Array.isArray(c.adlibPhraseIds)?c.adlibPhraseIds:[];\n  c.adlibJargonIds=manual.adlibJargonIds&&Array.isArray(c.adlibJargonIds)?c.adlibJargonIds:[];\n  c.adlibCultureSources=manual.adlibCultureSources&&Array.isArray(c.adlibCultureSources)?c.adlibCultureSources:[];\n  c.regionalVocalMode=manual.regionalVocalMode?(c.regionalVocalMode||'Otomatik / seçme'):'Otomatik / seçme';\n  c.pureTraditionalProduction=!!(manual.pureTraditionalProduction&&c.pureTraditionalProduction);\n  c.vocalDelivery=manual.vocalDelivery?(c.vocalDelivery||'Auto / türüne göre'):'Auto / türüne göre';\n  c.vocalTexture=manual.vocalTexture?(c.vocalTexture||'Doğal / dengeli'):'profile-led';\n  c.adlibPlacement=manual.adlibPlacement?(c.adlibPlacement||'Kıta sonları ve boşluklar'):'section-aware';\n  c.adlibArrangementMode=manual.adlibArrangementMode?(c.adlibArrangementMode||'Akıllı / bölüm odaklı'):'Akıllı / bölüm odaklı';\n  c.threeLayerProduction=manual.threeLayerProduction?(c.threeLayerProduction||{layers:[],sharedPrompt:'',mode:'easy-primary-only'}):{layers:[],sharedPrompt:'',mode:'easy-primary-only'};\n  c.threeLayerProductionPrompt=manual.threeLayerProduction?(c.threeLayerProductionPrompt||''):'';\n  c.threeLayerCompatibility=manual.threeLayerProduction?(c.threeLayerCompatibility||{level:'compatible',label:'UYUMLU',notes:[],alternatives:[],canProceed:true,advisoryOnly:true}):{level:'compatible',label:'UYUMLU',notes:[],alternatives:[],canProceed:true,advisoryOnly:true};\n  c.threeLayerOutputRoutingAudit=manual.threeLayerProduction?(c.threeLayerOutputRoutingAudit??null):null;\n  c.sectionLayerPlacement=manual.threeLayerProduction?(c.sectionLayerPlacement??null):null;", 'keep only explicit manual choices as overlays'),
("if(elementEngine){c.productionElementProfile=elementEngine.build({profile:c.globalProfile||{},dna:c.dna,style:c.style,layers:[]});c.productionElementCompatibility=elementEngine.analyze(c.productionElementProfile);}", "if(elementEngine){c.productionElementProfile=elementEngine.build({profile:c.globalProfile||{},dna:c.dna,style:c.style,layers:manual.threeLayerProduction?(c.threeLayerProduction?.layers||[]):[]});c.productionElementCompatibility=elementEngine.analyze(c.productionElementProfile);}", 'preserve selected three-layer elements'),
("const emotion=globalThis.SongDnaEmotionEngine?.build('auto',2,c.creativeMood||'')||c.emotionProfile||{};\n  const atmosphere=globalThis.SongDnaAtmosphereEngine?.build(atmosphereChoice,emotion,'',preset.family||'')||c.atmosphereProfile||{};\n  const energy=globalThis.SongDnaEnergyEngine?.apply(preset,energyIndex,false)||c.energyProfile||{};", "const emotion=manual.emotion&&c.emotionProfile?c.emotionProfile:globalThis.SongDnaEmotionEngine?.build('auto',2,c.creativeMood||'')||c.emotionProfile||{};\n  const atmosphere=manual.atmosphere&&c.atmosphereProfile?c.atmosphereProfile:globalThis.SongDnaAtmosphereEngine?.build(atmosphereChoice,emotion,'',preset.family||'')||c.atmosphereProfile||{};\n  const energy=manual.energy&&c.energyProfile?c.energyProfile:globalThis.SongDnaEnergyEngine?.apply(preset,energyIndex,false)||c.energyProfile||{};", 'preserve explicit mood energy and atmosphere'),
("const section=globalThis.SongDnaSectionArrangementEngine?.build({\n   family:preset.family||'modern',emotion,energy,atmosphere,\n   mode:'adaptive',adlibMode:'Akıllı / bölüm odaklı',\n   vocal:c.mainVoice||'',backingVocal:c.back||'',dnaName:c.dna||''\n  })||c.sectionArrangementProfile||{};", "const section=manual.sectionArrangement&&c.sectionArrangementProfile?c.sectionArrangementProfile:globalThis.SongDnaSectionArrangementEngine?.build({\n   family:preset.family||'modern',emotion,energy,atmosphere,\n   mode:'adaptive',adlibMode:c.adlibArrangementMode||'Akıllı / bölüm odaklı',\n   vocal:c.mainVoice||'',backingVocal:c.back||'',dnaName:c.dna||''\n  })||{};", 'preserve selected section arrangement'),
("preset:{...(c.productionProfile?.preset||preset),userOverrides:[]},dnaName:c.dna,bpm:c.bpm,bpmManual:false,\n   energy,emotion,atmosphere,\n   vocal:{lead:c.mainVoice||'genre-appropriate lead vocal',delivery:'automatic, genre-appropriate',texture:'profile-led'},\n   fusion:c.fusionProfile||{},adlib:{mode:'automatic, genre- and section-aware'},\n   identity:{musicDna:c.dna,style:c.style,profileId:preset.profileId||null,globalProfile:c.globalProfile?.name||c.globalProfile?.id||'',technique:c.technique?.name||'',identityTraits:preset.identityTraits||[]},\n   sectionArrangement:section,vocalIdentity,manualOverrides:[]", "preset:{...(c.productionProfile?.preset||preset),userOverrides:[...(c.productionProfile?.preset?.userOverrides||[])]},dnaName:c.dna,bpm:c.bpm,bpmManual:manualBpm,\n   energy,emotion,atmosphere,\n   vocal:{lead:c.mainVoice||'genre-appropriate lead vocal',delivery:c.vocalDelivery||'automatic, genre-appropriate',texture:c.vocalTexture||'profile-led'},\n   fusion:c.fusionProfile||{},adlib:{mode:c.adlibArrangementMode||'automatic, genre- and section-aware'},\n   identity:{musicDna:c.dna,style:c.style,profileId:preset.profileId||null,globalProfile:c.globalProfile?.name||c.globalProfile?.id||'',technique:c.technique?.name||'',identityTraits:preset.identityTraits||[]},\n   sectionArrangement:section,vocalIdentity,manualOverrides:c.productionProfile?.preset?.userOverrides||[]", 'rebuild integrated production from selected overrides'),
("promptText:finalPromptText,manualSelectionsAuthoritative:false,resolvedContext:{...c,unifiedCreativeContext:unified?.sharedContext||null,unifiedEngineInventory:unified?.engineInventory||[]}", "promptText:finalPromptText,manualSelectionsAuthoritative:true,manualOverridesRetained:true,resolvedContext:{...c,unifiedCreativeContext:unified?.sharedContext||null,unifiedEngineInventory:unified?.engineInventory||[]}", 'mark manual selections authoritative')
]
for old,new,label in patches:
    patch_once(coordinator,old,new,label)

app = root / 'app.js'
patch_once(app,
 " advanced.addEventListener('toggle',()=>{if(advanced.open&&mode.value!=='advanced'){mode.value='advanced';updateMode();}});",
 " // Opening the settings accordion is a visibility action, not a production-mode change.\n // Smart Production remains active until the user explicitly selects Advanced Production.",
 'decouple accordion visibility from production mode')
patch_once(app,
 "  const coordinated=coordinator.build(current,selectedMode);",
 "  current.stage295ManualOverrides=globalThis.SongDnaProductionManualState?.snapshot?.()||{};\n  const coordinated=coordinator.build(current,selectedMode);",
 'pass explicit manual override flags to coordinator')
patch_once(app,
 "document.getElementById('dna')?.addEventListener('change',refresh);",
 "document.getElementById('dna')?.addEventListener('change',()=>{globalThis.SongDnaProductionManualState?.onMusicDnaChange?.();refresh();});",
 'switch independent Traditional and Modern production settings')
patch_once(app,
 "'Kolay Üretim varsayılandır: yalnızca ana müzik kimliğini seç. MelodiDNA motorlarını ortak bir profilde birleştirerek Gemini için LYRICS ve STYLES hazırlar.';",
 "'Kolay Üretim varsayılandır: ana Music DNA ile seçtiğin vokal, prodüksiyon tekniği ve füzyon katmanları birlikte çalışır. Manuel değişiklikler Akıllı Üretim’i kapatmaz; yalnızca kendi alanlarını etkiler. Gelişmiş Üretim ayrı ve bilinçli bir mod seçimidir.';",
 'clarify Smart Production manual overlay behavior')

button_markup = ('\n<div class="actions production-default-actions" role="group" aria-label="Music DNA default settings">'
 '<button class="btn secondary small" id="restoreTraditionalProductionDefaults" type="button">Geleneksel varsayılanlarına dön</button>'
 '<button class="btn secondary small" id="restoreModernProductionDefaults" type="button">Modern varsayılanlarına dön</button>'
 '</div><div class="sub" id="productionDefaultsStatus" aria-live="polite">Varsayılanları geri yüklemek için önce ilgili kategoriye ait bir ana Music DNA seç.</div>')
html_paths = ['index.html','www/index.html','android-wrapper/app/src/main/assets/index.html','android-wrapper/app/src/main/assets/www/index.html','android-wrapper/app/src/main/assets-runtime/www/index.html']
old_help = 'Kolay Üretim varsayılandır: yalnızca ana müzik kimliğini seç; MelodiDNA motorlarını ortak bir profilde birleştirerek Gemini için LYRICS ve STYLES hazırlar. Gelişmiş Üretim\'de mevcut manuel kontroller ve harmanlama laboratuvarı kullanılır.'
new_help = 'Kolay Üretim varsayılandır: ana Music DNA ile seçtiğin vokal, prodüksiyon tekniği ve füzyon katmanları birlikte çalışır. Manuel değişiklikler Akıllı Üretim’i kapatmaz; yalnızca kendi alanlarını etkiler. Gelişmiş Üretim ayrı ve bilinçli bir mod seçimidir.'
for rel in html_paths:
    p = root / rel
    html = p.read_text(encoding='utf-8')
    if 'restoreTraditionalProductionDefaults' not in html:
        start = html.find('<div class="music-domain-switches"')
        if start < 0: raise SystemExit('Music domain controls missing: '+rel)
        end = html.find('</div></div>', start)
        if end < 0: raise SystemExit('Music domain field boundary missing: '+rel)
        end += len('</div></div>')
        html = html[:end] + button_markup + html[end:]
    if old_help in html: html=html.replace(old_help,new_help,1)
    elif new_help not in html: raise SystemExit('Smart Production help text anchor missing: '+rel)
    stage294 = '<script src="stage294-lyricmind-selected-rewrite.js" defer></script>'
    stage295 = '<script src="stage295-production-state.js" defer></script>'
    if stage295 not in html:
        if html.count(stage294) != 1: raise SystemExit('Stage294 script anchor mismatch: '+rel)
        html = html.replace(stage294, stage294+'\n'+stage295, 1)
    p.write_text(html, encoding='utf-8')

source_map = {
 'app.js': ['app.js','www/app.js','android-wrapper/app/src/main/assets/app.js','android-wrapper/app/src/main/assets/www/app.js','android-wrapper/app/src/main/assets-runtime/www/app.js'],
 'index.html': html_paths,
 'smart-production-coordinator.js': ['smart-production-coordinator.js','www/smart-production-coordinator.js','android-wrapper/app/src/main/assets/smart-production-coordinator.js','android-wrapper/app/src/main/assets/www/smart-production-coordinator.js'],
}
for source, destinations in source_map.items():
    src = root / source
    for rel in destinations:
        dst = root / rel
        if dst.resolve() != src.resolve():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)

runtime = overlay / 'stage295-production-state.js'
test = overlay / 'tests/test-stage295-production-state.js'
if not runtime.is_file() or not test.is_file(): raise SystemExit('Missing Stage295 runtime controller or regression test.')
for rel in ['stage295-production-state.js','www/stage295-production-state.js','android-wrapper/app/src/main/assets/stage295-production-state.js','android-wrapper/app/src/main/assets/www/stage295-production-state.js','android-wrapper/app/src/main/assets-runtime/www/stage295-production-state.js']:
    dst=root/rel; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(runtime,dst)
dst=root/'tests/test-stage295-production-state.js'; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(test,dst)

gradle=root/'android-wrapper/app/build.gradle.kts'; g=gradle.read_text()
if 'versionCode = 136' in g and 'versionName = "8.5.36"' in g:
    if g.count('versionCode = 136')!=1 or g.count('versionName = "8.5.36"')!=1: raise SystemExit('Stage294 Android version identity is ambiguous.')
    g=g.replace('versionCode = 136','versionCode = 137',1).replace('versionName = "8.5.36"','versionName = "8.5.37"',1)
elif not ('versionCode = 137' in g and 'versionName = "8.5.37"' in g): raise SystemExit('Stage294 Android version identity mismatch.')
gradle.write_text(g)
manifest=root/'BUILD_MANIFEST.json'; data=json.loads(manifest.read_text())
data.update({'version':'8.5.37','stage':295})
data.setdefault('android',{}).update({'application_id':'com.songdna.studio','version_code':137,'version_name':'8.5.37','configured_version_name':'8.5.37','target_version_name':'8.5.37','build_ready':False,'version_code_status':'CONFIGURED_NOT_YET_CI_VERIFIED'})
data.setdefault('changes',[]).append('Stage295: Smart Production keeps the automatic baseline while applying only explicit vocal, technique, fusion and three-layer overrides; opening settings no longer disables Smart Production; separate Traditional and Modern profile-scoped restore-default actions.')
manifest.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
for rel in html_paths:
    p=root/rel; html=p.read_text(encoding='utf-8').replace('8.5.36','8.5.37').replace('Stage294','Stage295').replace('Build 136','Build 137'); p.write_text(html,encoding='utf-8')

coordinator_test=root/'tests/test-stage219-smart-production-coordinator.js'
patch_once(coordinator_test,
 "bpmOverridden:true};",
 "bpmOverridden:true,stage295ManualOverrides:{fusion:true,fusionProfile:true,adlibPhraseIds:true,adlibJargonIds:true}};",
 'update Stage219 manual overlay test input')
patch_once(coordinator_test,
 "assert.equal(result.resolvedContext.fusionProfile.active,false);",
 "assert.equal(result.resolvedContext.fusionProfile.active,true);",
 'update Stage219 fusion preservation assertion')
patch_once(coordinator_test,
 "assert.deepEqual(result.resolvedContext.adlibPhraseIds,[]);",
 "assert.deepEqual(result.resolvedContext.adlibPhraseIds,['manual-phrase']);",
 'update Stage219 ad-lib phrase preservation assertion')
patch_once(coordinator_test,
 "assert.deepEqual(result.resolvedContext.adlibJargonIds,[]);",
 "assert.deepEqual(result.resolvedContext.adlibJargonIds,['manual-jargon']);",
 'update Stage219 ad-lib jargon preservation assertion')
patch_once(coordinator_test,
 "assert.deepEqual(result.resolvedContext.productionProfile.preset.userOverrides,[]);",
 "assert.deepEqual(result.resolvedContext.productionProfile.preset.userOverrides,['bass']);",
 'update Stage219 preset override preservation assertion')
patch_once(coordinator_test,
 "assert.equal(result.resolvedContext.bpm,138);",
 "assert.equal(result.resolvedContext.bpm,140);",
 'update Stage219 manual BPM preservation assertion')
patch_once(coordinator_test,
 "assert.equal(result.mode,'easy');",
 "assert.equal(result.mode,'easy');\n assert.equal(result.manualSelectionsAuthoritative,true);",
 'assert manual selections remain authoritative in Smart Production')
legacy=root/'tests/test-stage285-best-genre-approaches.js'; t=legacy.read_text()
t=t.replace(r'versionCode\s*=\s*136',r'versionCode\s*=\s*137').replace(r'versionName\s*=\s*"8\.5\.36"',r'versionName\s*=\s*"8.5.37"').replace(r'8\.5\.36',r'8.5.37').replace('Stage294','Stage295').replace('Build 136','Build 137'); legacy.write_text(t)
print('PASS: Stage295 production-state overlay applied; automatic Smart Production and explicit manual overlays are independent; Android identity configured as 8.5.37 / 137.')
