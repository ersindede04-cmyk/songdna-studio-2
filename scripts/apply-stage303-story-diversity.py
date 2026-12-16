#!/usr/bin/env python3
import json,pathlib,shutil,sys,re,hashlib
R=pathlib.Path(sys.argv[1]).resolve()
ENGINE='stage302-human-story-engine.js'
DIRS=[R,R/'www',R/'android-wrapper/app/src/main/assets',R/'android-wrapper/app/src/main/assets/www',R/'android-wrapper/app/src/main/assets-runtime/www']
MANIFESTS=[R/'BUILD_MANIFEST.json',R/'www/BUILD_MANIFEST.json',R/'android-wrapper/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json']

APP_FILES=[d/'app.js' for d in DIRS]
AUDIT_FILES=[R/'lyrics-coherence-engine.js',R/'www/lyrics-coherence-engine.js',R/'android-wrapper/app/src/main/assets/lyrics-coherence-engine.js',R/'android-wrapper/app/src/main/assets/www/lyrics-coherence-engine.js']
def apply_quality_policy():
 anti_start="if(automaticStoryMode&&globalThis.SongDnaStoryDiversityEngine?.hasBlockedDefaultMotif(rawText)){"
 anti_end="const repaired=await postGemini('/api/lyrics',antiClicheRetry);rawText=(repaired.lyrics||repaired.text||'').trim();lyricsCheck=validateGeminiLyricsOutput(rawText,currentContext);}"
 gate_fn="""function buildEditorialGateReport(lyricReport,expertSet){
 const reports={lyricMind:lyricReport,...(expertSet?.results||{})};
 const domains=[
  {domain:'LYRICMIND',status:Number.isFinite(lyricReport?.overallScore)?'assessed':'insufficient',overallScore:lyricReport?.overallScore},
  ...Object.entries(expertSet?.results||{}).map(([key,r])=>({domain:key,status:r?.status==='assessed'&&Number.isFinite(r.overallScore)?'assessed':'insufficient',overallScore:r?.overallScore}))
 ];
 const calibration=globalThis.SongDnaScoreCalibrationEngine;
 const gate=calibration?.deliveryGate?.(domains)||{status:domains.some(x=>x.status==='assessed'&&x.overallScore<9)?'review-recommended':'unscored',score:null,applicable:domains.filter(x=>x.status==='assessed'),below:domains.filter(x=>x.status==='assessed'&&x.overallScore<9).map(x=>x.domain),advisoryOnly:true,reviewRecommended:domains.some(x=>x.status==='assessed'&&x.overallScore<9)};
 const issues=[];
 for(const [domain,report] of Object.entries(reports)){
  for(const issue of report?.issues||[]){
   const line=Number(issue.line_number),quote=String(issue.exact_quote||issue.original_quote||issue.original_line||'').trim();
   if(!Number.isInteger(line)||line<1||!quote||issue.confidence==='low')continue;
   issues.push({domain,line_number:line,exact_quote:quote,confidence:issue.confidence||issue.severity||'medium',severity:issue.severity||issue.confidence||'medium',category:issue.category||issue.type||domain,reason:(domain+': '+String(issue.reason||issue.description||'Verified specialist finding')).slice(0,600)});
  }
 }
 const unique=[...new Map(issues.map(x=>[x.line_number+'|'+x.exact_quote,x])).values()];
 const highIssue=unique.some(x=>x.severity==='high'&&x.confidence!=='low');
 const requiredDomains=expertSet?.requiredDomains||['independentReview','musicFit'];
 const missingRequiredDomains=requiredDomains.filter(key=>!reports[key]||reports[key].status!=='assessed'||!Number.isFinite(reports[key].overallScore));
 const reviewCompleteness=missingRequiredDomains.length===0;
 const reviewRecommended=!!gate.reviewRecommended||highIssue||!reviewCompleteness;
 return {gate:{...gate,reviewCompleteness,missingRequiredDomains,highConfidenceCriticalIssue:highIssue,reviewRecommended,advisoryOnly:true,generationOrDeliveryGate:false,scoreAveraging:false},reports,issues:unique};
}
let stage254StoryQualityRequest=0;"""
 for p in APP_FILES:
  if not p.is_file(): raise SystemExit('Missing app.js runtime mirror: '+str(p))
  t=p.read_text(encoding='utf-8')
  if anti_start in t:
   i=t.index(anti_start)
   j=t.find(anti_end,i)
   if j<0: raise SystemExit('Cannot locate complete legacy motif retry block: '+str(p))
   t=t[:i]+t[j+len(anti_end):]
  elif 'antiClicheRetry' in t or 'hasBlockedDefaultMotif(rawText)' in t:
   raise SystemExit('Partial legacy motif retry remains: '+str(p))
  pattern=r"function buildEditorialGateReport\(lyricReport,expertSet\)\{.*?\n\}\nlet stage254StoryQualityRequest=0;"
  t,n=re.subn(pattern,gate_fn,t,count=1,flags=re.S)
  if n!=1: raise SystemExit('Could not replace legacy editorial gate function: '+str(p))
  old_ui="if(!report.issues?.length&&!(Number.isFinite(report.overallScore)&&report.overallScore<9.0)){const ok=document.createElement('p');ok.className='lyricmind-all-clear';ok.textContent=lyricMindText('✓ Doğrulanabilir bir sorun bulunmadı. Sözler denetimden geçti.','✓ No verifiable issue found. The lyrics passed this review.');host.append(ok);}else if(!report.issues?.length){const warn=document.createElement('p');warn.className='lyricmind-help';warn.textContent=lyricMindText('Genel puan 9/10 altında; ancak belirli bir kelime veya ifade güvenle işaretlenemedi. Sözleri gözden geçirip yeniden kontrol edebilirsin.','Overall score is below 9/10, but no specific phrase could be flagged with confidence. Review the lyrics and run the check again.');host.append(warn);}else{const note=document.createElement('p');note.className='lyricmind-help';note.textContent=lyricMindText('İşaretli kelimeye dokunup kendi ifadenizi yazın. Mavi öneriyi beğenirseniz mavi kelimeye dokunmanız yeterli. Ardından yeniden kontrol edin.','Tap a flagged phrase to enter your own wording. To accept a blue suggestion, tap it. Then run the review again.');host.append(note);}"
  new_ui="if(!report.issues?.length){const note=document.createElement('p');note.className='lyricmind-help';note.textContent=lyricMindText('Puanlar tavsiye niteliğindedir; doğrulanabilir bir satır sorunu bulunmadı. Üretim ve teslimat etkilenmez.','Scores are advisory; no concrete line-level issue was verified. Generation and delivery are unaffected.');host.append(note);}else{const note=document.createElement('p');note.className='lyricmind-help';note.textContent=lyricMindText('İşaretli kelimeye dokunup kendi ifadenizi yazın. Mavi öneriyi beğenirseniz mavi kelimeye dokunmanız yeterli. Ardından yeniden kontrol edin.','Tap a flagged phrase to enter your own wording. To accept a blue suggestion, tap it. Then run the review again.');host.append(note);}"
  if old_ui not in t: raise SystemExit('Legacy score-pass UI text missing: '+str(p))
  t=t.replace(old_ui,new_ui,1)
  old_tr="Şarkı sözlerini Gemini ile bağlam, hikâye ve seçilen Music DNA açısından denetle. Puan 9/10 altındaysa doğrulanmış sorunlu satırlar en fazla iki tur otomatik düzeltilip yeniden denetlenir."
  old_en="Review language, naturalness, meaning, rhyme and selected music identity. Below 9/10, verified target lines receive up to two bounded repair passes and a fresh audit."
  new_tr="Şarkı sözlerini Gemini ile bağlam, hikâye ve seçilen Music DNA açısından denetle. Puanlar tavsiye niteliğindedir; doğrulanmış sorunlar için düzeltme kararını sen verirsin."
  new_en="Review language, naturalness, meaning, rhyme and selected music identity. Scores are advisory; you decide whether to apply a correction to a verified issue."
  if old_tr not in t or old_en not in t: raise SystemExit('Legacy 9/10 auto-repair description missing: '+str(p))
  t=t.replace(old_tr,new_tr,1).replace(old_en,new_en,1)
  if 'antiClicheRetry' in t or 'hasBlockedDefaultMotif(rawText)' in t or 'lyricMindRequired' in t or 'delivery-eligible' in t:
   raise SystemExit('Contradictory active policy phrase remains in '+str(p))
  p.write_text(t,encoding='utf-8')
 old_a="- Score honestly from 0 to 10. A score below 9.0 triggers up to two bounded automatic repair passes for verified target lines, with a fresh audit after each pass. A result is delivery-eligible only at 9.0 or above and with no verified high-severity issue. If no safe target exists or validation fails, preserve the original lyrics. A high overall score must not hide a critical issue. Do not inflate scores. If there are no concrete issues, use an empty issues array and score the actual quality fairly."
 new_a="- Score honestly from 0 to 10. Scores are advisory and never block initial generation or delivery. Do not trigger automatic repair passes or rewrite the full song. Return honest independent scores and concrete verified issues with optional line-level suggestions; the user decides whether to apply them. Preserve the original lyrics unless the user chooses a correction. A high overall score must not hide a critical issue. If there are no concrete issues, use an empty issues array and score the actual quality fairly."
 old_b="do not inflate scores to pass the 9/10 gate"
 new_b="do not inflate scores; scores are advisory and never act as a generation or delivery gate"
 for p in AUDIT_FILES:
  if not p.is_file(): raise SystemExit('Missing lyric audit mirror: '+str(p))
  t=p.read_text(encoding='utf-8')
  if old_a in t:t=t.replace(old_a,new_a,1)
  elif new_a not in t:raise SystemExit('Legacy automatic repair/delivery threshold missing: '+str(p))
  if old_b in t:t=t.replace(old_b,new_b,1)
  elif new_b not in t:raise SystemExit('Legacy 9/10 gate wording missing: '+str(p))
  if 'delivery-eligible only at 9.0' in t or 'triggers up to two bounded automatic repair passes' in t or '9/10 gate' in t:
   raise SystemExit('Legacy 9/10 gate language remains in '+str(p))
  p.write_text(t,encoding='utf-8')
 for group,label in [(APP_FILES,'app.js'),(AUDIT_FILES,'lyrics-coherence-engine.js')]:
  hashes={hashlib.sha256(p.read_bytes()).hexdigest() for p in group}
  if len(hashes)!=1: raise SystemExit('Runtime mirrors diverged for '+label)

