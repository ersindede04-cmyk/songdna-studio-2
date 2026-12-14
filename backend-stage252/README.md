# MelodiDNA Stage252 Backend

Standalone Stage252 backend for the MelodiDNA quality-first development track. The Stage252 service runs from the dedicated `backend-stage252` directory.

## Render configuration

Existing service to repoint: `melodidna-parallel-api`

Dashboard: https://dashboard.render.com/web/srv-dcddva0m7kps73beckog  
Service URL: https://melodidna-parallel-api.onrender.com

**Current observed settings (2026-12-14):**
- Branch: `stage253-parallel-backend`
- Root directory: repository root (blank)
- Build command: `cd backend-stage253 && npm install`
- Start command: `cd backend-stage253 && npm start`

These settings are not the Stage252 target. The service has not yet been switched to this branch.

**Required Stage252 settings:**
- Branch: `stage252-render-backend`
- Root directory: repository root (blank)
- Build command: `cd backend-stage252 && npm install`
- Start command: `cd backend-stage252 && npm start`
- Health check path: `/health`
- Runtime: Node.js 22.x
- Keep auto-deploy disabled until the first Stage252 deployment is verified.

The Render service must be switched to the target settings above and manually deployed. A source-code test does not prove the live service has changed.

## Environment variables

The existing service already has these variable names configured:
- `APP_ACCESS_TOKEN`
- `GEMINI_API_KEY`
- `GEMINI_MODELS`
- `NODE_VERSION`

Only names were inspected; secret values were not read. Keep the existing secret values in Render. Do not paste them into source control or chat.

Expected ordered model list:
`gemini-3.5-flash-lite,gemini-3.5-flash,gemini-3.1-flash-lite`

Unsupported model IDs fail startup rather than being silently discarded.

## HTTP contract

- `GET /health` — public health response; identifies `stage: 252`.
- `POST /api/lyrics`
- `POST /api/style`
- `POST /api/command`
- `POST /api/lyrics-audit`
- `POST /api/story-plan`

POST body: `{ "prompt": "...", "model": "optional-model-id" }`  
Authentication header: `X-App-Token`

Successful responses preserve the established client-facing fields: `lyrics`, `style`, `command`, `audit`, or `storyPlan`, together with `provider`, `model`, `fallbackUsed`, and `usage`.

## Quality safeguards

`quality-prompts.js` centralizes task-specific instructions for:
- Causal, original story plans with a protagonist, goal, inciting event, meaningful conflict, turning point, and earned ending.
- Human-sounding, idiomatic lyrics that preserve the approved/user story and advance it across song sections.
- Natural singability, language-specific phrasing, syllable density, stress, BPM, and primary Music DNA fit.
- Avoiding forced rhyme, filler, clichés, slogan hooks, advertising jingles, and default children-song patterns.
- Audit-only review of story fidelity, originality, natural language, singability, and DNA fit.
- Continuity across character identity, relationships, narrator knowledge, chronology, causality, object ownership, and ending state.
- Structural originality checks against prior-story context, not merely repeated words or scenery.
- Independent audit dimensions; Music Fit must be based only on musical evidence actually supplied.

The existing per-genre prompt rules are carried over unchanged in this backend source. The story-diversity selector remains a separate, isolated module until integration tests demonstrate that existing lyric quality is preserved.

## Verification

- Latest Stage252 backend CI run: `49270134612` — SUCCESS (14/14 tests, 0 failures).
- Node.js 22.23.5.
- `npm run check`: PASS.
- `npm test`: 14/14 PASS, 0 FAIL.
- The health test asserts `stage: 252` and `MelodiDNA Stage252 API`.
- Tests use a local Gemini mock; they do not contact Google or the live Render service.
- Isolated Stage252 story-diversity CI run: `49265743206` — SUCCESS.
- Live Stage252 Render health check, authenticated API smoke test, real Gemini request, installed-APK compatibility, and physical-device tests remain NOT TESTED until the Render service is switched and deployed.
