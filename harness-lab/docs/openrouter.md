# The model: OpenRouter

The harness module runs every model through [OpenRouter](https://openrouter.ai). OpenRouter speaks the same Messages API as Anthropic, so J5 (and Claude Code) work unchanged: only the base URL, the key and the model id differ.

You get a **workshop key** from the trainer: capped at a small budget, limited to the models below, and switched off after the session. Organisers: see [openrouter-setup.md](openrouter-setup.md).

## Configure

In `.env` (copied from [`.env.example`](../.env.example)):

```env
ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api
ANTHROPIC_API_KEY=sk-or-v1-...
MODEL_ID=qwen/qwen3.5-9b
```

Note the `/api` at the end: OpenRouter's Messages API lives under `https://openrouter.ai/api`, and the proxy forwards the path as is.

In Codespaces you can skip editing `.env` for the key: add a [Codespaces secret](https://docs.github.com/en/codespaces/managing-your-codespaces/managing-your-account-specific-secrets-for-github-codespaces) named `ANTHROPIC_API_KEY` for this repository. Shell variables win over `.env`.

Then start the proxy, which points at `https://openrouter.ai` by default:

```bash
proxy/start.sh
```

## Workshop models

| `MODEL_ID` | Why | Price per million tokens (in / out) |
|---|---|---|
| `qwen/qwen3.5-9b` | **Default.** Small and cheap, good enough for the labs | $0.10 / $0.15 |
| `anthropic/claude-haiku-5.5` | Compare with a Claude model | $0.10 / $0.50 |
| `google/gemma-4-26b-a4b-it` | A mid-size open model | $0.09 / $0.30 |
| `mistralai/ministral-3b-2512` | A weak model: watch it get tool calls wrong (labs 4 and 5) | $0.10 / $0.10 |
| `deepseek/deepseek-v4.1-flash` | A strong open-weights model that isn't Claude, through the same Messages API | $0.15 / $0.60 |

A full session of labs costs a few cents per person with any of them. Two things you'll notice in the proxy:

- `count_tokens` calls come back as **404**: OpenRouter doesn't offer that endpoint. J5 ignores the error.
- J5's cost summary is far too high: it calculates with Sonnet prices. Compare it with the real `usage` in the responses (lab 3).

## Keep your key safe

- `.env` is in `.gitignore`. Don't commit it, and don't paste it in chat.
- The workshop key means someone else's server: no company code, data or secrets.
- mitmweb (:8081) records the `authorization` header. Don't share saved flows. The call viewer (:8082) never stores keys.
