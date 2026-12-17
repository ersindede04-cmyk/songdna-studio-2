from pathlib import Path
import json, shutil, sys
root=Path(sys.argv[1])

p=root/"app.js"
app=p.read_text()
anchor="function applyLyricMindReplacement(issue,replacement,sourceText){"
helper="""function showLyricMindReauditAction(){
 const host=$('lyricsCoherenceResults');if(!host)return;
 host.querySelector('.lyricmind-reaudit-action')?.remove();
 const action=document.createElement('div');action.className='lyricmind-reaudit-action';
 const button=document.createElement('button');button.type='button';button.className='btn secondary small';
 button.textContent=lyricMindText('Düzeltmeleri yeniden denetle','Re-audit corrected lyrics');
 button.title=lyricMindText('Düzeltmelerini bitirdiğinde beş aşamalı editoryal denetimi yeniden çalıştır.','Run the five-stage editorial audit after you finish editing.');
 button.addEventListener('click',async event=>{
  event.preventDefault();event.stopPropagation();if(button.disabled)return;
  button.disabled=true;button.textContent=lyricMindText('İkinci denetim çalışıyor…','Second review running…');
  const result=await window.SongDnaRunUnifiedCreativeAudit?.();
  if(!result){button.disabled=false;button.textContent=lyricMindText('Yeniden dene','Try again');}
 });
 action.append(button);host.append(action);
}

"""
if app.count(anchor)!=1: raise SystemExit("applyLyricMindReplacement anchor count mismatch")
app=app.replace(anchor,helper+anchor,1)
old="host?.prepend(note);Promise.resolve().then(()=>window.SongDnaRunUnifiedCreativeAudit?.());return true;"
new="host?.prepend(note);showLyricMindReauditAction();return true;"
if app.count(old)!=1: raise SystemExit("automatic re-audit trigger anchor mismatch")
app=app.replace(old,new,1)
old_note="note.textContent=lyricMindText('Düzeltme uygulandı; dört bağımsız motor ve Final Gemini yeni metni yeniden denetliyor.','Correction applied; the four independent specialists and Final Gemini are re-reviewing the updated lyrics.');"
new_note="note.textContent=lyricMindText('Düzeltme uygulandı. Diğer ifadeleri düzenleyebilirsin; işin bitince ikinci denetimi başlat.','Correction applied. Continue editing other phrases, then start the second review when ready.');"
if old_note not in app: raise SystemExit("post-edit status anchor missing")
app=app.replace(old_note,new_note,1)

a=app.index("function attachTwoStepPhraseCorrection("); b=app.index("function renderLyricsCoherenceReport(",a)
block=app[a:b]
block=block.replace(" let accepted=false,activeSource=String(sourceText||''),activeIssue={...issue};", " let accepted=false,activeSource=String(sourceText||''),activeIssue={...issue};\\n button.type='button';", 1)
block=block.replace("button.addEventListener('click',()=>{","button.addEventListener('click',event=>{event.preventDefault();event.stopPropagation();",1)
block=block.replace("save.addEventListener('click',()=>{","save.addEventListener('click',event=>{event.preventDefault();event.stopPropagation();",1)
app=app[:a]+block+app[b:]
a=app.index("function renderLyricsCoherenceReport("); b=app.index("async function runIndependentEditorialScores(",a)
block=app[a:b]
block=block.replace("mark.addEventListener('click',()=>{","mark.addEventListener('click',event=>{event.preventDefault();event.stopPropagation();",1)
block=block.replace("save.addEventListener('click',()=>{","save.addEventListener('click',event=>{event.preventDefault();event.stopPropagation();",1)
app=app[:a]+block+app[b:]
app=app.replace("version:'3.1-stage337'","version:'3.1-stage339'",1)
p.write_text(app)
for rel in ["www/app.js","android-wrapper/app/src/main/assets/app.js","android-wrapper/app/src/main/assets/www/app.js","android-wrapper/app/src/main/assets-runtime/www/app.js"]:
 d=root/rel;d.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,d)

# Update the pinned Stage337 release marker and Stage338 assertions to the new explicit second-review flow.
p=root/"tests/test-stage337-music-calibration-and-correction-ui.js"
t=p.read_text().replace("version:'3\\.1-stage337'","version:'3\\.1-stage339'")
p.write_text(t)

p=root/"tests/test-stage338-human-first-story-object-neutrality.js";t=p.read_text()
start=t.index("test('Stage338 preserves two-touch phrase correction")
end=t.index("\n});",start)+4
t=t[:start]+"""test('Stage339 two-touch phrase correction remains stable until the user explicitly starts the second audit',()=>{
 const app=fs.readFileSync(path.join(root,'app.js'),'utf8');
 assert.match(app,/function attachTwoStepPhraseCorrection\\(/);
 assert.match(app,/function showLyricMindReauditAction\\(/);
 assert.match(app,/Düzeltmeleri yeniden denetle/);
 assert.doesNotMatch(app,/host\\?\\.prepend\\(note\\);Promise\\.resolve\\(\\)\\.then\\(\\(\\)=>window\\.SongDnaRunUnifiedCreativeAudit/);
});"""+t[end:]
p.write_text(t)

