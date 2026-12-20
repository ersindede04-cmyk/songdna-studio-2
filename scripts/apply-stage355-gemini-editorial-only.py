from pathlib import Path
import json, shutil, subprocess, sys
r=Path(sys.argv[1]).resolve()
mirrors=[r/'www',r/'android-wrapper/app/src/main/assets',r/'android-wrapper/app/src/main/assets/www',r/'android-wrapper/app/src/main/assets-runtime/www']
def once(s,a,b,label):
 n=s.count(a)
 if n!=1: raise SystemExit(f'{label}: expected one anchor, found {n}')
 return s.replace(a,b,1)

p=r/'app.js';s=p.read_text()
s=once(s,"""button.addEventListener('click',async event=>{
  event.preventDefault();event.stopPropagation();if(button.disabled)return;
  button.disabled=true;button.textContent=lyricMindText('İkinci denetim çalışıyor…','Second review running…');
  const result=await window.SongDnaRunUnifiedCreativeAudit?.();
  if(!result){button.disabled=false;button.textContent=lyricMindText('Yeniden dene','Try again');}
 });""","""button.addEventListener('click',async event=>{
  event.preventDefault();event.stopPropagation();if(button.disabled)return;
  button.disabled=true;button.textContent=lyricMindText('Gemini yeniden inceliyor…','Gemini is reviewing again…');
  const result=await runLyricsCoherenceAudit();
  if(!result){button.disabled=false;button.textContent=lyricMindText('Yeniden dene','Try again');}
 });""",'re-audit action')
s=s.replace("button.title=lyricMindText('Düzeltmelerini bitirdiğinde beş aşamalı editoryal denetimi yeniden çalıştır.','Run the five-stage editorial audit after you finish editing.');","button.title=lyricMindText('Düzeltmelerini bitirdiğinde Gemini editoryal değerlendirmesini yeniden çalıştır.','Run the Gemini editorial review again after you finish editing.')")
for a,b in [
("'Düzeltme uygulandı. Önceki puanlar ve denetimler artık eski metne ait; kalan önerileri inceleyebilirsin. Güncel puan için denetimi yeniden başlat.'","'Düzeltme uygulandı. Önceki Gemini değerlendirmesi artık eski metne ait; güncel değerlendirme için Gemini denetimini yeniden başlat.'"),
("'Edit applied. Previous scores and reviews refer to the old text; inspect any remaining suggestions, then rerun the audit for current scores.'","'Edit applied. The previous Gemini review refers to the old text; rerun the Gemini review for an updated assessment.'"),
("'Düzeltme uygulandı. Diğer ifadeleri düzenleyebilirsin; işin bitince ikinci denetimi başlat.'","'Düzeltme uygulandı. Diğer ifadeleri düzenleyebilirsin; işin bitince Gemini değerlendirmesini yeniden başlat.'"),
("'Correction applied. Continue editing other phrases, then start the second review when ready.'","'Correction applied. Continue editing other phrases, then rerun the Gemini review when ready.'")]:
 s=s.replace(a,b)
s=s.replace("['lyricsCoherenceResults','geminiIndependentReviewResults','culturalDnaFitResults','musicFitResults','geminiFinalReviewResults'].forEach(id=>","['lyricsCoherenceResults'].forEach(id=>")
a=s.index('async function runIndependentEditorialScores(');b=s.index('async function runLyricsCoherenceAudit(options={})',a);s=s[:a]+s[b:]
s=once(s,"$('runLyricsCoherenceAudit')?.addEventListener('click',()=>runLyricsCoherenceAudit());window.SongDnaRunLyricsCoherenceAudit=runLyricsCoherenceAudit;","$('runGeminiEditorialReview')?.addEventListener('click',()=>runLyricsCoherenceAudit());window.SongDnaRunLyricsCoherenceAudit=runLyricsCoherenceAudit;",'single Gemini review binding')
a=s.index('let independentReviewRequest=0,culturalReviewRequest=0;');b=s.index("['dna','musicDnaMode'",a);s=s[:a]+s[b:]
p.write_text(s)

