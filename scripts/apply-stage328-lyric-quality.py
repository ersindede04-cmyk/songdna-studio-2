#!/usr/bin/env python3
"""Apply Stage328: activate actual-lyric memory and tighten phrase/story checks."""
from pathlib import Path
import json, shutil, sys

root=Path(sys.argv[1]).resolve()

def once(text, old, new, label):
    count=text.count(old)
    if count != 1:
        raise SystemExit(f'{label}: expected one insertion point, found {count}')
    return text.replace(old,new,1)

# Connect the previously dormant Stage327 memory to the existing automatic lyric request.
app_path=root/'app.js'
app=app_path.read_text(encoding='utf-8')
old="currentContext.storyDiversityGuidance=JSON.stringify({recentOriginalStories:recentOriginal,recentPlannedPremises:recentEditorial,repeatedMotifFamilies:Object.entries(motifCounts).filter(([,count])=>count>=2).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([motif,count])=>({motif,count}))}).slice(0,900);"
new="""const stage327StoryMemory=globalThis.MelodyDnaStage302StoryEngine;
const stage327Axes=currentContext.editorialStory?.axes||{};
currentContext.stage327StoryMemoryConcept=automaticStoryMode?{
 signature:[currentContext.editorialStory?.areaId||'',stage327Axes.event||'',stage327Axes.relation||'',stage327Axes.conflict||'',stage327Axes.choice||'',stage327Axes.ending||'',stage327Axes.narrativeMode||''].join('|'),
 cardId:currentContext.editorialStory?.areaId||'automatic',
 eventId:stage327Axes.event||stage327Axes.mechanism||'',
 relationship:stage327Axes.relation||'',conflict:stage327Axes.conflict||'',choice:stage327Axes.choice||'',
 outcome:stage327Axes.ending||stage327Axes.dramaticMovement||'',lensId:stage327Axes.narrativeMode||'',
 stake:stage327Axes.dramaticMovement||'',pov:stage327Axes.pov||'',
 themeType:currentContext.editorialStory?.themeType||currentContext.editorialStory?.category||'non-love',
 theme:currentContext.editorialStory?.area||currentContext.editorialStory?.category||'automatic story'
}:null;
const stage327SemanticGuidance=automaticStoryMode?(stage327StoryMemory?.guidance?.()||''):'';
currentContext.storyDiversityGuidance=[JSON.stringify({recentOriginalStories:recentOriginal,recentPlannedPremises:recentEditorial,repeatedMotifFamilies:Object.entries(motifCounts).filter(([,count])=>count>=2).sort((a,b)=>b[1]-a[1]).slice(0,4).map(([motif,count])=>({motif,count}))}).slice(0,900),stage327SemanticGuidance].filter(Boolean).join('\\n\\n').slice(0,2700);"""
app=once(app,old,new,'automatic semantic-memory prompt binding')
old="if(normalizedOutput.text&&currentContext.editorialStory)globalThis.MelodyDnaEditorialStoryEngine?.commit({selection:currentContext.editorialStory,title:last?.title||titleMatch?.[1]||'',lyrics:String($('lyricsResult')?.value||normalizedOutput.text),userRequest:userStoryRequest});"
new=old+"if(automaticStoryMode&&normalizedOutput.text&&currentContext.stage327StoryMemoryConcept)globalThis.MelodyDnaStage302StoryEngine?.remember({concept:currentContext.stage327StoryMemoryConcept,lyrics:String($('lyricsResult')?.value||normalizedOutput.text),title:last?.title||titleMatch?.[1]||''});"
app=once(app,old,new,'successful actual-lyrics memory write')
app_path.write_text(app,encoding='utf-8')

# Load the memory module before app.js in the WebView runtime.
index_path=root/'index.html'
html=index_path.read_text(encoding='utf-8')
html=once(html,'<script src="stage254-story-quality-engine.js" defer></script><script src="app.js" defer></script>',
 '<script src="stage254-story-quality-engine.js" defer></script><script src="stage302-human-story-engine.js" defer></script><script src="app.js" defer></script>',
 'semantic-memory script registration')
