# C05: Tool descriptions and a mini eval (15 min, medium)

## Goal

Measure how well each model picks the right tool, make the vague tool descriptions better, and measure again. Then pick the model that does the job for the least money, and see why "price per token" is not the same as "cost per question".

## Steps

1. Copy the starter: [`starter.py`](starter.py) is J5 v2 plus two fake weather tools, `wx_query(city)` for the weather now and `wx_query_ext(city, n)` for a forecast, both described as just `"Gets weather."`. The file reader is called `fs_get`. The names are cryptic on purpose, like many internal APIs: the model can't guess from them, so the descriptions have to do the work. From `lab/`:
   ```bash
   cp C05-tool-descriptions/starter.py C05-tool-descriptions/my_agent.py
   ```
2. Run the eval: [`eval.py`](eval.py) asks the five questions below to every workshop model (twice each), checks which tool each model asks for, and adds up tokens, cost and time. Nothing gets executed.
   ```bash
   uv run --project agent python C05-tool-descriptions/eval.py
   ```

   | # | Question | Expected |
   |---|---|---|
   | 1 | Do I need an umbrella in Ghent right now? | `wx_query` |
   | 2 | Will it rain in Leuven this weekend? | `wx_query_ext` |
   | 3 | What's in README.md? | `fs_get` (not `bash cat`) |
   | 4 | What's the weather in Ghent and Brussels? | `wx_query` (twice) |
   | 5 | What is the capital of Belgium? | no tool |

   You get one row per model. Every question is asked twice, so each question gets two marks (`✓✓` = right both times, `✓✗` = right once) and the score is out of 10 (5 questions x 2). `in` and `out` are the tokens for all 10 calls, `cost $` is what they cost together, `$ / 1k q` is that cost scaled to 1,000 questions and `s / q` is the average time per question.

   Write down the score, `$ / 1k q` and `s / q` per model in the table under step 6: that is round 1.
3. Find out what went wrong behind each `✗`: run the eval again for the model with the most `✗`s, with `-v`. It then prints every answer: which tool the model asked for, next to the one it should have picked. Open one of those calls in the viewer too. For example:
   ```bash
   uv run --project agent python C05-tool-descriptions/eval.py --models google/gemma-4-26b-a4b-it -v
   ```
   Results vary from run to run, so your weakest model may be a different one.
4. Rewrite **only** the `description` strings in `TOOLS` in `my_agent.py`. No other code changes, no system prompt changes. Start with the tools behind your `✗`s: `wx_query` and `wx_query_ext` are both just `"Gets weather."`, and `fs_get` is just `"Read a file."`. For each one, write in a sentence or two:
   - **what** it returns (current weather? a forecast? what is `n`?)
   - **when** to use it ("now", "this weekend", "to read a file")
   - **what to use instead** for the other case ("for later days use `wx_query_ext`", "use this instead of `bash cat`")
5. Run the eval again (round 2). Which models improved, and by how much?
6. Pick a model: the cheapest one that scores full marks in round 2. Compare its cost per 1,000 questions and its speed with the others. Is the model with the lowest price per token also the cheapest per question?

   | `MODEL_ID` | Round 1 score | Round 2 score | $ / 1k q | s / q |
   |---|---|---|---|---|
   | `qwen/qwen3.5-9b` | | | | |
   | `anthropic/claude-haiku-5.5` | | | | |
   | `google/gemma-4-26b-a4b-it` | | | | |
   | `mistralai/ministral-3b-2512` | | | | |
   | `deepseek/deepseek-v4.1-flash` | | | | |

Optional: chat with your agent (`uv run --project agent python C05-tool-descriptions/my_agent.py`) and try a question the eval doesn't cover, such as `Should I take a jacket to Ghent tomorrow morning?`

## Questions

1. Where does the model see your descriptions? Where does it *not* see your Python code?
2. What makes a description good enough to pick between two similar tools?
3. Why are the tool names cryptic in this exercise? What would change with names like `get_weather` and `get_forecast`?
4. Is the model with the lowest price per token also the cheapest per question? Why not?
5. Five questions with an expected answer and a score: what is this, in testing terms? What would you need before trusting the result?

## What to look for in the proxy

- The `tools` array: your new descriptions, word for word. That is the only thing the model knows about your tools.
- The response: which `tool_use` `name` it picked, and the `input` (does it fill `n` for the weekend?).
- `usage.output_tokens` for a model that thinks before it answers (qwen) next to one that doesn't: the thinking is billed as output.

## Done when

You ran the eval twice, the weaker models scored better in round 2 without any change but the descriptions, and you can name the cheapest model that passes and why it is the cheapest.

<details><summary>Solution</summary>

1. The model only sees `tools` in the request: name, description and input schema. The handler code never leaves your machine. A tool description is part of the prompt.
2. Say **when** to use the tool, and point to the **alternative** for the other case:

   ```python
   {"name": "wx_query",
    "description": "Current weather for one city, right now: temperature, sky, rain. "
                   "Use for 'now' or 'today'. For later days use wx_query_ext. Call once per city.",
    "input_schema": schema(city="string")},
   {"name": "wx_query_ext",
    "description": "Weather forecast for one city for the next n days (1 to 7). "
                   "Use for tomorrow, the weekend or later. For the weather right now use wx_query.",
    "input_schema": schema(city="string", n="integer")},
   {"name": "fs_get",
    "description": "Read a text file in the working folder and return its contents. "
                   "Use this instead of bash cat or head to read files.",
    "input_schema": schema(path="string")},
   ```

   Question 5 needs no tool. With "when to use" wording, no description fits "capital of Belgium", which makes a needless tool call less likely.
3. With names like `get_weather` and `get_forecast` and a parameter called `days`, a strong model fills in the gaps itself, so vague descriptions cost it little and every model scores high in round 1. Cryptic names take that crutch away, as many real internal APIs and MCP servers do, and then only the description tells the model what a tool is for. In your own tools, use clear names **and** clear descriptions: good descriptions let a cheaper, faster model do the job, and they keep working when you add tools that are harder to tell apart.
4. Not necessarily. The cost per question is input tokens times the input price plus output tokens times the output price. A model that thinks before it answers spends output tokens on that thinking, so a model with a low price per token can still cost more per question, and take longer. Compare `$ / 1k q` and `s / q`, not the price list. On five questions the differences are fractions of a cent; multiply by thousands of calls a day and they are not.
5. A **mini eval**: fixed inputs, an expected behaviour, a score, and a change you measure against it. Before you trust it: more and harder questions that look like real use, several runs per question (results vary from run to run, which is why the eval asks twice), and a check that the questions don't all test the same thing. Real teams run the same loop at scale before they change a prompt, a tool or a model. More on this in the agent evaluation module.

</details>
