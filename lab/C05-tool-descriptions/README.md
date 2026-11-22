# C05: Tool descriptions are prompts (15 min, medium)

## Goal

Raise the agent's score on picking the right tool by changing nothing but the tool descriptions. Then run the same test on several models and pick the cheapest one that passes.

## Steps

1. Start from the starter: [`starter.py`](starter.py) is `agent/mini/j5_02_tools.py` plus a fake `get_weather(city)` and an overlapping `get_forecast(city, days)`, both described as just `"Gets weather."`. (Or add `get_forecast` to your own `C03-add-a-tool/my_agent.py`.)
   ```bash
   cp C05-tool-descriptions/starter.py C05-tool-descriptions/my_agent.py
   uv run --project agent python C05-tool-descriptions/my_agent.py
   ```
2. Ask the five questions below, one at a time. The y/n prompt shows which tool the model picked and with what input; that is your score. Answer `y` for the weather tools and `read_file`, `n` for anything else. Restart J5 (Ctrl-C) between questions, so earlier answers don't help.
3. Score round 1: one point per question where the model picks the expected tool.

   | # | Question | Expected | Round 1 | Round 2 |
   |---|---|---|---|---|
   | 1 | Do I need an umbrella in Ghent right now? | `get_weather` | | |
   | 2 | Will it rain in Leuven this weekend? | `get_forecast` | | |
   | 3 | What's in README.md? | `read_file` (not `bash cat`) | | |
   | 4 | What's the weather in Ghent and Brussels? | `get_weather` twice | | |
   | 5 | What is the capital of Belgium? | no tool | | |
4. Rewrite **only** the `description` strings in `TOOLS` in `my_agent.py`. No other code changes, no system prompt changes.
5. Restart J5 and score round 2.
6. **Compare models** (a poor man's benchmark). Keep your round 2 descriptions and run the same five questions on at least three models, including the default. `MODEL_ID` set inline wins over `.env`:
   ```bash
   MODEL_ID=anthropic/claude-haiku-5.5 uv run --project agent python C05-tool-descriptions/my_agent.py
   ```
   Before each model, press **Clear** in the viewer, so the calls on screen are that model's only. Add up `input_tokens` and `output_tokens` over the five questions and compute the cost with the prices in [docs/openrouter.md](../docs/openrouter.md#workshop-models): tokens / 1,000,000 times the price.

   | `MODEL_ID` | Score (/5) | input_tokens | output_tokens | Cost ($) |
   |---|---|---|---|---|
   | `qwen/qwen3.5-9b` | | | | |
   | `anthropic/claude-haiku-5.5` | | | | |
   | `mistralai/ministral-3b-2512` | | | | |
   | `deepseek/deepseek-v4.1-flash` | | | | |
7. Pick the cheapest model that gets all five. Compare your pick with your neighbours'.

## Questions

1. Where does the model see your descriptions? Where does it *not* see your Python code?
2. What makes a description good enough to pick between two similar tools?
3. Five questions with an expected answer and a score: what is this, in testing terms?
4. Which model did you pick, and would you still pick it if the questions were harder or the price per call didn't matter?

## What to look for in the proxy

- The `tools` array: your new descriptions, word for word. That is the only thing the model knows about your tools.
- The response: which `tool_use` `name` it picked, and the `input` (does it fill `days` for the weekend?).
- Question 4: two `tool_use` blocks in one response, or two calls in a row.
- The `model` field in each request and `usage` in each response: that is your comparison data.

## Done when

The score went up without changing any code but the descriptions, and your comparison table names the cheapest model that gets all five.

<details><summary>Solution</summary>

1. The model only sees `tools` in the request: name, description and input schema. The handler code never leaves your machine. A tool description is part of the prompt.
2. Say **when** to use the tool, and point to the **alternative** for the other case:

   ```python
   {"name": "get_weather",
    "description": "Current weather for one city, right now: temperature, sky, rain. "
                   "Use for 'now' or 'today'. For later days use get_forecast. Call once per city.",
    "input_schema": schema(city="string")},
   {"name": "get_forecast",
    "description": "Weather forecast for one city for the next 1 to 7 days. "
                   "Use for tomorrow, the weekend or later. For the weather right now use get_weather.",
    "input_schema": schema(city="string", days="integer")},
   {"name": "read_file",
    "description": "Read a text file in the working folder and return its contents. "
                   "Use this instead of bash cat or head to read files.",
    "input_schema": schema(path="string")},
   ```

   Question 5 needs no tool. With "when to use" wording, no description fits "capital of Belgium", which makes a needless tool call less likely. Expect small models (qwen 9b, ministral 3b) to gain the most from better descriptions; strong models may score well even with vague ones. Results vary from run to run: ask each question twice if you have time.
3. A **mini eval**: fixed inputs, an expected behaviour, a score, and a change you measure against it. Real harness teams run the same thing at scale before they change a prompt, a tool or a model.
4. **The model comparison** is the same eval with the model as the variable. Haiku and DeepSeek will likely get all five with good descriptions, qwen 9b to get most, and ministral 3b to miss some (often question 4 or 5). The cost per question is a fraction of a cent for all of them, so on five questions the differences are tiny; multiply by thousands of calls a day and they are not. A small model that passes is the cheaper choice, but only for this test: harder questions need a new eval, not a guess. Results vary from run to run, so a model that scores 5 once may not do it every time.

</details>