index_path.write_text(html,encoding='utf-8')

# Strengthen the existing single prompt owner; no additional Gemini call or prompt layer.
prompt_path=root/'stage288-complete-prompt-synthesis.js'
prompt=prompt_path.read_text(encoding='utf-8')
old="    const languageGenre=buildStage319LanguageGenreGuidance(c);\n"
new=old+"    const languageNaturalness=/turkish|türkçe|turkce|^tr$/i.test(language)\n      ? 'TURKISH PHRASE CHECK: Use natural contemporary Turkish; reject invented collocations, broken idioms, dangling phrases and rhyme-driven inversions. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.'\n      : 'PHRASE CHECK: Reject invented collocations, broken idioms and dangling syntax. Meaning must be clear without explanation; rewrite the whole phrase or sentence rather than patching one word and rewrite the whole defective line.';\n"
prompt=once(prompt,old,new,'single-owner phrase-level naturalness guidance')
old="      '3. LANGUAGE: Write directly in '+language+' with native grammar, idiom, natural word order and believable collocations. Every line must mean what it says and sound like something this narrator could naturally say or sing in this context. A grammatically possible line can still be unnatural: judge the complete phrase and sentence, not isolated words. Never use a strained collocation, unclear/decorative metaphor or inversion merely to sound poetic, fill meter or rhyme. If a native speaker would not naturally say or sing it here, rewrite the whole phrase or sentence rather than patching one word. Keep poetic imagery when its meaning is clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice to complete a rhyme. Keep the voice vivid and adult, not flat or simplistic.',"
new="      '3. LANGUAGE: Write in '+language+' with native grammar, idiom and natural word order. A grammatically possible line can still be unnatural: judge the complete phrase and sentence, not isolated words. If unnatural, rewrite the whole phrase or sentence rather than patching one word. '+languageNaturalness+' Keep poetic imagery when its meaning is clear and earned. Meaning and emotional truth outrank rhyme; never distort syntax, suffixes or word choice for rhyme. Keep the voice vivid and adult, not flat or simplistic.',"
prompt=once(prompt,old,new,'existing language owner phrase check')
old="      '5. FORM AND HOOK: Choose sections that serve the song; do not force structure or rhyme. Give the chorus or recurring motif one specific, memorable thought that is singable—not a plot summary or explanation. Each return deepens it. Groove-led forms may use concise motifs, call-and-response or evolving repetition.',"
new="      '5. FORM AND HOOK: Give the chorus one specific, memorable thought that is singable—not a plot summary or explanation. Keep the hook concise enough to remember; avoid question chains and generic life lessons.',"
prompt=once(prompt,old,new,'existing hook owner')
old="      '6. STORY PROGRESSION: For story-led songs, Verse 1 sets situation/tension; Verse 2 adds a new fact, action or consequence, not a paraphrase. Bridge, if used, shifts perspective or reveals a cost. Let the event determine the ending; avoid default reconciliation, self-liberation or new-start arcs. Details reveal character or affect events. Recent history: '+(c.storyDiversityGuidance||'No recent story memory is available.'),"
new="      '6. STORY PROGRESSION: Verse 1 sets situation/tension and who wants what. Verse 2 adds a new fact, action or consequence; Verse 2 must change the situation, not paraphrase. Bridge, if used, adds information or shifts perspective. Let the event determine the ending; avoid default reconciliation, self-liberation or new-start arcs. End with the consequence, not a generic moral. Avoid recent conflict arcs. A different object or setting is not a different story. Recent actual-story and lyric evidence: '+(c.storyDiversityGuidance||'No recent story memory is available.'),"
prompt=once(prompt,old,new,'existing story progression owner')
old="      '8. FINAL CHECK: Can listeners follow who is involved, what happened and what changed? Check point of view, pronouns, time and cause/effect. Apply section 3; preserve strong lines and repair genuine defects. Return no plan, explanation or score.'"
new="      '8. FINAL CHECK: Check point of view, pronouns, time and cause/effect; follow who is involved, what happened and what changed. Read every line naturally and repair unclear or incomplete wording as a whole line, without disturbing strong lines. Confirm Verse 2 advances the event and the ending follows from it. Return no plan, explanation or score.'"
prompt=once(prompt,old,new,'existing final-check owner')
prompt_path.write_text(prompt,encoding='utf-8')

