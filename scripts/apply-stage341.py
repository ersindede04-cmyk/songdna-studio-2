#!/usr/bin/env python3
from pathlib import Path
import json, shutil, sys
R=Path(sys.argv[1]).resolve()
def once(s,a,b,label):
    n=s.count(a)
    if n!=1: raise SystemExit(f'{label}: expected one anchor, found {n}')
    return s.replace(a,b,1)

# A) Strengthen the active single-owner Gemini writer prompt without replacing Stage340's proven story and language rules.
p=R/'stage288-complete-prompt-synthesis.js'; s=p.read_text(encoding='utf-8')
a="    const selectedStory=c.editorialStory&&typeof c.editorialStory==='object'?c.editorialStory:{};\n"
b="""    const tempoRaw=first(['bpm','tempo','selectedBpm','musicBpm','selectedTempo'])||String(c.bpm??c.tempo??'').trim();
    const tempo=/^[0-9]+(?:[.][0-9]+)?$/.test(tempoRaw)?tempoRaw+' BPM':tempoRaw;
    const prosodyGuidance='At '+(tempo||'selected tempo')+', check stress, syllable density and breath; no fixed meter/rhyme quota.';
    const selectedStory=c.editorialStory&&typeof c.editorialStory==='object'?c.editorialStory:{};
"""
s=once(s,a,b,'tempo-aware flow context')
old_hook="      '5. FORM AND HOOK: Give the chorus one specific, memorable thought that is singable—not a plot summary or explanation. Keep the hook concise enough to remember; avoid question chains and generic life lessons.',\n"
new_hook="      '5. FORM AND HOOK: Give the chorus one specific, memorable thought that is singable and specific to this song—not a plot summary or explanation. Keep the hook concise enough to remember and repeat.',\n      '5A. FLOW: '+prosodyGuidance,\n"
s=once(s,old_hook,new_hook,'song-specific hook and tempo-aware flow')
old_natural="""      ? 'TURKISH PHRASE CHECK: Use everyday Turkish a fluent speaker would say and sing. Reject invented collocations, broken idioms, dangling phrases, translated/bookish wording and rhyme-driven inversions. Preserve poetic/traditional register when idiomatic. Meaning must be clear; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.'
      : 'PHRASE CHECK: Reject invented collocations, broken idioms and dangling syntax. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.';"""
new_natural="""      ? 'TURKISH PHRASE CHECK: Use everyday Turkish a fluent speaker would say and sing. Reject invented collocations, broken idioms, dangling phrases, translated/bookish wording and rhyme-driven inversions. Preserve poetic/traditional register when idiomatic; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.'
      : 'PHRASE CHECK: Reject broken collocations, idioms and dangling syntax; repair whole phrases, not single words.';"""
s=once(s,old_natural,new_natural,'concise language naturalness guidance')
old_language="      '3. LANGUAGE: Write idiomatic '+language+'. Judge the full phrase, not isolated words. '+languageNaturalness+' Reject invented collocations, broken idioms, dangling syntax and rhyme-led inversions; repair the whole defective line. Keep poetic images only when clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice. Keep the voice vivid and adult, not flat or simplistic.',"
new_language="      '3. LANGUAGE: Write idiomatic '+language+'. Judge the full phrase, not isolated words. '+languageNaturalness+' Keep poetic images only when clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice. Keep the voice vivid and adult, not flat or simplistic.',"
s=once(s,old_language,new_language,'remove duplicated language instructions')
old_art="      '7. ARTISTRY: Use only imagery that sharpens the thought; do not recycle references.',\n"
new_art="      '7. ARTISTRY: Use only imagery that sharpens the thought; do not recycle references.',\n"
s=once(s,old_art,new_art,'active writer contract')
old_progress="      '6. STORY PROGRESSION: Verse 1: event/goal/obstacle. Verse 2: causal change, not repeated emotion. Decision: clear reason. Ending: consequence, not a generic moral. Avoid default apology, burden-sharing or mentor reversal unless this arc requires it. New props/settings alone are not a new story. OBJECT TEST: if a prop erases the conflict or choice when removed, rebuild around human action; never swap in another prop. Recent evidence: '+String(c.storyDiversityGuidance||'None.').slice(0,20),"
new_progress="      '6. STORY PROGRESSION: Verse 1: event/goal/obstacle. Verse 2: causal change, not repeated emotion. Decision: clear reason. Ending: consequence, not a generic moral. Requests are not approvals; intentions are not outcomes. Never invent outcomes. Avoid default apology, burden-sharing or mentor reversal unless this arc requires it. New props/settings alone are not a new story. OBJECT TEST: if a prop erases the conflict or choice when removed, rebuild around human action; never swap in another prop. Recent evidence: '+String(c.storyDiversityGuidance||'None.').slice(0,20),"
s=once(s,old_progress,new_progress,'causal outcome writer rule')
p.write_text(s,encoding='utf-8')

