# Stage254 — Lyrics Prompt Ownership

## Decision

The active client-side Lyrics composer (Stage288) is the single owner of songwriting craft guidance: natural language, story progression, primary-genre writing, rhyme, hook, prosody, meaningful detail and final editorial review.

The Stage253 backend owns only the API task contract and role boundary for `/api/lyrics`. It must not repeat or compete with the client's editorial checklist.

## Backend task contract

The Lyrics system instruction now:
- identifies the request as finished lyric generation;
- delegates creative and editorial requirements to the one authoritative user prompt;
- preserves the selected language, explicit choices and requested form;
- enforces the response boundary (title + lyrics only; no analysis, score, Styles text or extra fields).

It deliberately no longer duplicates the detailed writing rules already composed by Stage288.

## Separate tasks remain separate

- `story-plan` remains a distinct optional endpoint with its own story-plan schema and instructions. It is not part of the normal Stage320 one-request Lyrics path.
- `lyrics-audit` remains a separate reviewer task. Review criteria are not generation instructions.
- `style` remains a separate sound/production task.
- `command` remains a structured command parser.

## Safety and deployment

This is a source-only backend change. It does not deploy to Render or change the active service. The Render service remains on its configured Stage253 branch until a deployment is explicitly approved.

## Verification

The backend test now verifies that the Lyrics system instruction is compact and does not reintroduce the detailed songwriting rules owned by Stage288. Existing story-plan and audit tests remain unchanged.