# Cool down repeated semantic arcs, not just repeated words or props.
engine_path=root/'stage302-human-story-engine.js'
engine=engine_path.read_text(encoding='utf-8')
old="'RECENT STORY PATTERNS: '+(recent.join(' || ')||'none')+'. Treat these as actual prior concepts, not a template. Do not reproduce the same human situation, relationship dynamic, conflict, choice or consequence under a new title or location.',"
new="'RECENT STORY PATTERNS: '+(recent.join(' || ')||'none')+'. Treat these as actual prior concepts, not a template. Do not reproduce the same human situation, relationship dynamic, conflict, choice, consequence, role structure, pressure-to-decision sequence or emotional resolution under a new title, genre, point of view or location. If recent songs repeatedly use one person carrying shared responsibility, surrendering control or asking others to share a burden, choose a different human conflict rather than another version of that arc.',"
engine=once(engine,old,new,'semantic arc-level cooldown')
engine_path.write_text(engine,encoding='utf-8')

# Retarget inherited release assertions without changing their behavioral coverage.
for n in range(320,327):
    for f in (root/'tests').glob(f'test-stage{n}-*.js'):
        t=f.read_text(encoding='utf-8')
        t=t.replace('Stage327','Stage328').replace('stage,327','stage,328').replace('stage, 327','stage, 328')
        t=t.replace("version,'8.5.70'", "version,'8.5.71'")
        t=t.replace('version_code,170','version_code,171').replace('version_code, 170','version_code, 171')
        t=t.replace('versionCode = 170','versionCode = 171').replace('versionName = "8\\.5\\.70"','versionName = "8\\.5\\.71"').replace('8\\.5\\.70','8\\.5\\.71')
        t=t.replace('Build 170','Build 171')
        t=t.replace('BUILD_PACKAGE_MANIFEST_STAGE327.json','BUILD_PACKAGE_MANIFEST_STAGE328.json')
        t=t.replace('package_stage,327','package_stage,328').replace('android_version_code,170','android_version_code,171')
        f.write_text(t,encoding='utf-8')

# Advance all release manifests and the Android version identity.
manifest_files=[p for p in root.rglob('BUILD_MANIFEST.json') if not any(x in {'.gradle','build','node_modules'} for x in p.parts)]
if not manifest_files: raise SystemExit('No BUILD_MANIFEST.json files found')
canonical=json.loads((root/'BUILD_MANIFEST.json').read_text(encoding='utf-8'))
if (canonical.get('stage'),canonical.get('version'),canonical.get('android',{}).get('version_code'))!=(327,'8.5.70',170):
    raise SystemExit('Expected exact Stage327 / 8.5.70 / 170 base')
