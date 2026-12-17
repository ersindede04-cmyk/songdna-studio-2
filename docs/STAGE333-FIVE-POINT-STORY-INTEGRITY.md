# Stage333 — Five-point story integrity + complete linewise editorial review

## Base and release
- Stage330: complete source-verified line-by-line editorial ledgers and calibrated specialist scores.
- Stage331: selected story cues delivered into the existing Lyrics prompt.
- Stage332: 32-song alternating theme cycle protected by regression tests.
- Target: MelodiDNA 8.5.74 / Android versionCode 174.

## Five story checks
The existing Stage288 generation prompt and existing LYRICMIND audit prompt now check:
1. **Opening event:** what concrete event or change starts the story?
2. **Conflict:** who wants what, and what or who blocks them?
3. **Development:** what new fact, action or pressure changes the situation?
4. **Decision reason:** why does the protagonist make this choice now?
5. **Outcome:** what consequence follows, or what clear final position completes an intentional open ending?

The checks assess what the lyrics communicate, not just what the story seed contains. An unresolved ending is valid; a happy ending is not required. Portraits, dance vocals and non-narrative emotional pieces are exempt from forced plot requirements. User facts remain authoritative.

## Existing review architecture preserved
- Stage330 LYRICMIND, Gemini Independent Review, Music Fit and selected Cultural DNA Fit line ledgers remain in place.
- Each nonblank source line must be accounted for with exact source text before the relevant specialist score can be issued.
- Independent Review inherits the five-point story criteria but remains independent of LYRICMIND findings.
- No new engine, Gemini request, API endpoint, delivery gate or automatic full-song rewrite.
- Stage331 story cues remain subordinate to the dominant premise.
- Stage332's 32-song sequence remains 16 love + 16 non-love, alternating throughout.

## Validation
CI verifies both source artifacts by SHA-256, merges the Stage330 linewise implementation with the Stage331 prompt/story engine, runs the Stage320–Stage333 regression suite and builds an Android Debug APK.

Passing automated tests establish source integration and contract consistency, not live lyric-quality improvement. Matched live Gemini generations across both theme categories and the selected genres remain required before claiming a measurable quality gain. Physical-device installation is not claimed unless separately tested.
