# Stage331 — Story Cue Delivery Repair

**Base:** verified Stage329 / 8.5.72 / versionCode 172 source artifact  
**Target:** 8.5.73 / versionCode 173  
**Scope:** One targeted repair inside the existing Stage288 STORY CAUSE section.

## 1. Confirmed runtime finding

The Stage329 APK's exact source artifact was downloaded and inspected. The production path is:

1. Stage315 selects an automatic story area and a set of axes: event, relationship, conflict, choice, POV, character arc, atmosphere, ending, mechanism, narrative mode, emotional register and dramatic movement.
2. Stage315 creates a detailed `writerBrief` that explicitly establishes the five story questions and says optional cues must remain subordinate to the dominant premise.
3. Stage321's active Stage288 prompt builder reads `editorialStory.storyBlueprint`, but its `storySeed` includes only the mechanism premise, area, narrative mode and emotional register.
4. The selected event, relationship, conflict, choice, POV, arc and ending axes are therefore available in the runtime context and stored after successful generation, but are not all passed to the current Gemini Lyrics prompt. The detailed Stage315 `writerBrief` is not included in the final Stage288 prompt.

This is a verified prompt-data omission. It does not by itself prove that it caused every recent quality regression, but it is a concrete gap between the existing story design and the information Gemini receives.

## 2. Minimal repair

Pass six compact, already-selected Stage315 cues into the existing Stage288 `STORY CAUSE` seed:
- event
- relationship
- conflict
- point of view
- choice
- ending

Character arc and dramatic movement remain part of the existing local story-selection/memory data, but are not serialized as separate prompt fields. The premise, selected event/choice/ending and existing progression instruction already give Gemini the necessary progression context; omitting the redundant fields protects the compact prompt budget.

Keep the dominant premise authoritative. The existing STORY CAUSE instruction explicitly says cues are optional, subordinate to the premise, and mismatched cues must be ignored. The five-question story standard remains in the same section.

## 3. Explicitly unchanged

- No new prompt layer or prompt owner.
- No new Gemini request, retry, story engine, API or backend change.
- No automatic full-song rewrite or score gate.
- No changes to language naturalness, genre recipes, primary Music DNA, Styles, memory storage or UI.
- No Render deployment.
- The change is limited to the data already selected by Stage315 and its delivery to the existing prompt.

## 4. Validation

The Stage331 regression test checks that each of the six selected core cues reaches the actual Stage288 prompt, that optional cues remain subordinate to the premise, that user-provided stories do not receive an automatic seed, and that all five WebView prompt copies and the release identity are synchronized. The prompt remains below the existing 5,000-character regression ceiling.

Technical tests and a debug APK establish integration integrity only. A matched live lyric comparison is still required before claiming a quality improvement.


## 5. Build and regression result

- Stage320–331 regression suite: **78 tests passed, 0 failed**.
- Five runtime mirrors and Stage331 release identity: passed.
- Android Debug APK built successfully: **8.5.73 / versionCode 173 / package `com.songdna.studio`**.
- APK SHA-256: `0864f86e0ea25179231a39222b7612cc13b09c0d5036bea50ce5464991f2a831`.
- Source ZIP SHA-256: `730526953f644703a7cd3227535e4b4ade000f15fc8fcebdb04675da08cc0169`.

This is an experimental test APK. No production deployment or live Gemini quality claim is made. The next acceptance step is matched lyric generation using the same prompts and Music DNA before and after this patch.
