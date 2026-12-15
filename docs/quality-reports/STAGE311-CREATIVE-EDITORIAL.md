# MelodiDNA Stage311 — Scene-First Creative Editorial and Fresh Detail Memory

## Purpose
Stage311 keeps the existing Stage302/Stage310 story architecture and restores the successful Stage270 scene-first writing direction. It does not introduce a new planner, another Gemini request, a new backend endpoint, a generation gate or automatic full-song rewriting.

## What changes
1. **Human action before props.** The existing coherent event/relationship/conflict/choice/outcome arc is retained. Each automatic concept now receives one event-aligned human action as a concrete scene entrance. The recent-history similarity score also considers that action, so repeated behaviour is not disguised by changing the object or location.
2. **Fresh optional details.** The former fixed 26-motif detector is replaced by a 90-item detail vocabulary spanning music/art, travel, sport, craft, education, home life, public life, digital life, nature and everyday use. Two different-category ideas are offered as optional creative sparks; Gemini may use zero or one. They are not a required checklist and are never allowed to displace a coherent human story.
3. **Learning from successful lyrics.** The existing Stage302 local memory records which suggestions were offered and which known details actually appeared in successfully delivered automatic lyrics. Turkish inflected forms are recognized with a lightweight suffix-aware matcher. The last 16 successful songs provide a soft cooldown for both suggestions and used details. Existing Stage302 lyrics already stored on the device are scanned to seed the new detail memory. No item is banned, and the existing on-device story memory is not cleared.
4. **Natural-language editorial.** The same existing lyrics request receives a compact Stage311 directive: simple, clear, everyday language in the selected song language; believable speech; no forced rhyme, abstract filler or decorative object lists. Natural language rules are not Turkish-only; Turkish suffix and idiom checks remain within the selected-language quality guidance.
5. **Existing product rules remain.** The 16 love + 16 non-love rotation, Stage310 coherent arc bundles, primary Music DNA, native-language prosody, user story priority, Styles + Lyrics output, advisory scoring and user-selected passage editing remain intact.

## Prompt and runtime path
The existing automatic route passes stage302Concept.writerDirective alongside the complete story brief into makeLyricsPrompt. Stage287 includes it in the structured creative input. The existing /api/lyrics request is retained; no new planner or Gemini/API call is added. User-written story requests keep priority and are not overridden by automatic story details.

## Verification
- 500 generated concepts checked for coherent Stage310 arcs, complete scene actions and story briefs at or below 1,400 characters.
- 90 optional details and 48 event-aligned human action cues are available in the runtime.
- Turkish inflected object/detail forms are checked against actual lyric text; unrelated text must not create a match.
- Successful-song memory tests confirm that offered details are not repeated within the 16-song soft cooldown window.
- Legacy Stage302 lyric signatures are scanned to seed the new detail cooldown after upgrade.
- Existing Stage310 story-integrity tests are retained, including all 16 love cards, non-love alignment, coherent arcs, prompt limits and one existing lyrics request.
- Runtime mirrors and six release manifests must remain byte-identical.
- Android identity: com.songdna.studio, version 8.5.54, versionCode 154.

## Evidence boundary
Automated tests verify code paths, prompt delivery, memory behaviour, story-concept integrity and packaging. They do **not** prove that Gemini's generated lyrics have become artistically stronger. That requires real matched lyric generations across genres, blind editorial scoring and review of naturalness, originality, chorus quality and story credibility. No Render/backend/production deployment or physical-device installation is claimed by this report.
