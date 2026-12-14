# MelodiDNA Stage252 Backend

Independent Stage252 backend for the MelodiDNA quality-first development track. This source is self-contained and does not use the cancelled Stage198 deployment.

## Current Render service

- Service: `melodidna-parallel-api`
- URL: https://melodidna-parallel-api.onrender.com
- Runtime: Node.js 22.x
- Root directory: `backend-stage252`
- Build command: `cd backend-stage252 && npm install`
- Start command: `cd backend-stage252 && npm start`
- Health check: `/health`
- Auto-deploy: disabled

The existing Render service must be switched to this Stage252 branch before this source is considered active. The deployed service is live on commit `2641a03843baed4dda8c12dc70deee3c53711e9b` (deployment `dep-dcdfa32fngtc73ekemtg`). This branch is a prepared Stage252 backend source. It is not live until the existing Render service is explicitly pointed to this branch and a deploy is verified. Do not treat source CI success as live Gemini/Render verification.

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

Success responses preserve the current client-facing field names: `lyrics`, `style`, `command`, `audit`, or `storyPlan`, with `provider`, `model`, `fallbackUsed` and `usage`.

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
- End-to-end compatibility with the installed Stage252 APK still requires a verified live health check and an authenticated API smoke test after the Render switch.
- Updated source has not been deployed to the existing parallel Render service; no new live Gemini test or APK/device test has been performed.
- `songdna-ai-api` is not a Stage252 dependency. Its continued presence in the Render workspace is a separate cleanup item; do not route Stage252 app traffic to it.
