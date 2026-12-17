#!/usr/bin/env python3
import json, pathlib, re, shutil, sys
R=pathlib.Path(sys.argv[1]).resolve()

def replace_once(path, old, new, label):
    p=R/path
    s=p.read_text(encoding='utf-8')
    if old not in s: raise SystemExit('Stage336 patch anchor missing: '+label)
    p.write_text(s.replace(old,new,1),encoding='utf-8')

# Bounded Gemini transport; defaults remain unchanged for existing callers.
replace_once('app.js','async function postGemini(path,prompt){','async function postGemini(path,prompt,options={}){','postGemini signature')
replace_once('app.js'," let lastError=null;\n for(let attempt=0;attempt<2;attempt++){\n  const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),150000);"," const timeoutMs=Number.isFinite(options.timeoutMs)?Math.max(5000,Math.min(150000,options.timeoutMs)):150000;\n const maxAttempts=Number.isInteger(options.maxAttempts)?Math.max(1,Math.min(2,options.maxAttempts)):2;\n let lastError=null;\n for(let attempt=0;attempt<maxAttempts;attempt++){\n  const controller=new AbortController();const timer=setTimeout(()=>controller.abort(),timeoutMs);",'transport timeout')
replace_once('app.js',"if(attempt===0&&transient){await new Promise(resolve=>setTimeout(resolve,1400));continue;}","if(attempt+1<maxAttempts&&transient){await new Promise(resolve=>setTimeout(resolve,1400));continue;}",'transport retry count')
replace_once('app.js',"'İstek 150 saniyede tamamlanmadı. Sunucu yoğun olabilir. Otomatik tekrar yapılmadı; aynı uzun isteği yeniden başlatmadan önce biraz bekleyebilirsin.'","'İstek '+Math.round(timeoutMs/1000)+' saniyede tamamlanmadı. Sunucu yoğun olabilir. Otomatik tekrar yapılmadı; biraz bekleyip yeniden deneyebilirsin.'",'timeout message')

undo = """function renderLyricUndoControl(){
 const host=$('lyricsCoherenceResults');if(!host)return;
 host.querySelector('.lyricmind-undo-edit')?.remove();
 const lastEdit=lyricsEditUndoStack[lyricsEditUndoStack.length-1];if(!lastEdit)return;
 const button=document.createElement('button');button.type='button';button.className='btn secondary small lyricmind-undo-edit';button.textContent='Son düzeltmeyi geri al';
 button.disabled=String($('lyricsResult')?.value??'')!==lastEdit.after;
 button.title=button.disabled?'Metin daha sonra değiştiği için bu geri alma artık güvenli değil.':'';
 button.addEventListener('click',()=>{
  const field=$('lyricsResult'),entry=lyricsEditUndoStack[lyricsEditUndoStack.length-1];if(!field||!entry||String(field.value)!==entry.after)return;
  lyricsEditUndoStack.pop();field.value=entry.before;window.__lyricMindUndoing=true;field.dispatchEvent(new Event('input',{bubbles:true}));window.__lyricMindUndoing=false;
  if(last)last.lyrics=field.value;lyricsCoherenceState.source=field.value;lyricsCoherenceState.stale=true;lyricsCoherenceState.request++;lastAuditedLyricsSnapshot='';lastAuditedContextSnapshot='';
  const note=document.createElement('p');note.className='lyricmind-help lyricmind-stale-status';note.textContent='Son düzeltme geri alındı. Önceki denetim puanları güncel metin için geçerli değil; yeniden denetle.';
  ['lyricsCoherenceResults','geminiIndependentReviewResults','culturalDnaFitResults','musicFitResults','geminiFinalReviewResults'].forEach(id=>{const target=$(id);if(target){target.querySelector('.lyricmind-stale-status')?.remove();target.prepend(note.cloneNode(true));}});
  renderLyricUndoControl();
 });
 host.append(button);
}

"""
replace_once('app.js',"function applyLyricMindReplacement(issue,replacement,sourceText){",undo+"function applyLyricMindReplacement(issue,replacement,sourceText){",'undo control insertion')
replace_once('app.js',"const current=String(field.value??'');const result=engine.replaceAuditedPhrase(current,issue,replacement);if(!result.applied)return false;\n field.value=result.lyrics;window.__lyricMindApplying=true;","const current=String(field.value??'');const result=engine.replaceAuditedPhrase(current,issue,replacement);if(!result.applied)return false;\n lyricsEditUndoStack.push({before:current,after:result.lyrics});if(lyricsEditUndoStack.length>20)lyricsEditUndoStack.shift();\n field.value=result.lyrics;window.__lyricMindApplying=true;",'undo snapshot')
replace_once('app.js',"let lyricsCoherenceState={source:'',report:null,context:null,request:0,suggestion:null};let lastAuditedLyricsSnapshot='';","let lyricsCoherenceState={source:'',report:null,context:null,request:0,suggestion:null};let lyricsEditUndoStack=[];let lastAuditedLyricsSnapshot='';",'undo state')
replace_once('app.js',"host?.prepend(note);return true;\n}","host?.prepend(note);renderLyricUndoControl();return true;\n}",'undo control refresh')
replace_once('app.js',"if(window.__lyricMindApplying)return;","if(window.__lyricMindApplying||window.__lyricMindUndoing)return;",'undo input guard')
replace_once('app.js',"host.append(note);}\n}\n\nasync function runIndependentEditorialScores","host.append(note);}\n renderLyricUndoControl();\n}\n\nasync function runIndependentEditorialScores",'preserve undo control after report render')
# The shared correction editor below already allows up to 600 characters.

