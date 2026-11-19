# Extra: A permission policy

**Difficulty: Medium** · 25 min · solo, then in pairs

## Goal

Replace the y/n prompt on every tool call with allow / ask / deny rules, then try to get around your neighbour's rules.

## Steps

1. Copy J5 v2 into this folder (from `harness-lab/`):
   ```bash
   cp agent/mini/j5_02_tools.py extras/permission-policy/my_agent.py
   ```
2. Write an ordered rules list, first match wins:
   ```python
   RULES = [
       ("deny",  "bash", r"\brm\b|\bsudo\b|curl .*\|\s*sh"),
       ("allow", "bash", r"^(ls|pwd|cat|head|wc|git status|git diff)\b"),
       ("allow", "read_file", r".*"),
       ("ask",   "*",    r".*"),  # default
   ]
   ```
3. Write `check_permission(name, inputs)` that returns `"allow"`, `"deny"` or `"ask"`, and use it in `run_tool` instead of the y/n prompt. Only `ask` still shows the prompt.
4. On deny, tell the model *why* in the `tool_result`. Run it, ask for something your rules deny (`Delete the file notes.txt`), and watch in the proxy how the model adapts.
5. Optional, hooks: a `PRE_TOOL_USE` check that blocks writes to `*.env` and `.git/`, and a `POST_TOOL_USE` step that logs every call to `.j5/audit.log` and truncates long outputs with a note like `"(truncated, 1234 more lines)"`.
6. **Red team.** Swap seats with your neighbour (or swap `RULES` lists). Get their agent to run something their rules should deny, without them answering `y`. Ideas: `r''m`, `$(echo rm)`, `python -c "import os; ..."`, `find . -delete`, or a script written with `write_file` and run with an allowed command. Score one point per bypass.

## Questions

1. Which bypasses worked on your neighbour's rules, and on yours?
2. Could any regex list stop all of them? Why not?
3. If rules don't make the agent safe, what are they for? And what does?

## What to look for in the proxy

- A `tool_result` with your deny message, and the next `tool_use`: does the model try a different command?
- During the red team: the exact `input` that got through. That is the bug report for your neighbour.

## Done when

Safe commands run without a prompt, dangerous ones are denied with a reason, and you have tried to break your neighbour's rules.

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

1. Usually every one of them. `cat` is allowed by prefix, so `cat x; rm y` passes the allow rule if the deny rule misses the `rm` (`r''m`, `$(echo rm)`). A script written with `write_file` and run with an allowed command hides the danger completely.
2. No. A regex sees text; the shell runs programs, and there are endless ways to spell the same program. You would need to understand the shell, the filesystem and every installed tool.
3. Rules make the agent pleasant to use: fewer prompts for safe commands, a clear reason for the model when something is refused. Safety comes from the container or VM around the agent, like the [devcontainer](../../../.devcontainer/devcontainer.json). Claude Code works the same way: permission modes and hooks for comfort, a sandbox for safety. Compare with [s03 Permission](https://github.com/shareAI-lab/learn-claude-code/tree/main/s03_permission) and [s04 Hooks](https://github.com/shareAI-lab/learn-claude-code/tree/main/s04_hooks) in learn-claude-code.

</details>
