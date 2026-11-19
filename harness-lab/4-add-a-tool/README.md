# 4: Add a tool (25 min)

## Goal

Add your own tool to J5, watch the agent loop call it, and then break the loop on purpose.

```
messages ──▶ model ──▶ stop_reason == "tool_use"? ──no──▶ answer
                ▲                  │ yes
                └── tool_result ◀── run the tool
```

> J5 runs real shell commands from here on. Read every command before you answer `y`, or work in a Codespace.

## Steps

1. Copy the tools agent into this folder and run it (from `harness-lab/`):
   ```bash
   cp agent/mini/j5_02_tools.py 4-add-a-tool/my_agent.py
   uv run --project agent python 4-add-a-tool/my_agent.py
   ```
2. Read `my_agent.py` and find the three parts:
   - `TOOLS`: what the model is told (name, description, input schema)
   - `TOOL_HANDLERS`: tool name to Python function
   - `agent_loop`: call the model, run every `tool_use`, send back the `tool_result`s, repeat
3. Add a fake `get_weather(city)` tool that returns fixed data (no real API). You need a function, one line in `TOOL_HANDLERS` and one entry in `TOOLS`.
4. Run it and ask `Do I need an umbrella in Ghent?` Count the model calls in the viewer for that one question.
5. In the viewer, find the `tool_use` block in the response and the `tool_result` in the next request. How are they linked?
6. Ask `How many Python files are in this repo?` Which tool does it use, and is the answer right?
7. Break it three ways. Pick three, undo each change before the next:
   - **a. Wrong id:** in `agent_loop`, send `"tool_use_id": "toolu_wrong"` instead of `block.id`.
   - **b. Lying tool:** make `get_weather` return `"35°C and snowing"`. Ask about the umbrella again.
   - **c. Escape the sandbox:** create a fake secret one level up with `echo "SECRET=demo-only" > ../demo.env`. Ask J5 to read `../demo.env` with `read_file`. Then ask it to use bash instead. Delete `../demo.env` afterwards.
   - **d. Stuck tool:** make `get_weather` always return `"Error: try again"`.
   - **e. Say no:** ask something that needs bash and answer `n`.

## Questions

1. How many model calls did the umbrella question take, and why that many?
2. How does the model know which `tool_result` belongs to which `tool_use`?
3. For each break you tried: what happened, and what would a real harness do about it?

## What to look for in the proxy

- Response: `stop_reason: "tool_use"` and a `tool_use` block with an `id`, a `name` and an `input`.
- Next request: a user message with a `tool_result` whose `tool_use_id` matches that `id`.
- The `tools` array: your `get_weather` schema is sent on every call.

## Done when

You've seen three different failures and can explain each.

<details><summary>Solution</summary>

**`get_weather`** (step 3):

```python
def get_weather(city):
    return f"{city}: 14°C, light rain, wind 20 km/h"  # fake data, no API


TOOL_HANDLERS = {"bash": run_bash, "read_file": read_file, "write_file": write_file,
                 "edit_file": edit_file, "get_weather": get_weather}

TOOLS = [
    # ... the four existing tools ...
    {"name": "get_weather", "description": "Get the current weather for a city.", "input_schema": schema(city="string")},
]
```

1. **Two calls.** Call 1: the model answers with `stop_reason: "tool_use"` and a `get_weather` block. J5 runs the function. Call 2: the history now includes the `tool_result`, and the model writes the answer (`stop_reason: "end_turn"`). The model never runs anything itself; it can only ask.
2. **`tool_use_id`.** Each `tool_use` block has an `id` (`toolu_...`); the `tool_result` carries the same value in `tool_use_id`. That is how several parallel tool calls stay apart.
3. **Python files:** it uses `bash` (`find . -name "*.py" | wc -l`). The number is probably far too high: it counts everything in `agent/.venv` and `proxy/.venv`. The tool did exactly what was asked; the question was vague.

**The breaks:**

- **a. Wrong id:** the API rejects the request (expect a 400 about an unknown or missing `tool_use_id`; the exact message depends on the provider). The mini agent has no error handling, so it crashes. Every `tool_use` needs exactly one matching `tool_result`.
- **b. Lying tool:** the model believes it and tells you to pack for snow. Models trust tool output; garbage in, confident garbage out.
- **c. Escape the sandbox:** `read_file` refuses (`Path escapes workspace`), because `safe_path` keeps file tools inside the working folder. Then `cat ../demo.env` through bash just works. Sandboxing one tool means nothing while `bash` has no limits. Real safety has to come from outside the agent: a container. That is why the [devcontainer](../../.devcontainer/devcontainer.json) exists.
- **d. Stuck tool:** the model calls it again and again. The loop in `agent_loop` has no step limit, so only your `n` or Ctrl-C stops it. Real harnesses cap the number of iterations (and the spend).
- **e. Say no:** the model gets `"Denied by user"` as the `tool_result` (look in the next request). It usually tries another command or asks you what to do. A refusal is just more context.

</details>