helper = """function appendUserControlledLyricCorrection(card,issue,sourceLyrics){
 const replacement=String(issue?.suggested_replacement||'').trim();
 const original=String(issue?.exact_quote||'').trim();
 if(!original)return;
 let activeIssue={...issue};
 let activeSourceText=String(sourceLyrics??$('lyricsResult')?.value??'');
 let suggestionAccepted=false;
 const action=document.createElement('button');action.type='button';action.className='btn secondary small';
 action.textContent=replacement&&replacement!==original?'Motor önerisini uygula':'Kendi kelimeni yaz';
 action.title='İlk dokunuş motor önerisini uygular; sonraki dokunuşta kendi kelime veya cümleni girebilirsin.';
 const openManualEditor=()=>{
  const editor=document.createElement('span');editor.className='lyricmind-inline-editor';
  const input=document.createElement('input');input.type='text';input.maxLength=600;input.value=activeIssue.exact_quote;
  input.setAttribute('aria-label',lyricMindText('Kendi kelimeni veya cümleni yaz','Enter your own word or phrase'));
  const save=document.createElement('button');save.type='button';save.textContent=lyricMindText('Uygula','Apply');
  const cancel=document.createElement('button');cancel.type='button';cancel.className='btn secondary small';cancel.textContent=lyricMindText('İptal','Cancel');
  save.addEventListener('click',()=>{
   const value=input.value.trim();if(!value||value===activeIssue.exact_quote)return;
   const ok=applyLyricMindReplacement(activeIssue,value,activeSourceText);
   if(ok){activeSourceText=String($('lyricsResult')?.value||'');activeIssue={...activeIssue,exact_quote:value,suggested_replacement:''};editor.replaceWith(action);action.textContent='Uygulandı · '+value;action.disabled=true;}
   else{save.textContent=lyricMindText('Konum değişmiş · yeniden denetle','Source changed · review again');}
  });
  cancel.addEventListener('click',()=>editor.replaceWith(action));
  input.addEventListener('keydown',event=>{if(event.key==='Enter'){event.preventDefault();save.click();}if(event.key==='Escape'){event.preventDefault();cancel.click();}});
  editor.append(input,save,cancel);action.replaceWith(editor);input.focus();input.select();
 };
 action.addEventListener('click',()=>{
  if(!suggestionAccepted&&replacement&&replacement!==original){
   const ok=applyLyricMindReplacement(activeIssue,replacement,activeSourceText);
   if(ok){activeSourceText=String($('lyricsResult')?.value||'');activeIssue={...activeIssue,exact_quote:replacement,suggested_replacement:''};suggestionAccepted=true;action.textContent='Öneri uygulandı · kendi kelimeni yaz';action.title='İkinci dokunuşta kendi kelime veya cümleni girebilirsin.';}
   else{action.textContent='Metin değişmiş · yeniden denetle';action.disabled=true;}
   return;
  }
  openManualEditor();
 });
 card.append(action);
}

"""
replace_once('app.js',"function renderSecondaryLyricAudit(host,report,kind){",helper+"function renderSecondaryLyricAudit(host,report,kind){",'shared correction helper')
old="""if(issue.suggested_replacement){const replacement=document.createElement('p');replacement.textContent='Öneri: '+issue.suggested_replacement;card.append(replacement);const apply=document.createElement('button');apply.type='button';apply.className='btn secondary small';apply.textContent='Bu öneriyi uygula';apply.disabled=quoteCount>1&&!safeIssue.anchor_before&&!safeIssue.anchor_after;apply.title=apply.disabled?'Aynı ifade birden fazla yerde geçiyor; güvenli konum doğrulanamadı.':'';if(apply.disabled)apply.textContent='Konum belirsiz · yeniden denetle';apply.addEventListener('click',()=>{const ok=applyLyricMindReplacement(safeIssue,issue.suggested_replacement,$('lyricsResult')?.value||'');apply.textContent=ok?'Uygulandı':'Metin değişmiş; yeniden denetle';apply.disabled=ok;});card.append(apply);}list.append(card);"""
new="""if(issue.suggested_replacement){const replacement=document.createElement('p');replacement.textContent='Motor önerisi: '+issue.suggested_replacement;card.append(replacement);}appendUserControlledLyricCorrection(card,safeIssue,$('lyricsResult')?.value||'');list.append(card);"""
replace_once('app.js',old,new,'secondary report correction UI')
old2="""const replacement=document.createElement('p');replacement.textContent='Önerilen düzeltme: '+issue.suggested_replacement;card.append(replacement);const apply=document.createElement('button');apply.type='button';apply.className='btn secondary small';apply.textContent='Uygula';const line=String(sourceLyrics||'').split(/\\r?\\n/)[Number(issue.line_number)-1]||'';const count=line.split(issue.exact_quote).length-1;const safeIssue={...issue};if(count===1){const at=line.indexOf(issue.exact_quote);safeIssue.anchor_before=safeIssue.anchor_before||line.slice(Math.max(0,at-12),at);safeIssue.anchor_after=safeIssue.anchor_after||line.slice(at+issue.exact_quote.length,at+issue.exact_quote.length+12);}apply.disabled=count!==1&&!safeIssue.anchor_before&&!safeIssue.anchor_after;if(apply.disabled){apply.textContent='Konum belirsiz · yeniden denetle';apply.title='Aynı ifade güvenli biçimde konumlandırılamadı.';}apply.addEventListener('click',()=>{const ok=applyLyricMindReplacement(safeIssue,issue.suggested_replacement,$('lyricsResult')?.value||'');apply.textContent=ok?'Uygulandı':'Metin değişmiş; yeniden denetle';apply.disabled=ok;});card.append(apply);list.append(card);"""
new2="""const replacement=document.createElement('p');replacement.textContent='Motor önerisi: '+issue.suggested_replacement;card.append(replacement);const line=String(sourceLyrics||'').split(/\\r?\\n/)[Number(issue.line_number)-1]||'';const count=line.split(issue.exact_quote).length-1;const safeIssue={...issue};if(count===1){const at=line.indexOf(issue.exact_quote);safeIssue.anchor_before=safeIssue.anchor_before||line.slice(Math.max(0,at-12),at);safeIssue.anchor_after=safeIssue.anchor_after||line.slice(at+issue.exact_quote.length,at+issue.exact_quote.length+12);}appendUserControlledLyricCorrection(card,safeIssue,sourceLyrics);list.append(card);"""
replace_once('app.js',old2,new2,'final Gemini correction UI')
replace_once('app.js',"const response=await postGemini('/api/lyrics-audit',prompt);\n  if(!stillCurrent())return null;\n  const finalReport=L.parseFinalEditorialReview(response.audit||response.text||'',lyrics,ctx);","const response=await postGemini('/api/lyrics-audit',prompt,{timeoutMs:85000,maxAttempts:1});\n  if(!stillCurrent())return null;\n  const finalRaw=String(response?.audit??response?.text??'').trim();\n  if(!finalRaw)throw new Error('Gemini son kontrol aşaması boş yanıt döndürdü. Boş yanıt başarı sayılmadı; yeniden deneyebilirsin.');\n  const finalReport=L.parseFinalEditorialReview(finalRaw,lyrics,ctx);",'bounded final Gemini')
replace_once('app.js',"if(!stillCurrent())return null;\n const consolidated=U.consolidate();","if(!stillCurrent()){if(request===unifiedAuditRequest&&host){host.textContent='Şarkı sözleri veya üretim bağlamı denetim sırasında değişti. Eski istek iptal edildi; güncel metin için denetimi yeniden başlat.';}return null;}\n const consolidated=U.consolidate();",'stale audit status')

