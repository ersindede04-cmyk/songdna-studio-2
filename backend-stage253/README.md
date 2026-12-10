# MelodiDNA Parallel Backend — Stage253

Independent backend for the MelodiDNA quality-first development track. It does not modify or replace the legacy `songdna-ai-api` Render service.

## Current Render service

- Service: `melodidna-parallel-api`
- URL: https://melodidna-parallel-api.onrender.com
- Runtime: Node.js 22.x
- Root directory: `backend-stage253`
- Build command: `cd backend-stage253 && npm install`
- Start command: `cd backend-stage253 && npm start`
- Health check: `/health`
- Auto-deploy: disabled

The Render service is already running a previously deployed Stage253 baseline. The deployed service is live on commit `2641a03843baed4dda8c12dc70deee3c53711e9b` (deployment `dep-dcdfa32fngtc73ekemtg`). The newer source prompt changes in this branch, including the continuity/structural-originality update, have **not** yet been deployed. Do not treat source CI success as live Gemini/Render verification.

## Environment variables

Required:
- `APP_ACCESS_TOKEN` — app token, at least 12 characters.
- `GEMINI_API_KEY` — Google Gemini Developer API key.
- `GEMINI_MODELS` — ordered model list, for example `gemini-3.5-flash-lite,gemini-3.5-flash,gemini-3.1-flash-lite`.

Optional:
- `GEMINI_MODEL`
- `ALLOWED_ORIGIN`

Secrets belong only in the Render service's secret environment settings; never commit or paste their values into source control or chat. Unsupported model IDs fail startup instead of being silently discarded.

## HTTP contract

- `GET /health` (no auth)
- `POST /api/lyrics`
- `POST /api/style`
- `POST /api/command`
- `POST /api/lyrics-audit`
- `POST /api/story-plan`

POST body: `{ "prompt": "...", "model": "optional-model-id" }`; auth header: `X-App-Token`.

Success responses preserve the Stage198-compatible field names: `lyrics`, `style`, `command`, `audit`, or `storyPlan`, with `provider`, `model`, `fallbackUsed` and `usage`.

## Story-first quality module

`quality-prompts.js` centralizes task-specific instructions for:
- Causal, original story plans with protagonist, goal, inciting event, conflict, turning point and earned ending.
- Human-sounding, idiomatic lyrics that preserve the approved/user story and advance it across song sections.
- Natural singability, language-specific phrasing, syllable density, stress, BPM and primary Music DNA fit.
- Avoiding forced rhyme, filler, clichés, slogan hooks, advertising jingles and default children-song patterns.
- Audit-only review of story fidelity, originality, natural language, singability and DNA fit.
- Continuity canon across sections (character identity, relationships, narrator knowledge, chronology, causality, object ownership and ending state).
- Structural originality checks against prior-story context (character role, central dilemma, turning-point mechanism and ending function), not just repeated words or scenery.
- Emotional progression across sections and evidence-based continuity findings when requested by the caller's audit schema.

The lyrics prompt additionally rejects rhyming-prose, formulaic couplets, mechanically symmetrical lines and unrequested sections; it favours credible human point of view, emotional subtext and musical compression. The audit prompt scores dimensions independently and requires evidence for Music Fit only from musical facts actually supplied. The server also validates the story plan's `themeType` as `love` or `non-love`. The inspected Android client does not call `/api/story-plan`; it owns its 32-slot story cycle and uses `/api/lyrics` plus `/api/lyrics-audit`.

## Verification and status

- Latest story-first source verification: GitHub Actions run `48620750256`, SUCCESS.
- Commit tested: `bcb58cc661002b67ef2326b987c3a6a93a6239ac`.
- Node.js 22.23.5; `npm run check`: PASS; `npm test`: 14/14 PASS, 0 FAIL.
- Tests use a local Gemini mock and do not contact Google.
- QA reports: `../QA_REPORT_STAGE253_STORY_FIRST_PROMPTS_TR.md` and `../STAGE252_APK_STORY_PIPELINE_STATIC_AUDIT_TR.md`.
- The exact Stage252 client source archive still needs recovery/inspection before end-to-end client compatibility can be claimed.
- Updated source has not been deployed to the existing parallel Render service; no new live Gemini test or APK/device test has been performed.
- The legacy `songdna-ai-api` service and its environment variables remain untouched. Keep its rollback path intact.
