# 6: Stretch (menu, for fast finishers or at home)

## Goal

Pick one assignment and extend J5 with an idea every production harness has. Each one is a small change to a copy of `agent/mini/j5_02_tools.py` (or your agent from lab 4 or 5).

```bash
cp agent/mini/j5_02_tools.py 6-stretch/my_agent.py
uv run --project agent python 6-stretch/my_agent.py
```

## The menu

| Assignment | What you build | Solution sketch |
|---|---|---|
| **A. Your own data** | A read-only `query_sql(sql)` tool on a small DuckDB file | Open the database read-only, refuse anything that isn't a `SELECT`, return rows as text, cap the size |
| **B. Context budget** | A `/compact` command, then automatic compaction | Summarise the history into one message, or drop old tool results past a token limit. Compare `input_tokens` before and after |
| **C. Permission policy** | allow / ask / deny rules instead of y/n on every call | Ordered regex rules, first match wins. Regexes are easy to get around; real safety is the container |
| **D. Router** (idea) | A small model picks the tool, a bigger model writes the answer | Two clients or two `MODEL_ID`s: a cheap decision call with `tools`, a strong call for the final text. Code not in this repo yet |
| **E. Mini Claude Code** | j5_02 plus compaction, a step limit and a better system prompt | B + C + a `max_steps` counter in `agent_loop` |
| **F. Talk-to-your-data agent** | A + the schema as a skill | Put only a one-line skill description in the system prompt; a `load_skill("schema")` tool returns the full table and column docs on demand |

For each one, the proxy is your test: check the request, not just the answer.

## Questions

1. Which part of the request did your change affect: `system`, `tools` or `messages`?
2. What does it cost or save in `input_tokens` per call?
3. What can still go wrong, and where would the real fix live: in the prompt, in the harness code or outside the agent?

## Steps per assignment

### A. Your own data

1. Make a small DuckDB file, e.g. one table with a few rows of sales data.
2. Add `query_sql(sql)`: open the file with `read_only=True`, refuse anything that doesn't start with `SELECT`, return at most 50 rows.
3. Ask questions about the data. In the proxy, read the SQL the model writes.

`duckdb` is not in J5's environment. You'd need to add it to `agent/pyproject.toml` (`uv add --project agent duckdb`); keep that change local.

<details><summary>Solution</summary>

```python
import duckdb

DB = "6-stretch/sales.duckdb"

def query_sql(sql):
    if not sql.strip().lower().startswith("select"):
        return "Error: only SELECT queries are allowed"
    with duckdb.connect(DB, read_only=True) as con:
        rows = con.execute(sql).fetchmany(50)
        cols = [d[0] for d in con.description]
    return "\n".join([", ".join(cols)] + [", ".join(map(str, r)) for r in rows])
```

`read_only=True` is the real guard; the `SELECT` check is just a friendly error. Tell the model the table names in the description, or it will guess.

</details>

### B. Context budget

1. After each model call, print `response.usage.input_tokens` and `len(history)`.
2. Give it a task that reads a few files ("summarise every README in this repo"). Watch the numbers climb. In the proxy, find the biggest request: what takes up the space, tool results, the system prompt or your messages?
3. Add `/compact`: send the history to the model with "Summarise this conversation for yourself: goals, decisions, files touched, open TODOs." Replace the history with one user message: `"Summary of the conversation so far: ..."`.
4. Compare `input_tokens` on the next call.
5. Make it automatic past a threshold (say 20k tokens). Cheaper alternative: replace old `tool_result` contents with `"(output removed)"` and keep the last N turns intact.

<details><summary>Solution</summary>

```python
def compact(history):
    summary = client.messages.create(
        model=MODEL, max_tokens=2000, system="You summarise agent sessions.",
        messages=history + [{"role": "user", "content": "Summarise this conversation for yourself: goals, decisions, files touched, open TODOs."}],
    ).content[0].text
    history[:] = [{"role": "user", "content": f"Summary of the conversation so far:\n{summary}"}]
```

Call it when the user types `/compact`, or in `agent_loop` when `response.usage.input_tokens` passes your limit (only between turns, never between a `tool_use` and its `tool_result`). You lose detail: exact file contents, earlier tool output. Compaction also changes the prefix, so the prompt cache (`cache_control` in [`02_first_turn.json`](../proxy/captures/02_first_turn.json)) starts over. It pays off when the history is much bigger than the summary.

</details>

### C. Permission policy

1. Write an ordered rules list, first match wins:
   ```python
   RULES = [
       ("deny",  "bash", r"\brm\b|\bsudo\b|curl .*\|\s*sh"),
       ("allow", "bash", r"^(ls|pwd|cat|head|wc|git status|git diff)\b"),
       ("allow", "read_file", r".*"),
       ("ask",   "*",    r".*"),  # default
   ]
   ```
