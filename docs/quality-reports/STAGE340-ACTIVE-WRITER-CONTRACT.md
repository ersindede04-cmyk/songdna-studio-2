# Stage340 — Active Writer Contract and Causal Evidence

## Why this change exists

Stage306 human-first writing guidance and phrase-quality rules existed in the codebase, but part of that guidance was not connected to the active Gemini Lyrics prompt. The generation path could therefore receive weaker instructions than the review architecture expected.

Stage340 reconnects the rules to the prompt actually used for lyric generation and strengthens the existing editorial review prompts. It does not add another Gemini request, API endpoint, scoring layer, or full-song rewrite.

## Active writer contract

- Build from human stakes, conflict, choice and consequence.
- Objects and settings are optional. Judge them by their role in human action; do not ban objects or replace one prop with another.
- Write complete, idiomatic phrases in the selected language. In Turkish, preserve natural spoken word order, suffix harmony, case endings and lexical stress.
- Meaning and emotional truth outrank rhyme. Reject dangling syntax, invented collocations, opaque images and rhyme-led inversions.
- Verse 2 must change the situation. The chorus must carry the song's specific central conflict rather than a generic slogan.
- Preserve the selected primary genre, language and user-supplied facts.

## Causal outcome evidence

Reviewers must distinguish:
- request or proposal from approval;
- intention or promise from completed action;
- submission of a document from a confirmed institutional decision;
- a hoped-for result from an outcome demonstrated by the lyric.

If the story does not provide the causal bridge, the ending must remain honestly open. The system must not invent a successful resolution to make the song feel complete.

## Editorial architecture preserved

- LYRICMIND, Gemini Story Editor, Cultural DNA Fit and Music Fit retain independent scores.
- No averaging or composite score is introduced.
- Final Gemini remains a non-scoring evidence and conflict adjudicator.
- A phrase correction still triggers a complete re-audit.
- The existing two-touch phrase editor is preserved.
- Low scores flag defects; they do not block initial lyric delivery.

## Release and scope

- Stage: 340
- Version: 8.5.81
- Android versionCode: 181
- Package: com.songdna.studio
- Render deployment: none
