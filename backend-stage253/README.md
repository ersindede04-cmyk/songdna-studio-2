# MelodiDNA Parallel Backend (Stage253)

Independent backend candidate. It does not modify or replace the existing `songdna-ai-api` Render service.

## Render configuration (when separately approved)
- Root directory: `backend-stage253`
- Runtime: Node.js 22.x
- Build command: `npm install`
- Start command: `npm start`
- Health check: `/health`

## Environment variables
Required:
- `APP_ACCESS_TOKEN` — app token, at least 12 characters.
- `GEMINI_API_KEY` — one Google Gemini Developer API key.
- `GEMINI_MODELS` — ordered list: `gemini-3.5-flash-lite,gemini-3.5-flash,gemini-3.1-flash-lite`.

Optional:
- `GEMINI_MODEL`
- `ALLOWED_ORIGIN`
- `TRUST_PROXY=true` only when the hosting proxy configuration is trusted.

Unsupported model IDs fail startup instead of being silently discarded. Secrets must only be entered in the new Render service's secret environment settings, never committed.

## HTTP contract
- `GET /health` (no auth)
- `POST /api/lyrics`
- `POST /api/style`
- `POST /api/command`
- `POST /api/lyrics-audit`
- `POST /api/story-plan`

POST body: `{ "prompt": "...", "model": "optional-model-id" }`; auth header: `X-App-Token`.

Success responses preserve Stage198 field names: `lyrics`, `style`, `command`, `audit`, or `storyPlan`, with `provider`, `model`, `fallbackUsed` and `usage`.

## Verification and status
- GitHub Actions run 48599749789: SUCCESS on Node.js 22.23.5 (commit `1665c6e049b89cb0f8f901016d64ab9a6ad8e106`).
- `npm run check`: PASS; `npm test`: 11/11 PASS, 0 FAIL (local Gemini mock only).
- The previous run 48599277209 failed only because the empty-response test mock returned an empty response for every fallback model; the mock now empties only the primary model and the fallback test passes.
- No production deployment has been performed.
- Tests use a local mock of Gemini; they do not contact Google.
- The complete Stage252 client source archive still needs recovery so the actual client request/response contract can be compared before calling compatibility complete.
- Render service creation is separately approved by the user but remains pending workspace confirmation and creation.
- The Render MCP create-service action does not expose `rootDir`; use `cd backend-stage253 && npm install` and `cd backend-stage253 && npm start` if direct creation is selected.
- Do not add secrets, send live Gemini requests, redirect app traffic, or change the old service without separate explicit approval. The old `songdna-ai-api` service and its environment variables remain untouched.