# Refresh inherited release-identity assertions from Stage338 to Stage339.
for tf in (root/"tests").glob("test-*.js"):
    if tf.name in {"test-stage337-music-calibration-and-correction-ui.js","test-stage335-score-realism.js"}:
        continue
    value=tf.read_text()
    value=value.replace("BUILD_PACKAGE_MANIFEST_STAGE338.json","BUILD_PACKAGE_MANIFEST_STAGE339.json")
    value=value.replace("8.5.79","8.5.80").replace("8\\.5\\.79","8\\.5\\.80")
    value=value.replace("Stage338","Stage339")
    value=value.replace("versionCode = 179","versionCode = 180")
    value=value.replace('versionName = "8\\.5\\.79"','versionName = "8\\.5\\.80"')
    value=value.replace('versionName = "8.5.79"','versionName = "8.5.80"')
    value=value.replace("manifest.stage,338","manifest.stage,339").replace("m.stage,338","m.stage,339")
    value=value.replace("pkg.package_stage,338","pkg.package_stage,339")
    value=value.replace("version_code,179","version_code,180").replace("android_version_code,179","android_version_code,180")
    tf.write_text(value)

# Two inherited tests asserted the old automatic re-audit; replace that line by its explicit-action contract.
for name in ["test-stage335-final-audit.js","test-stage336-independent-editorial.js"]:
    p=root/"tests"/name
    lines=p.read_text().splitlines()
    found=False
    for i,line in enumerate(lines):
        if "assert.match(app" in line and "SongDnaRunUnifiedCreativeAudit" in line:
            lines[i]=" assert.match(app,/function showLyricMindReauditAction/);assert.match(app,/Düzeltmeleri yeniden denetle/);"
            found=True
            break
    if not found:
        raise SystemExit("Legacy auto-audit assertion missing from "+name)
    p.write_text("\n".join(lines)+"\n")


test="""const test=require('node:test');
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const root=path.resolve(__dirname,'..');
const app=fs.readFileSync(path.join(root,'app.js'),'utf8');

test('phrase apply does not auto-run and re-render the report before the second tap',()=>{
 const start=app.indexOf('function applyLyricMindReplacement(');
 const end=app.indexOf('function attachTwoStepPhraseCorrection(',start);
 const body=app.slice(start,end);
 assert.ok(body.includes('showLyricMindReauditAction();return true'));
 assert.equal(body.includes('SongDnaRunUnifiedCreativeAudit'),false);
});

test('two-touch phrase correction accepts suggestion first and opens custom wording second',()=>{
 const start=app.indexOf('function attachTwoStepPhraseCorrection(');
 const end=app.indexOf('function renderLyricsCoherenceReport(',start);
 const body=app.slice(start,end);
 assert.ok(body.includes('if(!accepted&&activeIssue.suggested_replacement)'));
 assert.ok(body.includes('accepted=true'));
 assert.ok(body.includes("input.type='text'"));
 assert.ok(body.includes('event.stopPropagation()'));
});

test('highlighted phrase click is isolated and retains custom edit flow',()=>{
 const start=app.indexOf('function renderLyricsCoherenceReport(');
 const end=app.indexOf('async function runIndependentEditorialScores(',start);
 const body=app.slice(start,end);
 assert.ok(body.includes("mark.addEventListener('click',event=>{event.preventDefault();event.stopPropagation()"));
 assert.ok(body.includes('suggestionAccepted=true'));
 assert.ok(body.includes('Kendi kelimeni yaz'));
});

test('explicit second audit preserves the five-stage ordered editorial chain',()=>{
 assert.ok(app.includes('function showLyricMindReauditAction('));
 assert.ok(app.includes('Düzeltmeleri yeniden denetle'));
 assert.ok(app.includes('const result=await window.SongDnaRunUnifiedCreativeAudit?.()'));
 const start=app.indexOf('async function runUnifiedCreativeAudit()');
 const end=app.indexOf("$('runUnifiedCreativeAudit')",start);
 const body=app.slice(start,end);
 const markers=["await stage('lyricMind'","await stage('independentReview'","await stage('culturalFit'","await stage('musicFit'","const prompt=L.buildFinalEditorialReviewPrompt"];
 let previous=-1;
 for(const marker of markers){const at=body.indexOf(marker);assert.ok(at>previous,marker+' order');previous=at;}
 assert.ok(body.includes('Final Gemini puan vermez'));
 assert.ok(body.includes("aggregation:'none'"));
});
"""

(root/"tests/test-stage339-lyricmind-stable-two-step-editorial.js").write_text(test)
shutil.copy2(Path(__file__).resolve().parents[1]/"tests/test-stage339-api-config-isolation.js",root/"tests/test-stage339-api-config-isolation.js")