# Final Gemini must not see prior scores.
replace_once('lyrics-coherence-engine.js',"if(report)compact[key]={status:report.status||'',score:Number.isFinite(report.overallScore)?report.overallScore:null,scores:report.scores||{},summary:clean(report.summary).slice(0,700),issues:","if(report)compact[key]={status:report.status||'',summary:clean(report.summary).slice(0,700),issues:",'final prompt score isolation')
replace_once('lyrics-coherence-engine.js','FINAL REVIEW RULES:\\n- Re-read every lyric line','FINAL REVIEW RULES:\\n- Specialist scores are deliberately withheld so your own score remains independent and cannot be anchored to earlier ratings.\\n- Re-read every lyric line','final prompt independence note')
replace_once('lyrics-coherence-engine.js',"version:'1.9-stage335-final-gemini-score-control'","version:'1.10-stage336-final-gemini-independent-review'",'lyrics engine version')

# No aggregate/mean score across specialists.
p=R/'score-calibration-engine.js';s=p.read_text(encoding='utf-8')
start=s.index(' function deliveryGate(results=[]){');end=s.index('\n\n root.SongDnaScoreCalibrationEngine=',start)
newgate=""" function deliveryGate(results=[]){
  // Coordination is descriptive only. Specialist-owned scores are never averaged or rewritten.
  const applicable=results.filter(x=>x&&x.status==='assessed'&&Number.isFinite(x.overallScore));
  const below=applicable.filter(x=>x.overallScore<9);
  const distinctScores=new Set(applicable.map(x=>Number(x.overallScore).toFixed(1)));
  const scoreUniformityWarning=applicable.length>=3&&distinctScores.size===1&&Number(applicable[0].overallScore)>=8.8;
  const reviewRecommended=below.length>0||scoreUniformityWarning;
  return {
   status:applicable.length===0?'unscored':reviewRecommended?'review-recommended':'assessed',
   score:null,
   aggregation:'none-independent-specialist-scores-only',
   assessedCount:applicable.length,
   excludedCount:results.filter(x=>!x||x.status!=='assessed'||!Number.isFinite(x.overallScore)).length,
   applicable:applicable.map(x=>({domain:x.domain,score:x.overallScore})),
   below:below.map(x=>x.domain),
   scoreUniformityWarning,
   reviewRecommended,
   advisoryOnly:true,
   rule:'Every specialist score remains independent and visible only with its own domain. No mean, consensus score or cross-engine adjustment is calculated. A review recommendation never blocks generation or delivery.'
  };
 }"""