# B) Preserve the existing independent reviewers and make causal evidence explicit.
p=R/'lyrics-coherence-engine.js'; s=p.read_text(encoding='utf-8')
ending="P1 ENDING: the ending must resolve, transform or deliberately leave open the established conflict while making the protagonist's final position understandable. Do not accept an unsupported claim that uncertainty is over."
outcome=' OUTCOME EVIDENCE: distinguish a submitted request or proposal from approval, intention or promise from completed action, and a hoped-for result from an outcome demonstrated by the lyrics. Require evidence for the causal step; if the result is unknown, keep the ending honestly open rather than inventing success.'
s=once(s,ending,ending+outcome,'independent story outcome evidence')
final='object-led plotting that substitutes props for human action, and lines that do not advance the song. Objects are not inherently bad: verify their causal or emotional function and never recommend deleting a meaningful object merely to satisfy a quota.'
final2=final+' For claimed outcomes, verify the causal bridge: a submitted file or request is not approval, and a stated intention is not a completed result. Do not invent an institutional response or successful resolution absent from the source.'
s=once(s,final,final2,'Final Gemini causal evidence')
p.write_text(s,encoding='utf-8')

# C) Music Fit owns genre/groove/arrangement compatibility, not LYRICMIND.
p=R/'music-fit-engine.js'; s=p.read_text(encoding='utf-8')
needle='P1 CHORUS HOOK: verify that the chorus has a musically memorable central hook and is not overloaded with long, hard-to-sing lines. '
addition=('P1 PRIMARY-GROOVE STRUCTURE: assess whether the lyric section layout, phrase lengths, repeated vocal motifs, call-and-response and transitions sustain or interrupt the selected primary groove. '
         'For cyclical or continuous dance identities such as Organic Afro House, Afro House and Deep/Organic House, do not penalize Verse/Chorus labels alone; check whether the actual vocal phrasing and section changes support a long-form groove or create unnecessary stop-start pop phrasing. '
         'For rap/trap identities, assess verse density, hook contrast and breath windows. Never impose one universal song form; distinguish section labels from audible arrangement, and state that audio is needed to verify actual performance. ')
s=once(s,needle,needle+addition,'Music Fit primary-groove structure responsibility')
p.write_text(s,encoding='utf-8')

# D) Increment release identity and retain Stage340/API guard history in a new Stage341 package manifest.
mf=[x for x in R.rglob('BUILD_MANIFEST.json') if not any(z in {'.gradle','build','node_modules'} for z in x.parts)]
if not mf: raise SystemExit('Missing release manifests')
for f in mf:
    m=json.loads(f.read_text(encoding='utf-8'))
    if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(340,'8.5.81',181): raise SystemExit(f'Unexpected base identity: {f}')
    m['stage']=341; m['version']='8.5.82'; m['phase_label']='Preserve Stage340 API and writer gains; strengthen natural Turkish, memorable chorus hooks, tempo-aware flow and primary-groove Music Fit'
    m.setdefault('android',{}).update(version_code=182,version_name='8.5.82',target_version_name='8.5.82',configured_version_name='8.5.82')
    m.setdefault('changes',[]).append('Stage341: preserve Stage340 API guards and Turkish naturalness; reconnect causal writer rules; strengthen song-specific chorus hook, tempo-aware prosody and primary-groove Music Fit without extra Gemini calls.')
    m['stage341_quality_fixes']={'stage340_api_guard_preserved':True,'stage340_turkish_naturalness_preserved':True,'active_writer_causal_outcome_contract':True,'song_specific_memorable_hook':True,'tempo_aware_stress_syllable_density_breath':True,'music_fit_primary_groove_structure':True,'fixed_meter_or_rhyme_quota':False,'four_specialist_scores_independent':True,'final_gemini_non_scoring':True,'additional_lyrics_generation_calls':0,'backend_changed':False,'render_deployed':False}
    f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

