from pathlib import Path
import sys

root=Path(sys.argv[1]).resolve()
path=root/'lyrics-coherence-engine.js'
s=path.read_text(encoding='utf-8')
if 'STORY-BOUND ONE-PHRASE REPAIR' in s:
    raise SystemExit('Stage345 story-bound prompt patch is already applied')

def replace_once(old,new,label):
    global s
    if s.count(old)!=1:
        raise SystemExit(label+' anchor count: '+str(s.count(old)))
    s=s.replace(old,new)

replace_once(
"  const protectedPhrases=protectedAdlibPhrases(c).slice(0,20);",
"  const protectedPhrases=protectedAdlibPhrases(c).slice(0,20);\\n  const storyAnchors={userRequest:c.userStoryRequest||c.notes||'',theme:c.songTheme||c.theme||'',topic:c.creativeTopic||'',storyEvent:c.creativeStory||'',narrativeForm:c.creativeNarrative||'',mood:c.creativeMood||c.emotionProfile?.label||c.emotion||'',atmosphere:c.creativeAtmosphere||'',narrator:c.narrator||'',approvedPlan:c.editorialStory?.storyBlueprint||c.approvedStoryPlan||c.autoStorySeed?.approvedPlan||null};",
"focused correction story anchors")
replace_once(
"Song theme/topic: \${c.songTheme||''} / \${c.theme||''}\\nProtected user/catalog vocal phrases",
"Song theme/topic: \${c.songTheme||''} / \${c.theme||''}\\nAUTHORITATIVE STORY ANCHORS (do not replace or drift from these): \${JSON.stringify(storyAnchors)}\\nProtected user/catalog vocal phrases",
"focused correction topic anchors")
replace_once(
"Local excerpt for context only:\\n\${excerpt}\\n\\nReturn JSON only:",
"Local excerpt for immediate syntax/flow context:\\n\${excerpt}\\n\\nCOMPLETE SONG CONTEXT (read-only; preserve topic, characters, events, cause/effect and emotional direction):\\n\${numberedLyricsSource(lyrics)}\\n\\nREPLACEMENT RELEVANCE CONTRACT — MANDATORY: repair only the exact verified issue; preserve the same subject, story, narrator, point of view, tense, chronology, conflict, emotional direction and genre. Do not introduce unrelated people, events, locations, objects, metaphors, accusations, promises, decisions or outcomes. The replacement must fit the original sentence and adjacent lines. If no safe on-topic replacement exists, return the original phrase unchanged rather than inventing a suggestion.\\n\\nReturn JSON only:",
"focused correction full-song contract")
replace_once(
"For every issue, cite an exact quote and physical line number, concise story-specific reason, severity/confidence and one optional localized repair only when safe. Do not rewrite the whole song.",
"For every issue, cite an exact quote and physical line number, concise story-specific reason, severity/confidence and one optional localized repair only when safe. Do not rewrite the whole song. Any suggested_replacement must repair that exact story issue without changing the approved premise, protagonist, relationship, event, conflict, point of view, chronology or outcome. It must fit the original line and adjacent lines. Never introduce an unrelated person, setting, object, metaphor, claim or plot event. If a safe on-topic repair is not clear, leave suggested_replacement empty.",
"independent story reviewer contract")
replace_once(
"Suggested replacement must change only the quoted phrase, preserve meaning, narrator, tense, local context, rhyme/sound and approximate syllable flow.",
"Suggested replacement must change only the quoted phrase, preserve meaning, narrator, tense, local context, rhyme/sound and approximate syllable flow. It must also preserve the complete song topic, approved story anchors, same referents, cause/effect, point of view and emotional direction; inspect the complete lyrics before suggesting it. Do not introduce unrelated objects, scenes, people, metaphors or plot developments. If no on-topic repair is safe, leave suggested_replacement empty.",
"LYRICMIND replacement contract")
replace_once(
"const c=context||{};const contextSummary={language:c.languageLabel||c.language||'',genre:c.style||c.dna||'',theme:c.songTheme||c.theme||'',storyPlan:c.autoStorySeed?.approvedPlan||c.approvedStoryPlan||null,narrator:c.narrator||'',mood:c.emotionProfile?.label||c.emotion||'',protectedPhrases:protectedAdlibPhrases(c).slice(0,20)};",
"const c=context||{};const contextSummary={language:c.languageLabel||c.language||'',genre:c.style||c.dna||'',userStoryRequest:c.userStoryRequest||c.notes||'',theme:c.songTheme||c.theme||'',topic:c.creativeTopic||'',storyEvent:c.creativeStory||'',narrativeForm:c.creativeNarrative||'',approvedStoryPlan:c.editorialStory?.storyBlueprint||c.autoStorySeed?.approvedPlan||c.approvedStoryPlan||null,narrator:c.narrator||'',mood:c.creativeMood||c.emotionProfile?.label||c.emotion||'',atmosphere:c.creativeAtmosphere||'',protectedPhrases:protectedAdlibPhrases(c).slice(0,20)};",
"automatic correction story context")
replace_once(
"Only the following target lines may be changed. Previous/next lines are context only and MUST remain unchanged. Preserve narrator, characters, events, chronology, point of view, tense, emotion, language, genre identity and song structure.",
"Only the following target lines may be changed. Previous/next lines are context only and MUST remain unchanged. The complete original song is supplied below as read-only context. Preserve the exact user topic and approved story plan, narrator, characters/relationships, triggering event, conflict, chronology, point of view, tense, emotional direction, language, genre identity and song structure. Every edit must fix a verified issue in the same story; do not replace the topic or introduce unrelated people, events, settings, objects, metaphors, claims or outcomes. A line must remain coherent with the full song and adjacent lines. If a safe on-topic repair is not clear, omit that edit.",
"automatic correction topic contract")
replace_once(
"TARGETS (line numbers refer to the original complete lyrics):\\n\${JSON.stringify(excerpts)}\\n\\nReturn JSON only:",
"TARGETS (line numbers refer to the original complete lyrics):\\n\${JSON.stringify(excerpts)}\\n\\nCOMPLETE SONG CONTEXT (read-only; no non-target line may be edited):\\n\${numberedLyricsSource(lyrics)}\\n\\nReturn JSON only:",
"automatic correction full-song context")
s=s.replace("version:'2.1-stage337-compact-adjudication'","version:'2.2-stage345-story-bound-repairs'")
path.write_text(s,encoding='utf-8')
print('PASS Stage345 story-bound correction guidance applied')
