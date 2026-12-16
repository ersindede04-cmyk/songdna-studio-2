# Stage323 — Unified Audit report reuse

## Finding

The normal generation path makes two content-generation requests (Lyrics and Styles) and then runs one automatic, read-only LYRICMIND audit. The optional Unified Creative Audit then ran four sequential reviews: LYRICMIND again, Gemini Independent Review, Cultural DNA Fit and Music Fit.

That meant a user who generated a song and then ran Unified Audit could make seven Gemini requests in total: two generation calls, one automatic audit and four more audit calls. The first audit in the unified sequence repeated the exact LYRICMIND review that had just completed.

## Stage323 change

- Reuse the automatic LYRICMIND report only when the lyrics text and serialized production context match exactly.
- Publish the reused report into Unified Creative Intelligence so consolidation still receives all four expert dimensions.
- If the automatic audit is still running, do not start another LYRICMIND request; tell the user to retry after it finishes.
- If there is no valid current report (for example, it failed or the context changed), run LYRICMIND normally.
- Continue to run Independent Review, Cultural DNA Fit and Music Fit as distinct specialist reviews.
- Show the number of new Gemini calls in the Unified Audit status.

## Expected request count

For a normal generation followed by Unified Audit after the automatic report has completed:
- Lyrics generation: 1
- Styles generation: 1
- Automatic LYRICMIND: 1
- Unified Audit: 3 new specialist calls (the existing LYRICMIND report is reused)

Expected total: 6 rather than 7. If no valid LYRICMIND report exists, the unified review still performs all four specialist calls. A language-repair retry can also add a separate Lyrics call.

## Safety and verification

The change does not remove any specialist review or alter scores. Reuse is permitted only for exact matching lyrics and context snapshots. Context changes invalidate the cache and in-flight state.

Node tests verify the reuse guard, in-flight protection, context invalidation, retained specialist calls and runtime mirror equality. Android CI must build the package. Real API call counts should be confirmed from server-side usage telemetry after an approved deployment. No Render deployment is included.
