#!/usr/bin/env python3
import json,pathlib,shutil,sys
R=pathlib.Path(sys.argv[1]).resolve()
def once(s,a,b,label):
 n=s.count(a)
 if n!=1: raise SystemExit(f'{label}: expected exactly one match, found {n}')
 return s.replace(a,b,1)
def main():
 engine=R/'stage315-editorial-story-engine.js'
 if not engine.exists(): raise SystemExit('Missing Stage315 editorial story engine')
 app=R/'app.js';s=app.read_text(encoding='utf-8')
 old="currentContext.storyDiversityGuidance=[globalThis.MelodyDnaOriginalStoryMemory?.guidance({userRequest:userStoryRequest})||''].filter(Boolean).join('\\n\\n');currentContext.songTheme=automaticStoryMode?'Gemini-originated original human experience':'user-defined story premise';currentContext.creativeTopic=automaticStoryMode?'':userStoryRequest;"
 new="currentContext.editorialStory=globalThis.MelodyDnaEditorialStoryEngine?.prepare({userRequest:userStoryRequest})||null;currentContext.storyDiversityGuidance=[globalThis.MelodyDnaEditorialStoryEngine?.guidance(currentContext.editorialStory)||'',globalThis.MelodyDnaOriginalStoryMemory?.guidance({userRequest:userStoryRequest})||''].filter(Boolean).join('\\n\\n').slice(0,1200);currentContext.songTheme=automaticStoryMode?(currentContext.editorialStory?.category==='love'?'MelodiDNA love story':'MelodiDNA non-love story'):'user-defined story premise';currentContext.creativeTopic=automaticStoryMode?(currentContext.editorialStory?.area||''):userStoryRequest;"
 s=once(s,old,new,'Stage315 selection context')
 s=once(s,"$('aiStatus').textContent=automaticStoryMode?'MelodiDNA özgün hikâye sırasını ve olay taslağını hazırlıyor…':'Yazdığın hikâye isteği üretime aktarılıyor…';","$('aiStatus').textContent=automaticStoryMode?'MelodiDNA tema sırasını ve yaratıcı çerçeveyi hazırlıyor…':'Yazdığın hikâye isteği üretime aktarılıyor…';",'generation status')
 old="if(normalizedOutput.text)globalThis.MelodyDnaOriginalStoryMemory?.remember({title:last?.title||titleMatch?.[1]||'',domain:currentContext.storyDomain||'modern',dna:currentContext.dna||'',userRequest:userStoryRequest,plan:currentContext.approvedStoryPlan||null,storyBrief:currentContext.approvedStoryPlan?.storySummary||currentContext.autoStorySeed?.storyBrief||'',lyrics:String($('lyricsResult')?.value||normalizedOutput.text)});captureProductionHistory();"
 new="if(normalizedOutput.text)globalThis.MelodyDnaOriginalStoryMemory?.remember({title:last?.title||titleMatch?.[1]||'',domain:currentContext.storyDomain||'modern',dna:currentContext.dna||'',userRequest:userStoryRequest,plan:currentContext.approvedStoryPlan||null,storyBrief:currentContext.approvedStoryPlan?.storySummary||currentContext.autoStorySeed?.storyBrief||'',lyrics:String($('lyricsResult')?.value||normalizedOutput.text)});if(normalizedOutput.text&&currentContext.editorialStory)globalThis.MelodyDnaEditorialStoryEngine?.commit({selection:currentContext.editorialStory,title:last?.title||titleMatch?.[1]||'',lyrics:String($('lyricsResult')?.value||normalizedOutput.text),userRequest:userStoryRequest});captureProductionHistory();"
 s=once(s,old,new,'successful story cycle commit')
 app.write_text(s,encoding='utf-8')
 p287=R/'stage287-compact-human-songwriting.js';s=p287.read_text(encoding='utf-8')
 s=once(s,"      topic: userBrief ? cap(c.theme || c.songTheme, 450) : 'Gemini: originate a fresh, coherent human-experience story inside this lyrics response',\n",'', 'remove duplicate topic instruction')
 s=once(s,"      storyOrigin: userBrief ? 'Preserve the user-supplied story idea.' : 'Gemini originates a fresh human-experience story inside this same lyrics response; no prewritten seed or separate planner.',\n",'', 'remove duplicate story origin field')
 s=once(s,"      recentRepetitionHints: cap(c.storyDiversityGuidance, 1200),\n",'', 'remove duplicate repetition field')
 p287.write_text(s,encoding='utf-8')
 p288=R/'stage288-complete-prompt-synthesis.js';s=p288.read_text(encoding='utf-8')
 old="      '5. HUMAN ORIGINALITY AND STORY: Originality comes from what a person thinks, says, does, avoids, chooses, risks, admits or changes. Use a believable human angle and causal progression when the brief calls for a story, but do not manufacture drama, a profession-based premise, a moral lesson or a twist. When no user premise is supplied, originate the core human situation and tension yourself inside this same response. Invent the scene, dialogue, motives, pacing and emotional movement freely; do not use a prewritten story seed. Let emotional depth emerge from human stakes, contradiction and changed understanding rather than dramatic adjectives. A suggested ending is not mandatory.',\n"
 new="      '5. STORY EDITORIAL DESIGN: Originality comes from a believable human situation, motive, relationship, conflict, choice and consequence. '+(automaticStoryMode===true?'The user supplied no story premise. Use the following MelodiDNA creative territory as ingredients, not as a fixed plot or checklist; Gemini invents the actual people, events, dialogue, scenes and emotional movement in this same lyrics response.':'The user supplied the story premise. Preserve its people, facts, relationships, requested events and intent; do not replace it with an automatic concept.')+' '+(c.editorialStory?.writerBrief||''),\n"
 s=once(s,old,new,'single story editorial instruction')
 old="    if(automaticStoryMode===true) lines.push('AUTOMATIC STORY ORIGIN: The user has not supplied a story idea. Create an original, coherent human-experience premise yourself within this single lyrics-generation response, then write the song from it. First settle on a believable person or relationship, a meaningful situation or event, a genuine tension or choice, and an emotional consequence. Vary the subject, characters, conflict, point of view and narrative form across generations. Do not select or receive a prewritten story seed, do not call a separate planner, and do not create a separate story-engine step. Keep the story compact or groove-led when the primary Music DNA calls for it.');\n"
 s=once(s,old,'','remove legacy duplicate story-origin command')
 old="    else if(automaticStoryMode===false) lines.push('USER STORY MODE: honor the user’s requested subject, people, facts and exclusions. Do not override the request with an automatic theme or story concept.');\n"
 s=once(s,old,'','remove legacy duplicate user-story command')
 old="      '6. DETAILS AND MOTIF CONTROL: Objects, places, weather and sensory details are allowed but never required. Use a detail only when it reveals character, changes the situation, clarifies a relationship or carries necessary emotion. Zero or one optional detail suggestion may be used; no quota, decorative inventory or surface-level prop swap. Avoid repeating the same underlying scene or narrative function with a different noun. Recent motif memory is a soft originality cue, never a ban; retain a natural or story-essential detail.',\n"
 new="      '6. DETAILS AND CROSS-SONG MEMORY: Objects, places, weather and sensory details are optional. Use them only when they reveal character, change the situation, clarify a relationship or carry necessary emotion. No decorative inventory, prop substitution, object quota or absolute motif ban. Use this concise recent-history guidance to avoid repeating the same human situation: '+(c.storyDiversityGuidance||'No recent story memory is available.'),\n"
 s=once(s,old,new,'single memory and motif instruction')
 old="+' Secondary styles are compatible layers only; they never replace the primary Music DNA or alter the user’s selected production settings.'"
 s=once(s,old,'','remove duplicate primary-DNA reminder')
 old="    if(automaticStoryMode===true) sections.push('AUTOMATIC STORY ORIGIN: No user story idea was supplied. Gemini must originate the story itself inside this same response before writing the lyrics. Create a fresh, believable human situation with people, an event or meaningful circumstance, a real tension or choice, and an earned emotional movement. Vary themes, characters, relationships, conflicts, viewpoints, scenes and narrative forms; do not recycle a familiar template or swap only the objects. Objects and places are optional and must arise naturally, with no ban or quota. Do not rely on a supplied story seed, local story engine, separate planner, extra API call or second Gemini request.');\n    else if(automaticStoryMode===false) sections.push('USER STORY MODE: Honor the user’s requested subject, people, facts, point of view and exclusions. Automatic story concepts must not replace or redirect the user’s request.');\n"
 s=once(s,old,'','remove duplicate automatic story origin block')
 p288.write_text(s,encoding='utf-8')
 ip=R/'index.html';h=ip.read_text(encoding='utf-8')
 h=once(h,'<title>MelodiDNA 8.5.57 · Stage314 · Her şarkının kendine özgü bir DNA’sı vardır.</title>','<title>MelodiDNA 8.5.58 · Stage315 · Her şarkının kendine özgü bir DNA’sı vardır.</title>','document title release identity')
 h=once(h,'<div class="footer">MelodiDNA 8.5.57 · Stage314 · © 2026 · Tüm hakları saklıdır</div>','<div class="footer">MelodiDNA 8.5.58 · Stage315 · © 2026 · Tüm hakları saklıdır</div>','footer release identity')
 h=once(h,'id="appReleaseIdentity">8.5.57 · Stage314 · Build 157</p>','id="appReleaseIdentity">8.5.58 · Stage315 · Build 158</p>','about release identity')
 h=once(h,'<script src="original-story-memory-engine.js" defer></script>','<script src="original-story-memory-engine.js" defer></script><script src="stage315-editorial-story-engine.js" defer></script>','engine script registration')
 ip.write_text(h,encoding='utf-8')
 dirs=[R,R/'www',R/'android-wrapper/app/src/main/assets',R/'android-wrapper/app/src/main/assets/www',R/'android-wrapper/app/src/main/assets-runtime/www']
 for d in dirs:
  if not d.is_dir():raise SystemExit('Missing runtime mirror: '+str(d))
  for src in [app,ip,p287,p288,engine]:
   dst=d/src.name
   if src.resolve()!=dst.resolve():shutil.copy2(src,dst)
 mpaths=[R/'BUILD_MANIFEST.json',R/'www/BUILD_MANIFEST.json',R/'android-wrapper/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets/www/BUILD_MANIFEST.json',R/'android-wrapper/app/src/main/assets-runtime/www/BUILD_MANIFEST.json']
 m=json.loads(mpaths[0].read_text(encoding='utf-8'))
 if m.get('stage')!=314 or m.get('version')!='8.5.57' or m.get('android',{}).get('version_code')!=157 or m.get('android',{}).get('application_id')!='com.songdna.studio':raise SystemExit('Canonical Stage314 manifest or Android identity mismatch')
 m['stage']=315;m['version']='8.5.58';m['phase_label']='Stage315 editorial story diversity and alternating love/non-love cycle';m['render_target']='Stage315 client-side editorial story selector and prompt integration. Render backend, API routes, secrets and deployment settings remain unchanged.';a=m['android'];a.update({'version_code':158,'version_name':'8.5.58','target_version_name':'8.5.58','configured_version_name':'8.5.58'})
 for q in mpaths:q.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 gp=R/'android-wrapper/app/build.gradle.kts';g=gp.read_text(encoding='utf-8')
 if 'versionCode = 157' not in g or 'versionName = "8.5.57"' not in g:raise SystemExit('Gradle source is not Stage314 / 157')
 gp.write_text(g.replace('versionCode = 157','versionCode = 158',1).replace('versionName = "8.5.57"','versionName = "8.5.58"',1),encoding='utf-8')
 package={'package_stage':315,'application_version':'8.5.58','android_version_code':158,'application_id':'com.songdna.studio','source_base':{'stage':314,'workflow_run_id':49668763014,'artifact_id':16940531663,'source_zip_sha256':'4f8a9cfb917a39e8810f555f44acbe0b6c34daf9d22226dea58e8736577d7185'},'editorial_story_architecture':{'area_count':64,'love_area_count':32,'non_love_area_count':32,'rotation':'strict alternating love/non-love; commit only after successful lyric delivery','selection':'creative territory plus multi-axis novelty selector; Gemini originates actual story in same response','memory':'64 compact category selections for full 32+32 deck rotation; compare the latest 30 semantic combinations and send only the latest 8 category summaries','custom_story':'authoritative; classified and recorded; next automatic category is its opposite','extra_story_api_calls':0,'local_story_generator':False},'prompt_architecture':{'single_story_design_instruction':True,'duplicate_story_origin_instructions_removed':True,'primary_genre_recipes_preserved':True,'stage285_natural_language_standard_preserved':True},'render_deployment':{'changed':False,'deployed':False}}
 (R/'BUILD_PACKAGE_MANIFEST_STAGE315.json').write_text(json.dumps(package,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 for d in dirs:
  (d/'BUILD_PACKAGE_MANIFEST_STAGE315.json').write_text(json.dumps(package,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print('PASS Stage315 patch applied; five runtime mirrors synchronized.')
if __name__=='__main__':main()
