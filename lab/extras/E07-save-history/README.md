# E07: Remember across restarts

**Difficulty: Easy** · 20 min

## Goal

Make J5's history survive a restart: save it to a file after every turn and load it when J5 starts. Claude Code does the same with `claude --resume`.

## Steps

1. Copy J5 v0 into this folder and run it once (from `lab/`):
   ```bash
   cp agent/mini/j5_00_vanilla.py extras/E07-save-history/my_agent.py
   uv run --project agent python extras/E07-save-history/my_agent.py
   ```
   Tell it your name, quit with Ctrl-C, start it again and ask `What is my name?` It doesn't know: the history only lived in memory.
2. After each turn, write `history` to `.j5/history.json` with `json.dumps`. Run it. What goes wrong?
3. Fix it: `response.content` holds SDK objects (`TextBlock`, `ThinkingBlock`, ...), not plain dicts. Turn each block into a dict with `block.model_dump(exclude_none=True)` before you save.
4. When J5 starts, load `.j5/history.json` if it exists. Restart and ask `What is my name?` again.
5. Add a `/clear` command that empties the history and deletes the file.
6. Open `.j5/history.json` in your editor. What is in there besides your messages?

## Questions

1. Why did `json.dumps(history)` fail in step 2?
2. After a restart, how does the first request compare with the last request before the restart? Look at `input_tokens` in the viewer.
3. What ends up in the file that you might not want on disk?

## What to look for in the proxy

- The first request after a restart: `messages` already holds the earlier turns.
- `usage.input_tokens` on that request: the whole old conversation is read again.

## Done when

J5 remembers your name after a restart, and `/clear` makes it forget.

<details><summary>Solution</summary>

```python
import json
from pathlib import Path

HISTORY = Path(".j5/history.json")


def save(history):
    HISTORY.parent.mkdir(exist_ok=True)
    plain = [{"role": m["role"],
              "content": m["content"] if isinstance(m["content"], str)
              else [b if isinstance(b, dict) else b.model_dump(exclude_none=True) for b in m["content"]]}
             for m in history]
    HISTORY.write_text(json.dumps(plain, indent=2, ensure_ascii=False))


def load():
    return json.loads(HISTORY.read_text()) if HISTORY.exists() else []


history = load()  # instead of history = []
while True:
    query = input(">> ")
    if query == "/clear":
        history.clear()
        HISTORY.unlink(missing_ok=True)
        continue
    history.append({"role": "user", "content": query})
    response = client.messages.create(model=MODEL, system=SYSTEM, messages=history, max_tokens=8000)
    history.append({"role": "assistant", "content": response.content})
    save(history)
    for block in response.content:
        if block.type == "text":
            print(block.text)
```

The loaded history holds plain dicts instead of SDK objects. That's fine: the API accepts both, and the `for` loop only reads the new response.

1. `json` doesn't know how to write Pydantic objects such as `ThinkingBlock`: `Object of type ThinkingBlock is not JSON serializable`. `model_dump()` turns each block into a plain dict with the same fields.
2. About the same size, or bigger: the model still has no memory, so after a restart J5 resends everything it loaded. Saving the history saves your conversation, not tokens. (With prompt caching, the provider can reuse the unchanged start of the history, which makes repeats cheaper.)
3. Everything: your messages, the answers, the thinking blocks and, with tools (J5 v2), every tool result, such as file contents. `.j5/` is in `.gitignore`, so it doesn't end up in git, but it does stay on your disk. Claude Code keeps its sessions in `~/.claude/projects/` for the same reason.

**More:** one file per session with a timestamp in the name, and a `/resume` command that lists them, like `claude --resume`.

</details>
