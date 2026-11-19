# Build your own harness

> An agent is a model plus a harness. The model decides; the harness runs the loop, executes the tools and decides what goes into the context. Once you've seen the traffic, there's no magic left.

```mermaid
flowchart LR
    you(["Terminal"]) --> agent["J5 (harness)"]
    agent -- "HTTP /v1/messages" --> proxy["Proxy :8080<br/>call viewer :8082"]
    proxy --> model[("OpenRouter")]
```

| Folder | What |
|---|---|
| [`agent/`](agent/) | **J5**, a minimal coding agent in three steps: chat only → bash tool → file tools. [`mini/`](agent/mini/) is just the loop; [`maxi/`](agent/maxi/) adds logging and token tracking. Own environment (`agent/pyproject.toml`) |
| [`proxy/`](proxy/) | mitmproxy in reverse mode, a live call viewer (`viewer.py`) and `sse_clean.py`, plus scrubbed sample captures of Claude Code. Own environment (`proxy/pyproject.toml`) |
| [`docs/`](docs/) | [The model (OpenRouter)](docs/openrouter.md), [Claude Code through the proxy](docs/claude-code.md), [workshop keys for organisers](docs/openrouter-setup.md), [talk runbook](docs/talk-runbook.md) |
| [`slides/`](slides/) | The harness deck (Slidev, using the theme in [`../slides/theme`](../slides/theme/)) |
| [`tools/`](tools/) | Organiser script to hand out and revoke OpenRouter workshop keys |

## Setup

**In GitHub Codespaces:** open this repository in a Codespace (badge in the [root README](../README.md)). The devcontainer syncs the `agent` and `proxy` environments, copies `.env.example` to `.env` and forwards ports 8080 (proxy) and 8082 (call viewer). Put your OpenRouter key in `.env`, or add it as a Codespaces secret named `ANTHROPIC_API_KEY`.

**Locally:** `cd harness-lab`. You need [uv](https://docs.astral.sh/uv/getting-started/installation/) and a terminal (macOS, Linux or WSL). Then:

```bash
uv sync --project agent
uv sync --project proxy
cp .env.example .env        # then put your OpenRouter key in ANTHROPIC_API_KEY
```

**Run it** (two terminals, both from `harness-lab/`):

```bash
proxy/start.sh                                            # terminal 1: proxy in front of OpenRouter
uv run --project agent python agent/maxi/j5_00_vanilla.py # terminal 2: J5
```

Say hi, and watch the call appear in the viewer at <http://127.0.0.1:8082>. Details on the key and the models: [docs/openrouter.md](docs/openrouter.md).

> ⚠️ From lab 4 on, J5 runs real shell commands. Read what you approve, or work in a Codespace.

## The labs

Do them in order. Each lab has a goal, numbered steps, questions, what to look for in the proxy, and a collapsed solution for the walkthrough afterwards.

| Folder | Lab | You'll learn | Time |
|---|---|---|---|
| [`1-setup-check`](1-setup-check/) | Setup check | Everything is wired up, and where the cost of a call shows | 10 min |
| [`2-inspect-traffic`](2-inspect-traffic/) | Inspect the traffic (pairs) | What a real harness sends: system prompt, tools, reminders, hidden calls | 15 min |
| [`3-chat-loop`](3-chat-loop/) | The chat loop | The model is stateless; the harness resends the history every turn | 15 min |
| [`4-add-a-tool`](4-add-a-tool/) | Add a tool | The agent loop: `tool_use` → run → `tool_result` → repeat, and how it breaks | 25 min |
| [`5-tool-descriptions`](5-tool-descriptions/) | Tool descriptions | Descriptions are prompts; scoring tool choice is a mini eval | 15 min |
| [`6-stretch`](6-stretch/) | Stretch menu | Your own data, context budget, permissions, routing | at home |

Labs that change code start from a copy inside the lab folder, run from `harness-lab/` so `.env` is found:

```bash
cp agent/mini/j5_02_tools.py 4-add-a-tool/my_agent.py
uv run --project agent python 4-add-a-tool/my_agent.py
```

## Troubleshooting

| Symptom | Fix |
|---|---|
| `KeyError: 'MODEL_ID'` | You have no `.env` in `harness-lab/`: `cp .env.example .env` |
| J5 ignores your `.env` | Variables already exported in your shell win over `.env`. Check `env \| grep ANTHROPIC` and `unset ANTHROPIC_BASE_URL ANTHROPIC_API_KEY` |
| `Connection refused` on :8080 | The proxy isn't running (terminal 1) |
| `404` on every call | `ANTHROPIC_BASE_URL` must end in `/api` (`http://127.0.0.1:8080/api`). A 404 on only `count_tokens` is normal |
| `401` | `ANTHROPIC_API_KEY` is missing or wrong |
| `402` | Your key reached its spending limit. Ask the trainer for a new one |
| The model never calls tools | Small models are unreliable at tool use. Try `MODEL_ID=anthropic/claude-haiku-5.5` |

## Credits

J5 builds on [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) (MIT). The sample captures in [`proxy/captures/`](proxy/captures/) contain Claude Code's prompts, which are Anthropic's and not covered by this repository's license.
