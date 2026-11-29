# C03: Add a tool (15 min, main exercise)

## Goal

Add your own tool to J5 and watch the agent loop call it.

```
messages ──▶ model ──▶ stop_reason == "tool_use"? ──no──▶ answer
                ▲                  │ yes
                └── tool_result ◀── run the tool
```

> J5 runs real shell commands from here on. Read every command before you answer `y`, or work in a Codespace.

## Steps

1. Open [`starter.py`](starter.py): J5 v2 (the tools agent) with three TODOs. Run it once as it is (from `lab/`):
   ```bash
   uv run --project agent python C03-add-a-tool/starter.py
   ```
2. Read `starter.py` and find the three parts:
   - `TOOLS`: what the model is told (name, description, input schema)
   - `TOOL_HANDLERS`: tool name to Python function
   - `agent_loop`: call the model, run every `tool_use`, send back the `tool_result`s, repeat
3. Fill in TODO 1 to 3: a fake `get_weather(city)` that returns fixed data (no real API), one line in `TOOL_HANDLERS` and one entry in `TOOLS`.
4. Restart J5 and ask `Do I need an umbrella in Ghent?` Answer `y` when it asks to run `get_weather`.
5. Count the model calls in the viewer for that one question.
6. In the viewer, find the `tool_use` block in the response and the `tool_result` in the next request. How are they linked?
7. **Bonus: real weather.** Replace the fake data with [Open-Meteo](https://open-meteo.com), a free weather API that needs no key. It takes two calls: the geocoding API turns the city name into coordinates, and the forecast API gives the current weather for them. Use `urllib.request` from the standard library, so you don't need to install anything.

   Try both calls in a terminal first:
   ```bash
   # 1. City name -> coordinates (results[0].latitude, results[0].longitude)
   curl "https://geocoding-api.open-meteo.com/v1/search?name=Ghent&count=1"
   # 2. Coordinates -> current weather (in "current")
   curl "https://api.open-meteo.com/v1/forecast?latitude=51.05&longitude=3.72&current=temperature_2m,precipitation,wind_speed_10m"
   ```
   Then ask `Do I need an umbrella in Ghent right now?` and `Is it warmer in Lisbon or in Oslo?`

## Questions

1. How many model calls did the umbrella question take, and why that many?
2. How does the model know which `tool_result` belongs to which `tool_use`?
3. Who runs `get_weather`: the model or J5?
4. (bonus) Ask about two cities at once. How many `tool_use` blocks come back in one response, and how many model calls does it take?

## What to look for in the proxy

- Response: `stop_reason: "tool_use"` and a `tool_use` block with an `id`, a `name` and an `input`.
- Next request: a user message with a `tool_result` whose `tool_use_id` matches that `id`.
- The `tools` array: your `get_weather` schema is sent on every call.

## Done when

J5 answers the umbrella question with your fake weather, and you can point at the matching `id` and `tool_use_id` in the viewer. Keep `starter.py`: C04 breaks it.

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

**Bonus: real weather** (step 7):

```python
import json
import urllib.parse
import urllib.request


def get_json(url, **params):
    with urllib.request.urlopen(f"{url}?{urllib.parse.urlencode(params)}", timeout=10) as r:
        return json.load(r)


def get_weather(city):
    places = get_json("https://geocoding-api.open-meteo.com/v1/search", name=city, count=1).get("results")
    if not places:
        return f"Unknown city: {city}"  # goes back to the model as the tool result
    p = places[0]
    now = get_json("https://api.open-meteo.com/v1/forecast", latitude=p["latitude"], longitude=p["longitude"],
                   current="temperature_2m,precipitation,wind_speed_10m")["current"]
    return f"{p['name']}: {now['temperature_2m']}°C, {now['precipitation']} mm rain, wind {now['wind_speed_10m']} km/h"
```

`TOOLS` and `TOOL_HANDLERS` stay the same: the model never sees how a tool works inside, only its name, description and schema.

4. **Usually one response with two `tool_use` blocks** (one per city), so still two model calls: J5 runs both tools and sends both `tool_result`s back in one user turn. Smaller models sometimes ask one city at a time, which takes three calls.

</details>