s=s[:start]+newgate+s[end:]
s=s.replace("version:'1.2-stage335'","version:'1.3-stage336-no-cross-engine-average'",1)
p.write_text(s,encoding='utf-8')

# Score tests and new regressions.
p=R/'tests/test-independent-score-calibration.js';s=p.read_text()
s=s.replace("assert(gate.score===9.1&&gate.aggregation==='arithmetic-mean-of-assessed-independent-specialists','central score must be arithmetic mean');","assert(gate.score===null&&gate.aggregation==='none-independent-specialist-scores-only','coordinator must never calculate a cross-engine mean');\nassert.deepStrictEqual(gate.applicable.map(x=>x.score),[9.1,9.1,9.1],'each engine score must remain visible and unchanged');")
s=s.replace("assert(mixed.score===9&&mixed.assessedCount===2&&mixed.excludedCount===1,'mean must include assessed scores only and exclude insufficient engines');","assert(mixed.score===null&&mixed.assessedCount===2&&mixed.excludedCount===1,'no aggregate score may be calculated; assessed domains remain separately counted');")
p.write_text(s)
p=R/'tests/test-stage335-final-audit.js';s=p.read_text()
s=s.replace("assert.match(prompt,/Bu sözler doğal değil/);","assert.match(prompt,/Bu sözler doğal değil/);\nassert.doesNotMatch(prompt,/5\\.8|6\\.1|8\\.2/,'final Gemini must not see specialist scores');")
s=s.replace("assert.match(app,/renderFinalGeminiEditorialReport/);","assert.match(app,/renderFinalGeminiEditorialReport/);\nassert.match(app,/timeoutMs:85000,maxAttempts:1/,'final Gemini must have a bounded single attempt');\nassert.match(app,/finalRaw=String\\(response\\?\\.audit\\?\\?response\\?\\.text\\?\\?''\\)\\.trim\\(\\)/,'empty final response must be rejected');")
p.write_text(s)
p=R/'tests/test-stage335-score-realism.js';s=p.read_text().replace("assert.match(C.version,/stage335/);","assert.match(C.version,/stage336/);");p.write_text(s)
# Update only legacy release-identity assertions and package-manifest paths.
for p in (R/'tests').glob('*.js'):
 s=p.read_text()
 if 'assert.equal(m.stage,335)' in s or 'assert.equal(manifest.stage,335)' in s or 'assert.equal(pkg.package_stage,335)' in s:
  s=s.replace('BUILD_PACKAGE_MANIFEST_STAGE335.json','BUILD_PACKAGE_MANIFEST_STAGE336.json')
  s=s.replace('assert.equal(m.stage,335)','assert.equal(m.stage,336)').replace('assert.equal(manifest.stage,335)','assert.equal(manifest.stage,336)').replace('assert.equal(pkg.package_stage,335)','assert.equal(pkg.package_stage,336)')
  s=s.replace("'8.5.76'","'8.5.77'").replace('versionCode = 176','versionCode = 177').replace('version_code,176','version_code,177').replace('android_version_code,176','android_version_code,177').replace('versionName = "8\\.5\\.76"','versionName = "8\\.5\\.77"').replace('8\\.5\\.76 · Stage335 · Build 176','8\\.5\\.77 · Stage336 · Build 177').replace('8.5.76','8.5.77')
  p.write_text(s)

