# MelodiDNA 8.5.9 — Stage265 Adaptive Songwriter System

Base: Stage264 / 8.5.8 / versionCode 107  
Target: Stage265 / 8.5.9 / versionCode 108  
Branch: stage265-adaptive-songwriter-system  
Backend: preserve Render Stage252; no backend source or environment change  
Android identity: preserve com.songdna.studio  
Generation: one existing lyrics request; Styles + Lyrics contract unchanged

Stage264 consolidated static craft principles. The 8.5.8 six-sample evaluation still showed weak Turkish naturalness and originality. Stage265 adapts writing priorities to the actual song intent and form instead of adding another universal checklist.

## Runtime design
1. Human-intent architecture privately recognises causal story, portrait, vignette, confession, dialogue/duet, memory, celebration/dance, comedy/irony, protest/social observation or a hybrid. Causal event logic is used only when the form needs it. Other forms progress through revelation, emotional turns, contrast, energy, voice or perspective.
2. Adaptive songwriter/editor selects two leading craft strengths for the brief from artistic unity, story, voice, emotional credibility, atmosphere, imagery, wordcraft, humour, tension, section development, hook and prosody. Other qualities remain guardrails, not competing quotas.

The system protects native-language syntax, image coherence, motivated atmosphere, form-specific progression and natural prosody. Rhyme is subordinate to meaning and grammar. One editorial pass checks the draft; it does not add a second generation request, block output or automatically rewrite the whole song.

## Preserved
- No new API route, Gemini call, planner call, score gate or auto-rewrite.
- No backend/Render Stage252 changes.
- No Android package/applicationId change.
- No change to Styles + Lyrics output contract or primary Music DNA selection.
- No requirement that every song contain a plot, sensory inventory, metaphor, twist or conventional narrative.

## Validation and limits
- Five runtime app.js mirrors byte-identical.
- Node syntax check and focused Stage265 regression test pass.
- Full historical suite recorded separately; legacy tests may contain superseded prompt-name assertions.
- Android Debug APK built with Gradle 8.9 and package/version verified.
- APK and source ZIP receive SHA-256 manifests.
- Build success proves wiring and packaging, not lyric quality.
- Next quality decision requires blind paired first-draft comparison using the 14-dimension rubric and six same-brief tests. No artistic-quality improvement is claimed before independent review.

Rollback: Stage264 branch stage264-evidence-based-songwriter, commit 49781be256e3de9a9f8ca93ee61a13655a06a764. Render Stage252 remains untouched.