# Stage339 release identity.
p=root/"android-wrapper/app/build.gradle.kts";s=p.read_text().replace("versionCode = 179","versionCode = 180").replace('versionName = "8.5.79"','versionName = "8.5.80"');p.write_text(s)
m=json.loads((root/"BUILD_MANIFEST.json").read_text())
m["version"]="8.5.80";m["stage"]=339
m["phase_label"]="Stable two-touch LyricMind phrase editing with explicit post-edit five-stage editorial re-audit"
m["android"].update({"version_code":180,"version_name":"8.5.80","target_version_name":"8.5.80","configured_version_name":"8.5.80"})
m["render_target"]="Stage339 LyricMind stable two-touch phrase editing and user-triggered second editorial audit. Backend unchanged; no Render deployment."
m.setdefault("changes",[]).append("Stage339: keep the inline phrase control mounted after accepting a suggested replacement; remove automatic full-audit rerender from each phrase edit and expose an explicit second-review action after edits are complete.")
m["changes"].append("Stage339: stop click propagation in phrase controls and rerun the ordered LYRICMIND, independent story, cultural fit, music fit and Final Gemini review only when the user requests the second audit.")
(root/"BUILD_MANIFEST.json").write_text(json.dumps(m,ensure_ascii=False,indent=2)+chr(10))
pkg=json.loads((root/"BUILD_PACKAGE_MANIFEST_STAGE338.json").read_text())
pkg["package_stage"]=339;pkg["application_version"]="8.5.80";pkg["android_version_code"]=180
pkg["editorial_review"]["post_edit_reaudit"]=True
pkg["editorial_review"]["post_edit_reaudit_mode"]="explicit user-triggered after phrase edits; no automatic report rerender per phrase"
pkg["score_policy"]["post_edit_reaudit"]=True
pkg["score_policy"]["post_edit_reaudit_mode"]="explicit user-triggered complete five-stage review"
pkg["release_change"]="First tap accepts engine suggestion; second tap opens custom phrase editor; Apply commits the selected phrase; user then starts the complete second audit."
(root/"BUILD_PACKAGE_MANIFEST_STAGE339.json").write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+chr(10))
for rel in ["www","android-wrapper","android-wrapper/app/src/main/assets","android-wrapper/app/src/main/assets/www","android-wrapper/app/src/main/assets-runtime/www"]:
 d=root/rel;d.mkdir(parents=True,exist_ok=True)
 shutil.copy2(root/"BUILD_MANIFEST.json",d/"BUILD_MANIFEST.json")
 shutil.copy2(root/"BUILD_PACKAGE_MANIFEST_STAGE339.json",d/"BUILD_PACKAGE_MANIFEST_STAGE339.json")
for rel in ["index.html","www/index.html","android-wrapper/app/src/main/assets/index.html","android-wrapper/app/src/main/assets/www/index.html","android-wrapper/app/src/main/assets-runtime/www/index.html"]:
 p=root/rel
 if p.exists():
  s=p.read_text().replace("8.5.79 · Stage338","8.5.80 · Stage339").replace("MelodiDNA 8.5.79","MelodiDNA 8.5.80").replace("Stage338","Stage339")
  p.write_text(s)
doc="""# MelodiDNA Stage339 — Stable LyricMind Two-Touch Editing and Second Review

## Confirmed Stage338 root cause
The phrase-apply function immediately queued the complete unified audit after each accepted phrase. That audit re-rendered the editorial report and detached the highlighted control before its second tap, interrupting the custom-wording step.

## Stage339 correction
- First tap accepts the engine's suggested replacement.
- Second tap opens the user's own phrase input; Apply commits only the selected phrase.
- Click propagation is stopped inside inline correction controls.
- The report is not automatically re-rendered after every phrase edit; the user can continue correcting multiple phrases.
- A separate Düzeltmeleri yeniden denetle action starts the ordered five-stage review: LYRICMIND, independent story review, Cultural DNA Fit when applicable, Music Fit, then Final Gemini evidence adjudication.
- Specialist scores remain independent; no averaging or cross-domain score adjustment; Final Gemini remains non-scoring.
- Stage338 human-first story, object-neutrality and 32-position diversity foundations are preserved.

## Validation
CI regression tests cover the two-touch interaction, absence of auto-rerender after phrase application, click isolation and ordered second audit. Live Gemini output and physical-device behavior require separate verification.

## Release
- Stage 339; version 8.5.80; Android versionCode 180.
- Application ID: com.songdna.studio.
- Backend/Render unchanged; not deployed.
"""
q=root/"docs/quality-reports/STAGE339-LYRICMIND-STABLE-TWO-STEP-EDITORIAL.md"
q.parent.mkdir(parents=True,exist_ok=True);q.write_text(doc)
print("Stage339 patch applied")