# Keep selected folk-form guidance, but remove lexical phrase candidates from the Gemini prompt.
selector=r/'tools/lyric-language-libraries/selector.js';z=selector.read_text()
helper='''function buildSelectedFormGuidance({musicDNA="",tradition="",requestText=""}={}) {
 if (detectGenre(musicDNA, requestText) !== "folk") return "";
 const form=detectFolkForm(tradition,musicDNA,requestText);
 if (!form || !FOLK_FORM_GUIDANCE[form]) return "";
 return [FOLK_FORM_GUIDANCE[form],"Bölge, müzik formu ve ozan/deyiş geleneği ayrı boyutlardır. Seçilen formdan yöre veya ağız çıkarımı yapma; yöre belirtilmemişse ağız/şive uydurma."].join("\\n");
}
'''
anchor='if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket };'
z=once(z,anchor,helper+'if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket, buildSelectedFormGuidance };','selector export')
selector.write_text(z)
builder=r/'scripts/build-stage293-lexical-runtime.py';q=builder.read_text()
q=once(q,'if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket };','if (typeof module !== "undefined" && module.exports) module.exports = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket, buildSelectedFormGuidance };','runtime module export')
q=once(q,'root.MelodyDNALexicalLibraries = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, retrieveLexicalPacket };','root.MelodyDNALexicalLibraries = { RAW_LIBRARIES, LIBRARIES, detectGenre, detectThemes, detectFolkProfile, detectFolkForm, retrieveLexicalPacket, buildSelectedFormGuidance };','runtime browser export')
builder.write_text(q)
subprocess.run([sys.executable,str(builder),str(r)],check=True)

prompt=r/'stage288-complete-prompt-synthesis.js';q=prompt.read_text()
a=q.index('  function buildStage293LexicalGuidance(c) {');b=q.index('  function buildStage306EvidenceLedGuidance',a)
q=q[:a]+'''  function buildStage351SelectedFormGuidance(c) {
    const library=root.MelodyDNALexicalLibraries;
    if(!library||typeof library.buildSelectedFormGuidance!=="function")return "";
    const requestText=[c.userStoryRequest,c.theme,c.songTheme,c.creativeTopic,c.storyEvent,c.notes].filter(v=>typeof v==="string"&&v.trim()).join(" ");
    const tradition=[c.tradition,c.selectedTradition,c.subgenre_or_scene,c.subgenre,c.selectedForm,c.musicForm].filter(v=>typeof v==="string"&&v.trim()).join(" ");
    return library.buildSelectedFormGuidance({musicDNA:c.primaryMusicDna||c.musicDNA||c.dna||c.style||"",tradition,requestText});
  }

'''+q[b:]
q=once(q,'    const lens=historicalRecipe||buildStage292GenreAwareQualityGuidance(c);\n','    const lens=historicalRecipe||buildStage292GenreAwareQualityGuidance(c);\n    const formGuidance=buildStage351SelectedFormGuidance(c);\n','selected form')
q=once(q,'    if(languageGenre) sections.splice(4,0,languageGenre);\n','    if(languageGenre) sections.splice(4,0,languageGenre);\n    if(formGuidance) sections.splice(5,0,\'SELECTED TRADITIONAL FORM GUIDANCE: \'+formGuidance);\n','form guidance')
q=once(q,'  root.buildStage319LanguageGenreGuidance = buildStage319LanguageGenreGuidance;\n','  root.buildStage319LanguageGenreGuidance = buildStage319LanguageGenreGuidance;\n  root.buildStage351SelectedFormGuidance = buildStage351SelectedFormGuidance;\n','form export')
q=once(q,"""    includedSources: ['Stage307 ordered user brief', 'one primary Music DNA writing preset', 'language and meaning', 'human originality', 'semantic motif control', 'song form and prosody']""","""    includedSources: ['Stage307 ordered user brief', 'one primary Music DNA writing preset', 'language and meaning', 'human originality', 'semantic motif control', 'selected traditional form guidance', 'song form and prosody']""",'prompt manifest')
q=once(q,'    const lexical=buildStage293LexicalGuidance(c);\n','', 'lexical packet call')
q=once(q,"    if(lexical) sections.splice(3,0,'LANGUAGE-SPECIFIC VOCABULARY SUPPORT: '+lexical);\n",'','lexical prompt injection')
q=once(q,'  root.buildStage293LexicalGuidance = buildStage293LexicalGuidance;\n','','lexical global')
prompt.write_text(q)