g=R/'android-wrapper/app/build.gradle.kts'; gs=g.read_text(encoding='utf-8')
if 'versionCode = 181' not in gs or 'versionName = "8.5.81"' not in gs: raise SystemExit('Unexpected Gradle base identity')
g.write_text(gs.replace('versionCode = 181','versionCode = 182',1).replace('versionName = "8.5.81"','versionName = "8.5.82"',1),encoding='utf-8')

oldpkg=R/'BUILD_PACKAGE_MANIFEST_STAGE339.json'; pkg=json.loads(oldpkg.read_text(encoding='utf-8'))
if (pkg.get('package_stage'),pkg.get('application_version'),pkg.get('android_version_code'))!=(340,'8.5.81',181): raise SystemExit('Unexpected Stage340 package manifest')
pkg['package_stage']=341; pkg['application_version']='8.5.82'; pkg['android_version_code']=182
pkg['release_change']='Preserve Stage340 API guards, everyday Turkish and writer/story gains; strengthen song-specific hook, tempo-aware flow and genre-aware primary-groove Music Fit.'
pkg.setdefault('quality_contract',{}).update({'stage340_api_guard_preserved':True,'stage340_turkish_naturalness_preserved':True,'causal_outcome_evidence':True,'song_specific_hook':True,'tempo_aware_prosody':True,'music_fit_primary_groove_structure':True,'fixed_meter_or_rhyme_quota':False,'additional_lyrics_generation_calls':0})
pkg.setdefault('editorial_review',{}).update({'score_averaging':False,'cross_domain_adjustment':False,'final_gemini_scoring':False,'four_specialists_independent':True})
oldpkg.write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
(R/'BUILD_PACKAGE_MANIFEST_STAGE341.json').write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# E) Update inherited release assertions to the new version; keep historical test filenames.
for f in (R/'tests').glob('test-*.js'):
    t=f.read_text(encoding='utf-8')
    t=t.replace('manifest.stage,340','manifest.stage,341').replace('m.stage,340','m.stage,341').replace('pkg.package_stage,340','pkg.package_stage,341')
    t=t.replace("version,'8.5.81'","version,'8.5.82'").replace("version, '8.5.81'","version, '8.5.82'")
    t=t.replace("application_version,'8.5.81'","application_version,'8.5.82'")
    t=t.replace('version_code,181','version_code,182').replace('version_code, 181','version_code, 182')
    t=t.replace('versionCode = 181','versionCode = 182').replace('versionName = "8.5.81"','versionName = "8.5.82"')
    t=t.replace('8\\.5\\.81','8\\.5\\.82').replace('8.5.81','8.5.82')
    t=t.replace('Stage340 · Build 181','Stage341 · Build 182').replace('Stage340','Stage341')
    f.write_text(t,encoding='utf-8')

# F) Update release label and synchronize every shipped WebView/runtime copy.
htmls=[R/'index.html',R/'www/index.html',R/'android-wrapper/app/src/main/assets/index.html',R/'android-wrapper/app/src/main/assets/www/index.html',R/'android-wrapper/app/src/main/assets-runtime/www/index.html']
for h in htmls:
    text=h.read_text(encoding='utf-8')
    text=text.replace('8.5.81 · Stage340 · Build 181','8.5.82 · Stage341 · Build 182')
    h.write_text(text,encoding='utf-8')
mirrors=[R/'www',R/'android-wrapper/app/src/main/assets',R/'android-wrapper/app/src/main/assets/www',R/'android-wrapper/app/src/main/assets-runtime/www']
for d in mirrors:
    for name in ['app.js','index.html','stage288-complete-prompt-synthesis.js','lyrics-coherence-engine.js','music-fit-engine.js','cultural-dna-fit-engine.js','score-calibration-engine.js','BUILD_MANIFEST.json','BUILD_PACKAGE_MANIFEST_STAGE339.json','BUILD_PACKAGE_MANIFEST_STAGE341.json']:
        src=R/name; dst=d/name
        if src.exists() and src.resolve()!=dst.resolve(): shutil.copy2(src,dst)
# Root and android-wrapper release manifests/package manifest mirrors.
for rel in ['android-wrapper']:
    d=R/rel; shutil.copy2(R/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json')
    shutil.copy2(R/'BUILD_PACKAGE_MANIFEST_STAGE341.json',d/'BUILD_PACKAGE_MANIFEST_STAGE341.json')
print('PASS Stage341 source overlay: hook, flow, causal writer, Music Fit groove, release 8.5.82 / 182')
