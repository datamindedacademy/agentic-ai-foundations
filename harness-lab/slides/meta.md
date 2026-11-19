# Build your own harness

## In one sentence

An agent is a model plus a harness: put a proxy on the wire, read every call, then build a minimal coding agent yourself.

## What they learn

- What goes over the wire between a harness and a model: system prompt, tools, the full history, token usage
- The agent loop: `tool_use` → run the tool → `tool_result` → repeat
- Where tools, permissions and context management live in a harness

## What they can do after

- Inspect the traffic of any agent that lets you set a base URL (Claude Code included)
- Build and extend a minimal coding agent without a framework
- Reason about cost and latency from the size of the context

## Labs

`1-setup-check/`, `2-inspect-traffic/`, `3-chat-loop/`, `4-add-a-tool/`, `5-tool-descriptions/` and `6-stretch/` in `harness-lab/`, with J5 in `agent/` and the proxy in `proxy/`.