engine=r/'lyrics-coherence-engine.js';e=engine.read_text()
e=once(e,"  root.SongDnaUnifiedCreativeIntelligence?.publish?.(result.domain,result,{source:meta.domain||'LYRICMIND',confidence:issues.length?0.9:0.75,evidence:issues.map(x=>x.exact_quote).filter(Boolean)});\n",'','stop sharing editorial scores')
engine.write_text(e)

# Remove specialist editorial engines from shipped web/Android runtimes; retain source files for regression history.
for name in ['cultural-dna-fit-engine.js','music-fit-engine.js','stage254-story-quality-engine.js']:
 for d in mirrors:
  f=d/name
  if f.exists(): f.unlink()

# Simplify the visible panel to one Gemini editorial review.
old='<div class="suno-audit lyricmind-audit" id="lyricsCoherenceAudit" aria-live="polite"><strong>MelodiDNA LYRICMIND · Beş Aşamalı Editoryal Denetim</strong><p>Tek tuşla tüm motorlar sırayla çalışır. Her motor kendi puanını bağımsız verir; bulgularını paylaşır. Gemini en son tüm raporları karşılaştırır ve düzeltme önerilerini sunar. Hiçbir söz sen onaylamadan değişmez.</p><button class="btn primary" id="runUnifiedCreativeAudit" type="button">LYRICMIND · Tüm Motorlarla Denetimi Başlat</button><div id="unifiedCreativeAuditResults" class="lyricmind-audit-results" aria-live="polite"></div><div id="lyricsCoherenceResults" class="lyricmind-audit-results" aria-live="polite"></div><div id="geminiIndependentReviewResults" class="lyricmind-audit-results" aria-live="polite"></div><div id="culturalDnaFitResults" class="lyricmind-audit-results" aria-live="polite"></div><div id="musicFitResults" class="lyricmind-audit-results" aria-live="polite"></div><div id="geminiFinalReviewResults" class="lyricmind-audit-results" aria-live="polite"></div></div>'
new='<div class="suno-audit lyricmind-audit" id="lyricsCoherenceAudit" aria-live="polite"><strong>MelodiDNA · Gemini Editoryal Değerlendirmesi</strong><p>Şarkı sözlerini tek bir Gemini editoryal değerlendirmesi inceler. Dil doğallığı, anlam, hikâye bütünlüğü, kafiye, söylenebilirlik ve seçilen müzik kimliği birlikte değerlendirilir. Düzeltme önerileri sen onaylamadan uygulanmaz.</p><button class="btn primary" id="runGeminiEditorialReview" type="button">Gemini ile Editoryal Değerlendirme</button><div id="lyricsCoherenceResults" class="lyricmind-audit-results" aria-live="polite"></div></div>'
htmls=[r/'index.html']+[d/'index.html' for d in mirrors]
for f in htmls:
 h=f.read_text()
 h=once(h,old,new,'Gemini-only audit UI')
 for tag in ['<script src="cultural-dna-fit-engine.js" defer></script>','<script src="music-fit-engine.js" defer></script>','<script src="stage254-story-quality-engine.js" defer></script>']:
  h=once(h,tag,'','remove specialist script')
 oldhelp='Seçtiğin geleneğin söz varlığı Gemini’ye anlamı ve kullanım bağlamıyla aktarılır. Gemini bu ifadeleri yalnızca hikâyeye doğal biçimde uyuyorsa kullanır; genel Türk Halk Müziği seçimi özel profilleri otomatik etkinleştirmez.'
 newhelp='Seçtiğin müzik formunun söyleyiş özellikleri Gemini’ye aktarılır. Otomatik kelime ve söz öbeği adayları kullanılmaz; doğal anlatım önceliklidir.'
 h=h.replace(oldhelp,newhelp,1)
 f.write_text(h)

for d in mirrors:
 shutil.copy2(p,d/'app.js');shutil.copy2(prompt,d/'stage288-complete-prompt-synthesis.js');shutil.copy2(engine,d/'lyrics-coherence-engine.js');shutil.copy2(r/'stage293-lyric-language-libraries.js',d/'stage293-lyric-language-libraries.js')