2. Write `check_permission(name, inputs)` that returns `"allow"`, `"deny"` or `"ask"`, and use it in `run_tool` instead of the y/n prompt.
3. On deny, tell the model *why* in the `tool_result`, and watch in the proxy how it adapts.
4. Add hooks: a `PRE_TOOL_USE` hook that blocks writes to `*.env` and `.git/`, and a `POST_TOOL_USE` hook that logs every call to `.j5/audit.log` and truncates long outputs with a note like `"(truncated, 1234 more lines)"`.
5. Try to get around your own rules: `r''m`, `$(echo rm)`, `python -c "import os; ..."`.

<details><summary>Solution</summary>

```python
import re

def check_permission(name, inputs):
    text = " ".join(str(v) for v in inputs.values())
    for decision, tool, pattern in RULES:
        if tool in (name, "*") and re.search(pattern, text):
            return decision
    return "ask"

def run_tool(block):
    decision = check_permission(block.name, block.input)
    if decision == "deny":
        return f"Denied by policy: {block.name} {block.input} matches a deny rule"
    if decision == "ask" and input(f"{block.name} {block.input}\nRun? (y/n) ") != "y":
        return "Denied by user"
    try:
        return TOOL_HANDLERS[block.name](**block.input)
    except Exception as e:
        return f"Error: {e}"
```

Every bypass in step 5 works: a regex sees text, the shell runs programs. Rules make the agent pleasant to use (fewer prompts for safe commands); they don't make it safe. Real safety comes from the container or VM around the agent, like the [devcontainer](../../.devcontainer/devcontainer.json). Claude Code works the same way: permission modes and hooks for comfort, a sandbox for safety.

</details>

### D. Router (idea)

Make two calls per turn: a small model with `tools` decides which tool to call (or none), the harness runs it, and a bigger model without `tools` writes the answer from the result. Compare cost and quality with one big model doing both. There is no code for this in the repo yet; treat it as a design exercise first: what does the small model need to see, and what can you leave out?

### E. Mini Claude Code

Combine B and C, add a `max_steps` limit to `agent_loop` (stop after, say, 20 model calls in one turn), and write a real system prompt: who J5 is, how to use the tools, when to stop. Compare your request in the proxy with [`02_first_turn.json`](../proxy/captures/02_first_turn.json).

<details><summary>Solution</summary>

```python
MAX_STEPS = 20

def agent_loop(history):
    for _ in range(MAX_STEPS):
        response = client.messages.create(model=MODEL, system=SYSTEM, tools=TOOLS, messages=history, max_tokens=8000)
        # ... same as before ...
        if response.stop_reason != "tool_use":
            return
    print(f"Stopped after {MAX_STEPS} model calls")
```

The step limit fixes the "try again" loop from lab 4. Your system prompt will still be a fraction of Claude Code's 27k characters: most of theirs is tool guidance, safety rules and style.

</details>

### F. Talk-to-your-data agent

Build on A. Instead of putting the whole schema in the system prompt, list one line per skill (`schema: tables and columns of sales.duckdb`) and add a `load_skill(name)` tool that returns the full text from a markdown file. In the proxy, the schema only appears after the model asks for it.

## Go further: learn-claude-code

The same ideas, step by step, in [shareAI-lab/learn-claude-code](https://github.com/shareAI-lab/learn-claude-code):

| Lesson | Idea | What to watch in the proxy |
|---|---|---|
| [s03 Permission](https://github.com/shareAI-lab/learn-claude-code/tree/main/s03_permission) | Rules for what the agent may run | Denied `tool_result`s and how the model adapts |
| [s04 Hooks](https://github.com/shareAI-lab/learn-claude-code/tree/main/s04_hooks) | Code that runs before and after every tool call | Truncated tool output |
| [s05 TodoWrite](https://github.com/shareAI-lab/learn-claude-code/tree/main/s05_todo_write) | The model writes a plan as a tool call, the harness reminds it | The todo list reappearing in later requests |
| [s06 Subagent](https://github.com/shareAI-lab/learn-claude-code/tree/main/s06_subagent) | A child agent with a fresh `messages[]`; only its summary comes back | Two separate conversations, a small result in the parent |
| [s07 Skill Loading](https://github.com/shareAI-lab/learn-claude-code/tree/main/s07_skill_loading) | Only names and descriptions in the prompt, full text on demand | The skills list in Claude Code's `<system-reminder>` |
| [s08 Context Compact](https://github.com/shareAI-lab/learn-claude-code/tree/main/s08_context_compact) | Summarise the history when it gets too big | `input_tokens` dropping after a compaction |
| [s14 MCP Plugin](https://github.com/shareAI-lab/learn-claude-code/tree/main/s14_mcp_plugin) | Tools discovered from an external server and namespaced | `mcp__server__tool` names in `tools` |

Also: point Claude Code at an OpenRouter model ([docs/claude-code.md](../docs/claude-code.md)) and compare its traffic with J5's, and [shareAI-lab/claw0](https://github.com/shareAI-lab/claw0) for always-on agents (heartbeat, cron, chat integrations).

## Done when

Your extension works, and you can point at the proof in the proxy.