(R/'tests/test-stage336-user-controlled-corrections.js').write_text("""const assert=require('node:assert/strict');\nconst fs=require('node:fs');\nconst app=fs.readFileSync('app.js','utf8');\nconst engine=fs.readFileSync('lyrics-coherence-engine.js','utf8');\nassert.match(app,/function appendUserControlledLyricCorrection/);\nassert.match(app,/Motor önerisini uygula/);\nassert.match(app,/Öneri uygulandı · kendi kelimeni yaz/);\nassert.match(app,/Kendi kelimeni veya cümleni yaz/);\nassert.match(app,/function renderLyricUndoControl/);\nassert.match(app,/host\\.append\\(note\\);\\}\\s+renderLyricUndoControl\\(\\);/);\nassert.match(app,/Son düzeltmeyi geri al/);\nassert.match(app,/lyricsEditUndoStack\\.push\\(\\{before:current,after:result\\.lyrics\\}\\)/);\nassert.match(app,/applyLyricMindReplacement\\(activeIssue,value,activeSourceText\\)/);\nassert.match(engine,/function replaceAuditedPhrase/);\nconsole.log('Stage336 user-controlled motor suggestion, manual phrase edit and undo tests passed.');\n""")
(R/'tests/test-stage336-independent-score-ownership.js').write_text("""const assert=require('node:assert/strict');\nrequire('../score-calibration-engine.js');\nconst C=globalThis.SongDnaScoreCalibrationEngine;\nconst a=C.deliveryGate([{domain:'LYRICMIND',status:'assessed',overallScore:5.6},{domain:'Final Gemini',status:'assessed',overallScore:7.4},{domain:'Music Fit',status:'assessed',overallScore:8.1}]);\nassert.equal(a.score,null);\nassert.equal(a.aggregation,'none-independent-specialist-scores-only');\nassert.deepEqual(a.applicable.map(x=>x.score),[5.6,7.4,8.1]);\nassert.equal(a.reviewRecommended,true);\nconsole.log('Stage336 independent score ownership tests passed.');\n""")

