# Extra: Take-home projects

**Difficulty: Take home** · an evening or two

## Goal

Combine what you built in the labs and extras into a harness you'd actually use, and keep going with the learn-claude-code lessons.

```bash
cp agent/mini/j5_02_tools.py extras/take-home/my_agent.py   # from harness-lab/
uv run --project agent python extras/take-home/my_agent.py
```

## Steps

Pick one project.

### A. Mini Claude Code

1. Start from J5 v2, or from your agent from [lab 4](../../4-break-it/) (it already has the `MAX_STEPS` guard).
2. Add a context budget ([context-budget](../context-budget/)) and a permission policy ([permission-policy](../permission-policy/)).
3. Write a real system prompt: who J5 is, how to use each tool, when to stop, how to answer.
4. Use it for a real (small) task in a throwaway repo, and compare your request in the proxy with Claude Code's [`02_first_turn.json`](../../proxy/captures/02_first_turn.json).

### B. Talk-to-your-data agent

1. Start from [own-data-tool](../own-data-tool/) (`query_sql` on DuckDB), or point it at a dataset you care about (public data only, the model runs on someone else's server).
2. Write the schema as a skill: a markdown file per topic (tables, columns, what they mean, example queries).
3. Put only one line per skill in the system prompt (`schema: tables and columns of sales.duckdb`) and add a `load_skill(name)` tool that returns the full markdown on demand.
4. Ask questions that need the schema. In the proxy, check that the schema only appears after the model asks for it.

## Questions

1. Which part of the request did each change affect: `system`, `tools` or `messages`?
2. What does it cost or save in `input_tokens` per call?
3. What can still go wrong, and where would the real fix live: in the prompt, in the harness code or outside the agent?

## What to look for in the proxy

- **A:** your system prompt next to Claude Code's: what did they spend 27k characters on that you didn't?
- **B:** the skill list in `system` on every call, and the full schema in a `tool_result` only when the model needed it.

## Done when

Your project works, and you can point at the proof in the proxy.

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

Also: point Claude Code at an OpenRouter model ([docs/claude-code.md](../../docs/claude-code.md)) and compare its traffic with J5's, and see [shareAI-lab/claw0](https://github.com/shareAI-lab/claw0) for always-on agents (heartbeat, cron, chat integrations).

<details><summary>Solution sketches</summary>

**A. Mini Claude Code:** `MAX_STEPS` from lab 4, `compact()` or `trim()` from context-budget, `check_permission()` from permission-policy, and a system prompt of a page or so. Your prompt will still be a fraction of Claude Code's 27k characters: most of theirs is tool guidance, safety rules and style.

**B. Talk-to-your-data:**

```python
from pathlib import Path

SKILLS_DIR = Path("extras/take-home/skills")  # one markdown file per skill: schema.md, ...
SKILLS = {p.stem: p.read_text() for p in SKILLS_DIR.glob("*.md")}
SYSTEM += "\nSkills (load with load_skill before you need them):\n" + "\n".join(
    f"- {name}: {text.splitlines()[0]}" for name, text in SKILLS.items())


def load_skill(name):
    return SKILLS.get(name, f"Error: no skill {name!r}. Available: {', '.join(SKILLS)}")


TOOL_HANDLERS["load_skill"] = load_skill
TOOLS.append({"name": "load_skill", "description": "Load the full text of a skill by name.",
              "input_schema": schema(name="string")})
```

The first line of each markdown file is its one-line description. The system prompt stays small however big the schema gets; the model pays for the full text only in the conversations that need it. That is how Claude Code's skills work (s07 above).

</details>
