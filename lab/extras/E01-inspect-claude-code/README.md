# E01: Inspect Claude Code's traffic

**Difficulty: Easy** · 15 min · in pairs

## Goal

Name every part of a request that a production harness (Claude Code) sends, and see what you pay for.

## Steps

Work in pairs. Pick one source:

- **Live:** run Claude Code through the proxy, in a throwaway folder ([docs/claude-code.md](../../docs/claude-code.md)).
- **Samples:** open the scrubbed captures in [`proxy/captures/`](../../proxy/captures/) in your editor. They are Claude Code requests, captured with this proxy.

**Running it live** (from `lab/`):

1. Install Claude Code if `claude` gives `command not found` (in a Codespace it isn't installed). Then open a new terminal, so `claude` is on your PATH:
   ```bash
   curl -fsSL https://claude.ai/install.sh | bash
   ```
2. Terminal 1, start the proxy:
   ```bash
   proxy/start.sh
   ```
3. Terminal 2, start Claude Code in a throwaway folder, on the workshop key and Haiku. In a Codespace the key is already in `$LLM_API_KEY`; locally, paste your `sk-or-v1-...` key instead:
   ```bash
   mkdir -p /tmp/e01 && cd /tmp/e01
   ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api ANTHROPIC_AUTH_TOKEN=$LLM_API_KEY ANTHROPIC_API_KEY= \
     DISABLE_TELEMETRY=1 DISABLE_ERROR_REPORTING=1 claude --model anthropic/claude-haiku-5.5
   ```
   `ANTHROPIC_API_KEY=` (empty) stops Claude Code from preferring another key over the workshop token. On your own Anthropic login instead, see [docs/claude-code.md](../../docs/claude-code.md).
4. Open the call viewer (port 8082) and tick **show count_tokens & other calls** to see every call.

Then:

1. **Spot the difference (tools).** Compare a request without tools with one that has them:
   - Live: start Claude Code once plain, and once with an MCP server or extra tool enabled. Send `hi` each time.
   - No Claude Code: run `agent/mini/j5_00_vanilla.py` (no tools) and then `agent/mini/j5_02_tools.py` (four tools), send `hi` to both and compare in the viewer.

   What changes in the request? Is it sent once, or on every call?
2. **Predict, then check (tokens per turn).** Before you send anything, write down your guess for `usage.input_tokens` on turns 1, 2 and 3. Then have a three-turn conversation (Claude Code or J5) and fill in the real numbers:

   | Turn | Your guess | input_tokens |
   |---|---|---|
   | 1 | | |
   | 2 | | |
   | 3 | | |
3. **Anatomy of a first turn.** Open [`02_first_turn.json`](../../proxy/captures/02_first_turn.json). The user typed `hi!`. Mark:
   - the system prompt (`system`)
   - the tool definitions (`tools`): how many are there?
   - the `<system-reminder>` blocks inside the user message
   - your own text

   Estimate the share of each (about 4 characters per token).
4. **Reminders.** Who wrote the `<system-reminder>` blocks: the user, the model or the harness?
5. **Caching.** Find `cache_control`. What does it ask the server to do?
6. **Find the hidden call.** Open [`01_session_title.json`](../../proxy/captures/01_session_title.json). Which model is this, and what is it asked to do? Why does a harness make calls you never see?

## Questions

- What is sent on every single call, even if you only type one word?
- Why does `input_tokens` grow each turn?
- Why would a harness spend a call on a different, smaller model?

## What to look for in the proxy

- The bar at the top of each call: how the characters split between system, tools and messages.
- Messages marked `new`: only those are new, the rest is resent history.
- `usage.input_tokens`, and the cache fields (`cache_read_input_tokens`, `cache_creation_input_tokens`) on Claude Code calls.

## Done when

Your pair can name every part of the request and explain the hidden call.

<details><summary>Solution</summary>

1. **Tools:** the `tools` array grows, with one JSON schema and description per tool. It is sent on **every** call, so every tool costs input tokens on every turn, used or not. (Recent Claude Code versions may defer MCP tools: only their names appear in a `<system-reminder>`, and a search tool loads the full schema when needed. That is the harness saving tokens.)
2. **Tokens per turn:** `input_tokens` goes up every turn, even with short messages. The model is stateless: the harness resends the whole history (plus system prompt and tools) on every call.
3. **Anatomy of `02_first_turn.json`:**

   | Part | Characters | Share |
   |---|---|---|
   | System prompt | ≈27,400 | 42% |
   | Tools (9 definitions) | ≈34,100 | 52% |
   | `<system-reminder>` blocks | ≈4,100 | 6% |
   | Your `hi!` | 3 | 0.005% |
   | **Total** | **65,741** | ≈16k tokens |

4. **Reminders:** the harness. Claude Code injects them into the user message: available skills, deferred tools, the file selected in your IDE, the date. The model sees them as if you typed them.
5. **Caching:** `cache_control` marks the end of a stable prefix (system prompt, tools). The server keeps that prefix cached, so the next call with the same prefix is cheaper and faster. That only works because the history is resent unchanged.
6. **Hidden call:** `claude-haiku-4-5`, a small, cheap model, with no tools, asked to write a 3 to 7 word title for the session. Harnesses do side calls for chores like titles, summaries, safety checks or routing: cheap tasks don't need the big model, and they shouldn't pollute the main conversation.

</details>
