#!/usr/bin/env python3
"""Stage323: reuse current LYRICMIND result in the Unified Creative Audit."""
from pathlib import Path
import json,shutil,sys
root=Path(sys.argv[1]).resolve()
m=json.loads((root/'BUILD_MANIFEST.json').read_text())
if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(322,'8.5.65',165):
 raise SystemExit('Expected exact Stage322 source')
dirs=[root,root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
if not all(d.is_dir() for d in dirs):raise SystemExit('Runtime mirror missing')
p=root/'app.js';s=p.read_text()
old="lyricsCoherenceState={source:lyrics,report:null,context:contextSnapshot,request,suggestion:null};"
if old not in s:raise SystemExit('LYRICMIND state initialization missing')
s=s.replace(old,"lyricsCoherenceState={source:lyrics,report:null,context:contextSnapshot,request,suggestion:null,inProgress:true};",1)
old="  if(!current())return null;"
new="  if(!current()){if(lyricsCoherenceState.request===request)lyricsCoherenceState.inProgress=false;return null;}"
anchor="  const response=await postGemini('/api/lyrics-audit',engine.buildAuditPrompt(contextSnapshot,lyrics));\n"+old
if anchor not in s:raise SystemExit('LYRICMIND response guard missing')
s=s.replace(anchor,"  const response=await postGemini('/api/lyrics-audit',engine.buildAuditPrompt(contextSnapshot,lyrics));\n"+new,1)
s=s.replace("  lyricsCoherenceState.report=report;\n  renderLyricsCoherenceReport(report,lyrics);","  lyricsCoherenceState.report=report;\n  lyricsCoherenceState.inProgress=false;\n  renderLyricsCoherenceReport(report,lyrics);",1)
s=s.replace(" }catch(error){\n  if(current()&&host){host.textContent=lyricMindText('LYRICMIND denetimi tamamlanamadı."," }catch(error){\n  if(lyricsCoherenceState.request===request)lyricsCoherenceState.inProgress=false;\n  if(current()&&host){host.textContent=lyricMindText('LYRICMIND denetimi tamamlanamadı.",1)
# Unified audit: wait for an in-flight automatic audit, then reuse its exact current report.
needle=" const stillCurrent=()=>request===unifiedAuditRequest&&String($('lyricsResult')?.value||'').trim()===lyrics&&lyricsCoherenceContextRevision===revision;\n"
if needle not in s:raise SystemExit('Unified audit currentness guard missing')
s=s.replace(needle,needle+" if(lyricsCoherenceState.source===lyrics&&lyricsCoherenceState.inProgress){if(host)host.textContent='Otomatik LYRICMIND denetimi sürüyor. Aynı denetimi tekrar çağırmamak için tamamlanmasını bekle ve birleşik denetimi yeniden başlat.';return null;}\n",1)
start=s.index(" const deterministic=U.build(ctx,{});const reports=[];const failures=[];")
end=s.index(" await run('Music Fit',M.buildAuditPrompt(ctx,lyrics),raw=>M.parseAuditResponse(raw,lyrics,ctx));",start)+len(" await run('Music Fit',M.buildAuditPrompt(ctx,lyrics),raw=>M.parseAuditResponse(raw,lyrics,ctx));")
newblock=""" const deterministic=U.build(ctx,{});const reports=[];const failures=[];
 const cachedLyricMind=lyricsCoherenceState.source===lyrics&&lyricsCoherenceState.report&&lastAuditedLyricsSnapshot===lyrics&&lastAuditedContextSnapshot===JSON.stringify(ctx)?lyricsCoherenceState.report:null;
 const run=async(name,prompt,parse)=>{try{if(!stillCurrent())return;const response=await postGemini('/api/lyrics-audit',prompt);if(!stillCurrent())return;const raw=response.audit||response.text||'';const report=parse(raw);reports.push({name,report});U.publish('audit:'+name,report,{source:name,confidence:report?.overallScore==null?0.65:Math.max(0.3,Math.min(0.95,Number(report.overallScore)/10)),evidence:(report?.issues||[]).map(x=>x.exact_quote).filter(Boolean)});}catch(error){failures.push({name,message:error?.message||'Denetim tamamlanamadı'});}};
 if(cachedLyricMind){reports.push({name:'LYRICMIND (automatic review reused)',report:cachedLyricMind});U.publish('audit:LYRICMIND',cachedLyricMind,{source:'LYRICMIND',confidence:cachedLyricMind?.overallScore==null?0.65:Math.max(0.3,Math.min(0.95,Number(cachedLyricMind.overallScore)/10)),evidence:(cachedLyricMind?.issues||[]).map(x=>x.exact_quote).filter(Boolean)});}
 else await run('LYRICMIND',L.buildAuditPrompt(ctx,lyrics),raw=>L.parseAuditResponse(raw,lyrics,ctx));
 await run('Gemini Independent Review',L.buildIndependentReviewPrompt(ctx,lyrics),raw=>L.parseAuditResponse(raw,lyrics,ctx));
 await run('Cultural DNA Fit',C.buildAuditPrompt(ctx,lyrics),raw=>C.parseAuditResponse(raw,lyrics,ctx));
 await run('Music Fit',M.buildAuditPrompt(ctx,lyrics),raw=>M.parseAuditResponse(raw,lyrics,ctx));"""
s=s[:start]+newblock+s[end:]
old="intro.textContent='Tamamlanan uzman denetimi: '+reports.length+'/4 · Hata: '+failures.length+' · Birleştirilmiş bulgu: '+consolidated.findings.length+'. Mevcut sözler otomatik değiştirilmedi.';"
new="intro.textContent='Tamamlanan uzman denetimi: '+reports.length+'/4 · Yeni Gemini çağrısı: '+(reports.length-(cachedLyricMind?1:0))+' · '+(cachedLyricMind?'Otomatik LYRICMIND raporu yeniden kullanıldı':'LYRICMIND yeniden çalıştırıldı')+' · Hata: '+failures.length+' · Birleştirilmiş bulgu: '+consolidated.findings.length+'. Mevcut sözler otomatik değiştirilmedi.';"
if old not in s:raise SystemExit('Unified audit intro text missing')
s=s.replace(old,new,1)
s=s.replace("lyricsCoherenceState.report=null;lyricsCoherenceState.suggestion=null;lastAuditedLyricsSnapshot='';","lyricsCoherenceState.report=null;lyricsCoherenceState.suggestion=null;lyricsCoherenceState.inProgress=false;lastAuditedLyricsSnapshot='';",1)
p.write_text(s)
for d in dirs[1:]:shutil.copy2(p,d/'app.js')
gpath=root/'android-wrapper/app/build.gradle.kts';g=gpath.read_text()
if 'versionCode = 165' not in g or 'versionName = "8.5.65"' not in g:raise SystemExit('Gradle Stage322 identity missing')
gpath.write_text(g.replace('versionCode = 165','versionCode = 166',1).replace('versionName = "8.5.65"','versionName = "8.5.66"',1))
mpaths=[root/'BUILD_MANIFEST.json',root/'www/BUILD_MANIFEST.json',root/'android-wrapper/BUILD_MANIFEST.json',root/'android-wrapper/app/src/main/assets/BUILD_MANIFEST.json',root/'android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json',root/'android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json']
m=json.loads(mpaths[0].read_text());m.update(stage=323,version='8.5.66',phase_label='Unified audit reuses the current automatic LYRICMIND report')
m.setdefault('android',{}).update(version_code=166,version_name='8.5.66',target_version_name='8.5.66',configured_version_name='8.5.66')
m['render_target']='Stage323 client-side audit reuse only. Backend Stage254 is separate; no Render deployment.'
m.setdefault('changes',[]).extend([
 'Stage323: Unified Creative Audit reuses the current automatic LYRICMIND report when lyrics and context snapshots match exactly.',
 'Stage323: if the automatic LYRICMIND audit is still in progress, Unified Audit waits for the user to retry rather than issuing a duplicate request.',
 'Stage323: Unified Audit runs only Independent Review, Cultural DNA Fit and Music Fit as new requests when the automatic report is current; it runs LYRICMIND only when no valid current report exists.',
 'Stage323: cache validity is bound to exact lyrics and context snapshots; context changes clear in-progress state and invalidate reuse.',
 'Stage323: no generation call, audit specialist, scoring rule or backend endpoint removed; no additional Gemini calls or Render deployment.'
])
for p in mpaths:p.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
pkg=json.loads((root/'BUILD_PACKAGE_MANIFEST_STAGE322.json').read_text())
pkg.update(package_stage=323,application_version='8.5.66',android_version_code=166,base_stage=322,focus='Unified audit reuses current automatic LYRICMIND result')
pkg['preserved'].update({'automatic_lyricmind_audit':True,'independent_review':True,'cultural_dna_fit':True,'music_fit':True,'reuses_current_lyricmind':True,'additional_gemini_calls':0,'backend_changed':False,'render_changed':False,'render_deployed':False})
pkg['verification'].update({'node_tests':'pending CI','android_debug_apk':'pending CI','physical_device_install':'not tested','real_gemini_quality':'requires live controlled generation tests'})
for d in [root,*dirs[1:],root/'android-wrapper']:(d/'BUILD_PACKAGE_MANIFEST_STAGE323.json').write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n')
for d in dirs:
 h=d/'index.html';s=h.read_text()
 if 'MelodiDNA 8.5.65 · Stage322' not in s or '8.5.65 · Stage322 · Build 165' not in s:raise SystemExit('Unexpected release identity: '+str(h))
 h.write_text(s.replace('MelodiDNA 8.5.65 · Stage322','MelodiDNA 8.5.66 · Stage323',1).replace('8.5.65 · Stage322 · Build 165','8.5.66 · Stage323 · Build 166',1))
print('Stage323 audit-reuse transformation completed.')