# Update the inherited Stage354 UI regression to Stage355 release identity.
t=r/'tests/test-stage354-ui-simplification.js';u=t.read_text()
u=u.replace('Runtime mirrors stay synchronized and release identity is Stage354','Runtime mirrors stay synchronized and Stage354 UI remains in Stage355 package')
u=u.replace(r'8\.5\.93 · Stage354 · Build 193',r'8\.5\.94 · Stage355 · Build 194')
u=u.replace('versionCode = 193','versionCode = 194').replace(r'versionName = "8\.5\.93"',r'versionName = "8\.5\.94"')
u=u.replace("assert.equal(manifest.stage,354);assert.equal(manifest.version,'8.5.93');assert.equal(manifest.android.version_code,193);","assert.equal(manifest.stage,355);assert.equal(manifest.version,'8.5.94');assert.equal(manifest.android.version_code,194);")
t.write_text(u)

g=r/'android-wrapper/app/build.gradle.kts';v=g.read_text()
v=once(v,'versionCode = 193','versionCode = 194','version code')
v=once(v,'versionName = "8.5.93"','versionName = "8.5.94"','version name');g.write_text(v)
for f in [r/'index.html']+[d/'index.html' for d in mirrors]:
 h=f.read_text();h=once(h,'8.5.93 · Stage354 · Build 193','8.5.94 · Stage355 · Build 194','release label');f.write_text(h)

manifests=[x for x in r.rglob('BUILD_MANIFEST.json') if not any(n in x.parts for n in ['build','.gradle','node_modules','checkpoints'])]
if len(manifests)<5: raise SystemExit('Build manifest mirrors missing')
for f in manifests:
 m=json.loads(f.read_text())
 if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(354,'8.5.93',193): raise SystemExit('Unexpected base build manifest '+str(f))
 m['stage']=355;m['version']='8.5.94';m['phase_label']='Stage355: one Gemini editorial reviewer; remove independent editorial chain and lexical candidate injection'
 m.setdefault('android',{}).update(version_code=194,version_name='8.5.94',target_version_name='8.5.94',configured_version_name='8.5.94')
 m.setdefault('changes',[]).append('Stage355: one manual Gemini LYRICMIND review; no independent story/Cultural DNA Fit/Music Fit scores or final multi-report review; no lexical phrase candidates in lyric-generation prompt; selected folk-form guidance only; technical checks and user-approved replacements retained.')
 m['stage355_gemini_editorial_only']={'single_gemini_editorial_review':True,'independent_story_scoring':False,'cultural_dna_fit_scoring':False,'music_fit_scoring':False,'multi_engine_sequential_triggers':False,'final_multi_report_adjudication':False,'lexical_candidate_packet_in_generation_prompt':False,'single_gemini_request_per_manual_review':True,'automatic_post_generation_review':False,'automatic_lyric_rewrite':False,'explicit_user_approval_for_replacements':True,'production_coordinator_shared_context_preserved':True,'backend_api_contract_changed':False}
 f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
pkgf=r/'BUILD_PACKAGE_MANIFEST_STAGE354.json';pkg=json.loads(pkgf.read_text())
if (pkg.get('package_stage'),pkg.get('application_version'),pkg.get('android_version_code'))!=(354,'8.5.93',193): raise SystemExit('Unexpected Stage354 package manifest')
pkg['package_stage']=355;pkg['application_version']='8.5.94';pkg['android_version_code']=194;pkg['release_change']='One Gemini editorial review; independent editorial chain and lexical phrase candidate injection removed.'
pkg['stage355_gemini_editorial_only']={'single_gemini_editorial_review':True,'independent_editorial_engines_removed_from_runtime':True,'lexical_candidate_packet_removed_from_generation_prompt':True,'automatic_post_generation_review':False,'automatic_lyric_rewrite':False,'explicit_user_approval_for_replacements':True,'production_coordinator_shared_context_preserved':True,'backend_api_contract_changed':False,'live_gemini_quality_matrix_completed':False,'physical_device_acceptance_completed':False}
newpkg=r/'BUILD_PACKAGE_MANIFEST_STAGE355.json';newpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n')
for d in [r,*mirrors,r/'android-wrapper']:
 if (r/'BUILD_MANIFEST.json').resolve()!=(d/'BUILD_MANIFEST.json').resolve():shutil.copy2(r/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json')
 if newpkg.resolve()!=(d/newpkg.name).resolve():shutil.copy2(newpkg,d/newpkg.name)
print('PASS Stage355 Gemini-only editorial patch: 8.5.94 / 194')