for f in manifest_files:
    m=json.loads(f.read_text(encoding='utf-8'))
    if (m.get('stage'),m.get('version'),m.get('android',{}).get('version_code'))!=(327,'8.5.70',170):
        raise SystemExit(f'Unexpected release identity in {f}')
    m['stage']=328;m['version']='8.5.71';m['phase_label']='Lyric naturalness and active semantic story memory'
    m.setdefault('android',{}).update(version_code=171,version_name='8.5.71',target_version_name='8.5.71',configured_version_name='8.5.71')
    m['render_target']='Stage328 client-side lyric quality and memory integration only. Backend unchanged; no Render deployment.'
    m.setdefault('changes',[]).append('Stage328: connect Stage327 actual-lyric semantic memory to automatic generation and successful-lyrics persistence; strengthen phrase-level natural-language, story progression and hook checks inside the existing prompt owner; no additional Gemini request.')
    m['stage328_quality_fixes']={'semantic_memory_active':True,'memory_scope':'successful automatic generations only','memory_uses_actual_lyrics':True,'legacy_storage_key_preserved':'melodydna_stage302_story_concepts_v1','naturalness':'phrase and complete-line checks inside existing prompt','story_progression':'causal event, changed situation, decision and consequence','hook':'concise central thought','additional_gemini_calls':0,'new_prompt_layers':0,'backend_changed':False,'render_deployed':False}
    f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

gradle=root/'android-wrapper/app/build.gradle.kts'
g=gradle.read_text(encoding='utf-8')
if 'versionCode = 170' not in g or 'versionName = "8.5.70"' not in g: raise SystemExit('Unexpected Stage327 Gradle identity')
gradle.write_text(g.replace('versionCode = 170','versionCode = 171',1).replace('versionName = "8.5.70"','versionName = "8.5.71"',1),encoding='utf-8')

pkg=json.loads((root/'BUILD_PACKAGE_MANIFEST_STAGE327.json').read_text(encoding='utf-8'))
pkg.update(package_stage=328,application_version='8.5.71',android_version_code=171,base_stage=327,focus='Activate actual-lyric semantic memory and strengthen natural-language/story/hook quality in the existing prompt owner')
pkg.setdefault('preserved',{}).update({'stage327_semantic_memory_active':True,'actual_lyrics_evidence_in_prompt':True,'successful_automatic_lyrics_persisted':True,'legacy_memory_key_preserved':True,'additional_gemini_calls':0,'new_prompt_layers':0,'backend_changed':False,'render_changed':False,'render_deployed':False})
pkg.setdefault('verification',{}).update({'node_tests':'pending CI','android_debug_apk':'pending CI','real_gemini_quality':'requires matched live generations','physical_device_install':'not tested'})
(root/'BUILD_PACKAGE_MANIFEST_STAGE328.json').write_text(json.dumps(pkg,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

# Synchronize all five shipped WebView copies.
mirrors=[root,root/'www',root/'android-wrapper/app/src/main/assets',root/'android-wrapper/app/src/main/assets/www',root/'android-wrapper/app/src/main/assets-runtime/www']
for d in mirrors:
    if not d.is_dir(): raise SystemExit('Missing runtime mirror '+str(d))
    for name in ['app.js','index.html','stage288-complete-prompt-synthesis.js','stage302-human-story-engine.js']:
        src=root/name; dst=d/name
        if src.resolve()!=dst.resolve(): shutil.copy2(src,dst)
    if (root/'BUILD_MANIFEST.json').resolve()!=(d/'BUILD_MANIFEST.json').resolve(): shutil.copy2(root/'BUILD_MANIFEST.json',d/'BUILD_MANIFEST.json')
    if (root/'BUILD_PACKAGE_MANIFEST_STAGE328.json').resolve()!=(d/'BUILD_PACKAGE_MANIFEST_STAGE328.json').resolve():
        shutil.copy2(root/'BUILD_PACKAGE_MANIFEST_STAGE328.json',d/'BUILD_PACKAGE_MANIFEST_STAGE328.json')
    p=d/'index.html'
    h=p.read_text(encoding='utf-8').replace('8.5.70','8.5.71').replace('Stage327','Stage328').replace('Build 170','Build 171')
    p.write_text(h,encoding='utf-8')

print('PASS Stage328: active semantic-memory integration, phrase-level quality guidance, causal story/hook guidance.')
print('PASS Stage328 release identity: 8.5.71 / versionCode 171.')