# Release metadata.
p=R/'BUILD_MANIFEST.json';m=json.loads(p.read_text());m['version']='8.5.77';m['stage']=336;m['phase_label']='Stage336 independent five-stage editorial audit, bounded final Gemini review, user-controlled phrase edits and undo';a=m.setdefault('android',{});a.update(version_code=177,version_name='8.5.77',target_version_name='8.5.77',configured_version_name='8.5.77');m.setdefault('changes',[]).append('Stage336: bounded final Gemini audit with explicit empty-response failure; specialist scores withheld from final Gemini; no cross-engine averages; motor suggestion followed by user-authored phrase editing; safe undo for accepted lyric corrections.');p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
old=json.loads((R/'BUILD_PACKAGE_MANIFEST_STAGE335.json').read_text());old.update(package_stage=336,application_version='8.5.77',android_version_code=177,base_stage=335,focus='Stage336 five-stage sequential editorial review with independent scores, bounded final Gemini, motor suggestion + user phrase editing, undo and no cross-engine average.')
pr=old.setdefault('preserved',{});pr.update(cross_engine_score_average=False,final_gemini_receives_specialist_scores=False,manual_phrase_editing_after_suggestion=True,undo_for_accepted_lyric_corrections=True,bounded_final_gemini_request=True)
vr=old.setdefault('verification',{});vr.update(node_tests='pending CI',android_debug_apk='pending CI')
er=old.setdefault('editorial_review',{});er['score_calibration']='each engine scores only its own domain; no arithmetic mean or consensus score; final Gemini sees issue evidence but not specialist scores';er['user_control']='first tap applies motor suggestion; next tap allows user-authored word or phrase; undo restores prior lyric text; every edit invalidates all old reports';er['final_gemini']='one bounded request (85 seconds), empty response is failure, own independent score and complete exact line ledger'
(R/'BUILD_PACKAGE_MANIFEST_STAGE336.json').write_text(json.dumps(old,ensure_ascii=False,indent=2)+'\n')
p=R/'android-wrapper/app/build.gradle.kts';s=p.read_text().replace('versionCode = 176','versionCode = 177').replace('versionName = "8.5.76"','versionName = "8.5.77"');p.write_text(s)
p=R/'index.html';s=p.read_text().replace('8.5.76','8.5.77').replace('Stage335','Stage336').replace('Build 176','Build 177');p.write_text(s)
doc="""# Stage336 — Independent Editorial Control and User-Owned Corrections\n\n## Purpose\nStabilize the five-stage editorial audit, restore phrase-level user control across every specialist report, and make score ownership genuinely independent.\n\n## Audit sequence\n1. LYRICMIND — native-language and phrase-level review.\n2. Gemini Independent Review — a fresh, independent whole-song review.\n3. Cultural DNA Fit — runs only when a documented cultural profile applies; otherwise explicitly not applicable and never blocks completion.\n4. Music Fit — review against the selected primary Music DNA, tempo, vocal delivery and section role.\n5. Final Gemini — reviews the full lyrics and prior issue evidence, verifies exact quotations, rejects false positives, adds missed defects and produces its own independent score.\n\n## Final Gemini reliability\n- One final request is bounded to 85 seconds, with no automatic duplicate retry.\n- Empty responses are failures, not successful completion.\n- A final response is complete only when parsing succeeds and the exact physical-line ledger and scoring requirements pass.\n- A changed lyric or context invalidates the in-flight audit; the interface reports that the old run is stale.\n- Final Gemini receives previous issue evidence and summaries but not specialist scores, preventing score anchoring.\n\n## Independent scoring\n- Every specialist retains its own domain rubric and calibrated score.\n- No arithmetic mean, consensus score or cross-engine score adjustment is calculated.\n- Score spread may be displayed descriptively; it never changes any specialist score or blocks generation.\n- A score above 7 still requires strong core naturalness and story dimensions; repeated verified defects, issue density and weak core dimensions cap the result.\n\n## User-owned phrase corrections\n- Every report with a verified repair suggestion exposes the same two-step interaction.\n- First tap applies the motor's exact anchored suggestion.\n- Second tap lets the user enter a custom word, phrase or complete line.\n- Manual input is rebased against the current lyric text and exact line anchor; ambiguous or stale anchors are rejected.\n- Every accepted edit invalidates all previous audit reports and scores.\n- A safe undo restores the immediately previous lyric text; up to 20 correction states are retained during the active session.\n- No correction is automatic and no full-song rewrite is triggered by the audit.\n\n## Preserved writing architecture\n- Stage270 natural-language simplicity and no-forced-rhyme principle.\n- Stage285 high-performing genre recipes.\n- Stage291+ unified human story architecture, Stage315 story memory, Stage319 language/genre adaptation and Stage334 structured causal story arcs.\n- No object blacklist: story-specific imagery remains allowed; originality is measured at the human situation, conflict, motivation, choice and outcome level.\n- Existing Styles + Lyrics output contract, selected language and primary Music DNA remain authoritative.\n\n## Verification limits\nAutomated tests and Android package identity validate software contracts and packaging. They do not prove improved live Gemini lyric quality. Matched live generations by genre, language and brief, followed by editorial review, are still required. Physical-device installation is a separate validation step.\n"""
(R/'docs').mkdir(exist_ok=True);(R/'docs/STAGE336-INDEPENDENT-EDITORIAL-CONTROL.md').write_text(doc)
# Synchronize runtime mirrors and wrapper-level manifests.
dirs=[R/'www',R/'android-wrapper/app/src/main/assets',R/'android-wrapper/app/src/main/assets/www',R/'android-wrapper/app/src/main/assets-runtime/www']
for d in dirs:
 d.mkdir(parents=True,exist_ok=True)
 for name in ['app.js','index.html','lyrics-coherence-engine.js','score-calibration-engine.js','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE336.json']:
  shutil.copy2(R/name,d/name)
for name in ['BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE336.json']:
 shutil.copy2(R/name,R/'android-wrapper'/name)
print('Stage336 applied to',R)
