# 3: Add a tool (15 min, core)

## Goal

Add your own tool to J5 and watch the agent loop call it.

```
messages ──▶ model ──▶ stop_reason == "tool_use"? ──no──▶ answer
                ▲                  │ yes
                └── tool_result ◀── run the tool
```

> J5 runs real shell commands from here on. Read every command before you answer `y`, or work in a Codespace.

## Steps

1. Copy J5 v2 (the tools agent) into this folder and run it (from `harness-lab/`):
   ```bash
   cp agent/mini/j5_02_tools.py 3-add-a-tool/my_agent.py
   uv run --project agent python 3-add-a-tool/my_agent.py
   ```
2. Read `my_agent.py` and find the three parts:
   - `TOOLS`: what the model is told (name, description, input schema)
   - `TOOL_HANDLERS`: tool name to Python function
   - `agent_loop`: call the model, run every `tool_use`, send back the `tool_result`s, repeat
3. Add a fake `get_weather(city)` tool that returns fixed data (no real API). You need a function, one line in `TOOL_HANDLERS` and one entry in `TOOLS`.
4. Restart J5 and ask `Do I need an umbrella in Ghent?` Answer `y` when it asks to run `get_weather`.
5. Count the model calls in the viewer for that one question.
6. In the viewer, find the `tool_use` block in the response and the `tool_result` in the next request. How are they linked?

## Questions

1. How many model calls did the umbrella question take, and why that many?
2. How does the model know which `tool_result` belongs to which `tool_use`?
3. Who runs `get_weather`: the model or J5?

## What to look for in the proxy

- Response: `stop_reason: "tool_use"` and a `tool_use` block with an `id`, a `name` and an `input`.
- Next request: a user message with a `tool_result` whose `tool_use_id` matches that `id`.
- The `tools` array: your `get_weather` schema is sent on every call.

## Done when

J5 answers the umbrella question with your fake weather, and you can point at the matching `id` and `tool_use_id` in the viewer. Keep `my_agent.py`: lab 4 breaks it.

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

1. **Two calls.** Call 1: the model answers with `stop_reason: "tool_use"` and a `get_weather` block. J5 runs the function. Call 2: the history now includes the `tool_result`, and the model writes the answer (`stop_reason: "end_turn"`).
2. **`tool_use_id`.** Each `tool_use` block has an `id` (`toolu_...`); the `tool_result` carries the same value in `tool_use_id`. That is how several parallel tool calls stay apart.
3. **J5.** The model never runs anything itself; it can only ask. The harness decides whether to run it (your `y`), runs it, and sends the result back.

</details>
