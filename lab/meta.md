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

One hands-on block of about 65 minutes after the build-up: `C01-setup-check/`, `C02-chat-loop/`, `C03-add-a-tool/`, `C04-break-it/` and `C05-tool-descriptions/` in `lab/`, plus extras in `lab/extras/` (E01-inspect-claude-code to E07-save-history). J5 lives in `agent/`, the proxy in `proxy/`.
