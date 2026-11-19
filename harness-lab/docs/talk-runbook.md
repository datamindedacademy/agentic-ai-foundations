# Talk runbook

Two terminals: **T2** proxy, **T3** Claude / J5 (both from `harness-lab/`). Viewer: <http://127.0.0.1:8082>.

## Before the talk

Put the workshop key (`sk-or-...`) in `.env` as `ANTHROPIC_API_KEY`, so it never appears on screen. Everything else below is set inline, and inline wins over `.env`.

```bash
mkdir -p /tmp/claude-demo
```

## 1. Show Claude

T3:

```bash
cd /tmp/claude-demo && claude
```

Say "hi".

## 2. It's just HTTP

T3, the raw API, no harness at all:

```bash
curl -s https://openrouter.ai/api/v1/messages -H 'content-type: application/json' \
  -H "x-api-key: $(grep ^ANTHROPIC_API_KEY .env | cut -d= -f2 | cut -d' ' -f1)" \
  -d '{"model":"qwen/qwen3.5-9b","max_tokens":100,"messages":[{"role":"user","content":"hi"}]}'
```

Note the `usage`: a handful of input tokens for "hi".

## 3. Proxy between Claude and Anthropic

T2:

```bash
UPSTREAM=https://api.anthropic.com proxy/start.sh
```

T3:

```bash
cd /tmp/claude-demo && ANTHROPIC_BASE_URL=http://127.0.0.1:8080 DISABLE_TELEMETRY=1 DISABLE_ERROR_REPORTING=1 claude
```

Say "hi", then go through the viewer: session-title call, size of `system` + `tools`, `<system-reminder>`, `cache_control`, `usage`.
Don't open request headers in mitmweb (:8081): it shows your login token.

## 4. J5, our mini agent

Restart T2 (Ctrl-C) in front of OpenRouter; `cd` T3 back to `harness-lab/`.

T2:

```bash
proxy/start.sh
```

T3:

```bash
uv run --project agent python agent/mini/j5_00_vanilla.py
```

No proxy (straight to OpenRouter; nothing shows in the viewer):

```bash
ANTHROPIC_BASE_URL=https://openrouter.ai/api uv run --project agent python agent/mini/j5_00_vanilla.py
```

Swap in `MODEL_ID=anthropic/claude-haiku-5.5` for a contrast. Use `j5_02_tools.py` instead of `j5_00_vanilla.py` to show tool calls, and `maxi` instead of `mini` for logging and token counts.
