# Extra: A context budget

**Difficulty: Advanced** · 30 min

## Goal

Keep `input_tokens` under control: add a `/compact` command, or drop old tool results past a token limit, and measure the difference in the proxy.

## Steps

1. Copy J5 v2 into this folder (from `harness-lab/`):
   ```bash
   cp agent/mini/j5_02_tools.py extras/context-budget/my_agent.py
   ```
2. After each model call, print `response.usage.input_tokens` and `len(history)`.
3. Give it a task that reads a few files: `Summarise every README in the labs.` Watch the numbers climb. In the proxy, find the biggest request: what takes up the space, tool results, the system prompt or your messages?
4. Pick one approach (or both):
   - **a. `/compact`:** when the user types `/compact`, send the history to the model with `"Summarise this conversation for yourself: goals, decisions, files touched, open TODOs."` and replace the history with one user message: `"Summary of the conversation so far: ..."`.
   - **b. Drop old tool results:** before each call, if the last `input_tokens` passed a limit (say 20k), replace the content of every `tool_result` except the most recent ones with `"(output removed)"`.
5. Run the same task again and compare `input_tokens` on the next call with step 3. Then ask a question about a file it read early on.

## Questions

1. What took up most of the space in step 3?
2. How much did `input_tokens` drop, and what did you lose?
3. When is it safe to compact, and when would it break the conversation?

## What to look for in the proxy

- `messages` before and after: one summary message instead of the whole history, or `tool_result`s that say `(output removed)`.
- `usage.input_tokens` on the call right after the compaction.
- The compaction call itself (a): a request with your summary instruction and no `tools`.

## Done when

You can show two calls in the proxy, one before and one after, where `input_tokens` dropped, and you can say what the model no longer knows.

<details><summary>Solution</summary>

**a. `/compact`:**

```python
def compact(history):
    summary = client.messages.create(
        model=MODEL, max_tokens=2000, system="You summarise agent sessions.",
        messages=history + [{"role": "user", "content": "Summarise this conversation for yourself: goals, decisions, files touched, open TODOs."}],
    ).content[0].text
    history[:] = [{"role": "user", "content": f"Summary of the conversation so far:\n{summary}"}]


history = []
while True:
    query = input(">> ")
    if query == "/compact":
        compact(history)
        continue
    history.append({"role": "user", "content": query})
    agent_loop(history)
```

If the history ends with a user message, the summary request has two user messages in a row; the API merges them, so that's fine.

**b. Drop old tool results:**

```python
LIMIT = 20_000
KEEP = 2  # most recent tool-result messages to keep intact


def trim(history):
    tool_msgs = [m for m in history if m["role"] == "user" and isinstance(m["content"], list)]
    for m in tool_msgs[:-KEEP]:
        for block in m["content"]:
            block["content"] = "(output removed)"
```

Call `trim(history)` in `agent_loop` before `client.messages.create` when the previous `response.usage.input_tokens` passed `LIMIT`.

1. Tool results, almost always: a few READMEs are thousands of tokens each, resent on every call after they were read.
2. Typically from tens of thousands to a few thousand. You lose detail: exact file contents, earlier tool output. Ask about an early file and the model has to read it again (b) or relies on the summary (a).
3. Only between complete steps: never between a `tool_use` and its `tool_result` (b keeps the blocks and their ids, only the content changes). Compaction also changes the prefix, so the prompt cache (`cache_control` in [`02_first_turn.json`](../../proxy/captures/02_first_turn.json)) starts over. It pays off when the history is much bigger than the summary. Compare with [s08 Context Compact](https://github.com/shareAI-lab/learn-claude-code/tree/main/s08_context_compact) in learn-claude-code.

</details>
