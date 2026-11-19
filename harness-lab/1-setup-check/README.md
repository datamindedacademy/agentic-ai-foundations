# 1: Setup check (10 min)

## Goal

One message goes from J5 through the proxy to OpenRouter and back, and you can see it in the call viewer.

## Steps

1. Get the code:
   - **Codespace:** open the repository in a Codespace (badge in the [root README](../../README.md)). The environments are synced and `.env` is created for you. Skip to step 3.
   - **Locally:** clone the repository, install [uv](https://docs.astral.sh/uv/getting-started/installation/) and `cd harness-lab`.
2. Sync both environments (from `harness-lab/`):
   ```bash
   uv sync --project agent
   uv sync --project proxy
   ```
3. Create your `.env` and put the OpenRouter key from the trainer in `ANTHROPIC_API_KEY`:
   ```bash
   cp .env.example .env
   ```
   Leave `ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api` and `MODEL_ID=qwen/qwen3.5-9b` as they are.
4. Terminal 1, start the proxy:
   ```bash
   proxy/start.sh
   ```
5. Terminal 2, start the smallest J5:
   ```bash
   uv run --project agent python agent/mini/j5_00_vanilla.py
   ```
6. Type `hi` and press Enter. You get a short answer.
7. Open the call viewer at <http://127.0.0.1:8082> (Codespaces: **Ports** tab, port 8082). Click the newest call: that is your own `hi` request, sent by J5.
8. Scroll to the response and read `usage`. Write down `input_tokens` and `output_tokens`; lab 2 starts from these numbers.
9. Quit J5 with Ctrl-C.

## Questions

1. Where in the call is your `hi`? Where is the answer?
2. Which fields tell you what the call cost?

## What to look for in the proxy

- The request: `system`, `messages` (your `hi`), `max_tokens`. There is no `tools` yet.
- The response: `content`, `stop_reason` and `usage`.

## Done when

Your own `hi` request and the model's answer show in the viewer, and you know your `input_tokens` and `output_tokens` for that call.

Not working? See [troubleshooting](../README.md#troubleshooting).

<details><summary>Solution</summary>

1. Your `hi` is the only entry in `messages`: `{"role": "user", "content": "hi"}`. The answer is in the response, in `content[0].text`, with `stop_reason: "end_turn"`.
2. `usage.input_tokens` (everything you sent: system prompt plus messages) and `usage.output_tokens` (what the model wrote). Price = tokens times the price per million tokens of the model ([docs/openrouter.md](../docs/openrouter.md#workshop-models)). Output tokens are usually more expensive per token, but input tokens are what grows.

</details>
