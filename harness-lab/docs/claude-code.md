# Claude Code through the proxy

Once J5 makes sense, look at a production harness. Claude Code reads `ANTHROPIC_BASE_URL` too, so the same reverse proxy works. Run it in a throwaway folder.

## Against Anthropic (your normal login)

```bash
# terminal 1
UPSTREAM=https://api.anthropic.com proxy/start.sh

# terminal 2, in a throwaway folder
ANTHROPIC_BASE_URL=http://127.0.0.1:8080 DISABLE_TELEMETRY=1 DISABLE_ERROR_REPORTING=1 claude
```

## Against an OpenRouter model (workshop key)

```bash
# terminal 1
proxy/start.sh

# terminal 2, in a throwaway folder
ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api ANTHROPIC_AUTH_TOKEN=sk-or-v1-... ANTHROPIC_API_KEY= \
  DISABLE_TELEMETRY=1 DISABLE_ERROR_REPORTING=1 claude --model anthropic/claude-haiku-5.5
```

`ANTHROPIC_API_KEY=` (empty) stops Claude Code from preferring a key in your environment over the token. A small model such as `qwen/qwen3.5-9b` works too, but it has to read tens of thousands of tokens of system prompt and tools before every answer. That alone tells you something about harness design.

`proxy/start.sh` sets the stream flags Claude Code needs: it streams its responses, and without them it breaks (see [proxy/README.md](../proxy/README.md#why-those-flags)).

## What to look for

- The hidden **session title** call to a small model, sent before your first answer arrives.
- The size of `system` and `tools`, compared with J5's single-sentence system prompt.
- `<system-reminder>` blocks injected into **user** messages: date, IDE selection, available skills.
- `cache_control` markers. Claude Code asks the server to cache the stable prefix so it doesn't pay for it on every turn.
- `count_tokens` calls, and how `usage.input_tokens` grows turn after turn.

If you don't have Claude Code, the scrubbed samples in [`proxy/captures/`](../proxy/captures/) show the same things.
