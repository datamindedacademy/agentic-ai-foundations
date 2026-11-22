# Build your own agent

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
| [`../slides/`](../slides/) | The slides: the harness part follows the foundations part in one deck |
| [`tools/`](tools/) | Organiser script to hand out and revoke OpenRouter workshop keys |

## Setup

**In GitHub Codespaces:** open this repository in a Codespace (badge in the [root README](../README.md)). The devcontainer syncs the `agent` and `proxy` environments, copies `.env.example` to `.env` and forwards ports 8080 (proxy) and 8082 (call viewer). Put your OpenRouter key in `.env`, or add it as a Codespaces secret named `ANTHROPIC_API_KEY`.

**Locally:** `cd lab`. You need [uv](https://docs.astral.sh/uv/getting-started/installation/) and a terminal (macOS, Linux or WSL). Then:

```bash
uv sync --project agent
uv sync --project proxy
cp .env.example .env        # then put your OpenRouter key in ANTHROPIC_API_KEY
```

**Run it** (two terminals, both from `lab/`):

```bash
proxy/start.sh                                            # terminal 1: proxy in front of OpenRouter
uv run --project agent python agent/maxi/j5_00_vanilla.py # terminal 2: J5
```

Say hi, and watch the call appear in the viewer at <http://127.0.0.1:8082>. Details on the key and the models: [docs/openrouter.md](docs/openrouter.md).

> ⚠️ From C03 on, J5 runs real shell commands. Read what you approve, or work in a Codespace.

## The labs

One hands-on block after the build demo. Core labs C01 to C05, extras E01 to E07. Start with C01, then go at your own pace: C03 is the main one, everyone should do it. Fast finishers pick an extra. Each lab has a goal, numbered steps, questions, what to look for in the proxy, and a collapsed solution for the walkthrough afterwards.

| # | Folder | Lab | You'll learn | Level | Time |
|---|---|---|---|---|---|
| C01 | [`C01-setup-check`](C01-setup-check/) | Setup check | Everything is wired up: your own `hi` in the viewer, and where the cost of a call shows | Easy | 10 min |
| C02 | [`C02-chat-loop`](C02-chat-loop/) | The model has no memory | The model is stateless; the harness resends the history every turn | Easy | 10 min |
| C03 | [`C03-add-a-tool`](C03-add-a-tool/) | Add a tool | The agent loop: `tool_use` → run → `tool_result` → repeat | Main | 15 min |
| C04 | [`C04-break-it`](C04-break-it/) | Break it | Wrong ids, prompt injection through a tool result, sandbox escapes, endless loops, and a max-iterations guard | Medium | 15 min |
| C05 | [`C05-tool-descriptions`](C05-tool-descriptions/) | Tool descriptions | Descriptions are prompts; a mini eval script scores every model, with cost per 1,000 questions | Medium | 15 min |

### Extras

| # | Folder | Extra | What you build | Difficulty |
|---|---|---|---|---|
| E01 | [`extras/E01-inspect-claude-code`](extras/E01-inspect-claude-code/) | Inspect Claude Code's traffic | Name every part of a real harness's request: system prompt, tools, reminders, the hidden call | Easy |
| E02 | [`extras/E02-own-data-tool`](extras/E02-own-data-tool/) | A tool on your own data | A read-only `query_sql` tool on a small DuckDB file | Medium |
| E03 | [`extras/E03-permission-policy`](extras/E03-permission-policy/) | A permission policy | allow / ask / deny rules instead of y/n, then red-team your neighbour's rules | Medium |
| E04 | [`extras/E04-context-budget`](extras/E04-context-budget/) | A context budget | `/compact`, or drop old tool results past a token limit | Advanced |
| E05 | [`extras/E05-jev-router`](extras/E05-jev-router/) | A Jev router | A small decision model picks the tool, a bigger model writes the answer (idea and sketch) | Advanced |
| E06 | [`extras/E06-take-home`](extras/E06-take-home/) | Take-home projects | A mini Claude Code, a talk-to-your-data agent, and the learn-claude-code lessons | Take home |
| E07 | [`extras/E07-save-history`](extras/E07-save-history/) | Remember across restarts | Save the history to a file after every turn and load it at start, like `claude --resume` | Easy |

Labs that change code have a `starter.py` in their folder: the mini J5 to start from, with TODOs where you write code. Run it from `lab/` so `.env` is found:

```bash
uv run --project agent python C03-add-a-tool/starter.py
```

## Troubleshooting

| Symptom | Fix |
|---|---|
| `KeyError: 'MODEL_ID'` | You have no `.env` in `lab/`: `cp .env.example .env` |
| J5 ignores your `.env` | Variables already exported in your shell win over `.env`. Check `env \| grep ANTHROPIC` and `unset ANTHROPIC_BASE_URL ANTHROPIC_API_KEY` |
| `Connection refused` on :8080 | The proxy isn't running (terminal 1) |
| `404` on every call | `ANTHROPIC_BASE_URL` must end in `/api` (`http://127.0.0.1:8080/api`). A 404 on only `count_tokens` is normal |
| `401` | `ANTHROPIC_API_KEY` is missing or wrong |
| `402` | Your key reached its spending limit. Ask the trainer for a new one |
| `ModuleNotFoundError: No module named 'duckdb'` | Only the [own-data-tool](extras/E02-own-data-tool/) extra needs it: `uv add --project agent duckdb` |
| The model never calls tools | Small models are unreliable at tool use. Try `MODEL_ID=anthropic/claude-haiku-5.5` |

## Credits

J5 builds on [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code) (MIT). The sample captures in [`proxy/captures/`](proxy/captures/) contain Claude Code's prompts, which are Anthropic's and not covered by this repository's license.