def main():
 e=R/ENGINE
 if not e.is_file(): raise SystemExit('Stage303 story engine missing')
 for d in DIRS:
  if not d.is_dir(): raise SystemExit('Missing runtime mirror: '+str(d))
  if d!=R: shutil.copy2(e,d/ENGINE)
 apply_quality_policy()
 m=json.loads(MANIFESTS[0].read_text(encoding='utf-8'))
 if m.get('stage')!=302 or m.get('version')!='8.5.44' or m.get('android',{}).get('version_code')!=144 or m.get('android',{}).get('application_id')!='com.songdna.studio':
  raise SystemExit('Expected verified Stage302 release identity')
 m['stage']=303;m['version']='8.5.46'
 a=m['android'];a.update({'version_code':146,'version_name':'8.5.46','target_version_name':'8.5.46','configured_version_name':'8.5.46'})
 m['render_target']='Stage303 refines local story diversity memory and lyric prompt guidance only. No Render service, branch, environment, backend, API or deployment setting is changed.'
 m.setdefault('changes',[]).append('Stage303: add semantic event/relationship/conflict/choice/outcome diversity scoring and soft cooldowns for repeated concrete motifs found in successfully delivered automatic lyrics.')
 m['changes'].append('Stage303 policy cleanup: remove the legacy 9/10 delivery gate and motif-triggered full-song retry; scores are advisory and corrections remain user-controlled.')
 m['quality_policy_enforcement']={'canonical_document':'docs/GENERAL-SONGWRITING-AND-EDITORIAL-QUALITY-STANDARD.md','low_score_delivery_gate':False,'automatic_full_song_rewrite':False,'motif_triggered_retry':False,'manual_selected_section_editing':True}
 m['stage303_story_diversity']={'engine':ENGINE,'engine_version':2,'memory_key':'melodydna_stage302_story_concepts_v1','semantic_dimensions':['human event','relationship dynamic','conflict mechanism','character choice','outcome','narrative lens','human stakes','point of view'],'motif_cooldown':'advisory; only repeated motifs in recent delivered automatic lyrics','custom_user_story_preserved':True,'generation_api_calls_added':0}
 for p in MANIFESTS:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 gp=R/'android-wrapper/app/build.gradle.kts';g=gp.read_text(encoding='utf-8')
 if 'versionCode = 144' not in g or 'versionName = "8.5.44"' not in g:raise SystemExit('Expected Stage302 Gradle identity')
 g=g.replace('versionCode = 144','versionCode = 146',1).replace('versionName = "8.5.44"','versionName = "8.5.46"',1);gp.write_text(g,encoding='utf-8')
 for d in DIRS:
  p=d/'index.html';t=p.read_text(encoding='utf-8').replace('8.5.44','8.5.46').replace('Stage302','Stage303').replace('Build 144','Build 146').replace('Build 145','Build 146');p.write_text(t,encoding='utf-8')
 package={'package_stage':303,'application_version':'8.5.46','android_version_code':146,'application_id':'com.songdna.studio','source_base':{'stage':301,'workflow_run_id':49282851515,'source_zip_sha256':'47fbb5fd7c6548a979f34652c1e8573d6439cebf9d6c44559b2f1c542474423b'},'story_diversity':{'engine_file':ENGINE,'engine_version':2,'semantic_dimensions':['event','relationship','conflict','choice','outcome','lens','stakes','point of view'],'recent_motif_cooldown':'soft/advisory, based on successful automatic lyrics only','custom_story_route':'preserved','additional_generation_api_calls':0},'quality_policy_enforcement':{'canonical_document':'docs/GENERAL-SONGWRITING-AND-EDITORIAL-QUALITY-STANDARD.md','low_score_delivery_gate':False,'automatic_full_song_rewrite':False,'motif_triggered_retry':False,'manual_selected_section_editing':True},'render_deployment':{'changed':False,'deployed':False}}
 (R/'BUILD_PACKAGE_MANIFEST_STAGE303.json').write_text(json.dumps(package,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('PASS Stage303 semantic story diversity and canonical quality-policy enforcement; app/audit mirrors synchronized.')
if __name__=='__main__':main()
