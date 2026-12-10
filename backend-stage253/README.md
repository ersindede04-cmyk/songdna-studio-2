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
- GitHub Actions run 48596874755: SUCCESS on Node.js 22.23.5.
- `npm run check`: PASS; `npm test`: 6/6 PASS, 0 FAIL (local Gemini mock only).
- No production deployment has been performed.
- Tests use a local mock of Gemini; they do not contact Google.
- The complete Stage252 client source archive still needs recovery so the actual client request/response contract can be compared before calling compatibility complete.
- Do not provision the new Render service, add secrets, send live Gemini requests, redirect app traffic, or change the old service without explicit user approval.
