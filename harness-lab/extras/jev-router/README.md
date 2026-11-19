# Extra: A Jev router

**Difficulty: Advanced** · 45 min · design first, then build

## Goal

Split one agent step over two models: a small decision model (Jev) picks the tool, a bigger model writes the answer. There is no code for this in the repo: this is an idea and a sketch, you build the rest.

## Background

`typesafe/jev-1.14` on OpenRouter is a decision model, not a text model. It doesn't use the Messages API but its own endpoint, `POST /api/alpha/decisions`. You send one `state` (the situation, as text) and one or more typed questions; it returns a probability per option and no text. Question types: `choice` (pick one of your options, listed in `criteria`), `noul` (yes/no, returns the probability of yes) and `score`. It works with your workshop key and costs about $0.00002 per call.

```bash
curl -s https://openrouter.ai/api/alpha/decisions \
  -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
  -H 'content-type: application/json' \
  -d '{"model": "typesafe/jev-1.14",
    "state": "User: What is in README.md?",
    "questions": {"tool": {"type": "choice",
      "instructions": "Which tool should the agent call next?",
      "criteria": {"bash": "Run a shell command",
        "read_file": "Read a file from disk",
        "answer": "No tool needed, answer directly"}}}}'
```

Expected: `"choice": "read_file"` with a probability near 1.

## Steps

1. Run the `curl` above (with your key in `ANTHROPIC_API_KEY`). Change the state to `User: What is the capital of Belgium?` and check that it picks `answer`.
2. **Design** (on paper, 10 min): what does Jev need to see in `state` to pick a tool, and what can you leave out? What does the big model need? Who fills in the tool's arguments, since Jev only picks a name?
3. Copy J5 v2 into this folder (from `harness-lab/`):
   ```bash
   cp agent/mini/j5_02_tools.py extras/jev-router/my_agent.py
   ```
4. Write `decide(history)` that turns the history into a `state` string, asks Jev which tool to call (or `answer`), and returns the choice and its probability.
5. Change `agent_loop`: ask Jev first. If it says `answer` with high confidence, call the big model **without** `tools` to write the reply. Otherwise call the big model with only the chosen tool in `tools`, so it fills in the arguments. Below a confidence threshold (say 0.8), fall back to the normal loop with all tools.
6. Compare with plain J5 on the five questions from [lab 5](../../5-tool-descriptions/): score, number of calls and cost.

## Questions

1. What did your router get right that the plain agent got wrong, or the other way round?
2. How many calls and tokens per question, compared with plain J5?
3. Why would a production harness route at all, if one big model can do everything?

## What to look for in the proxy

- The big model's requests: `tools` holds one tool, or none at all. Fewer tool definitions means fewer input tokens.
- The Jev calls go to `/api/alpha/decisions`, not `/v1/messages`, so the call viewer (:8082) doesn't show them. If you send them through the proxy (`ANTHROPIC_BASE_URL` + `/alpha/decisions`), mitmweb at <http://127.0.0.1:8081> does.

## Done when

Your router answers the five lab 5 questions, and you can say per question which model decided and which model wrote.

<details><summary>Solution sketch</summary>

```python
import httpx

DECISIONS_URL = os.environ["ANTHROPIC_BASE_URL"] + "/alpha/decisions"  # through the proxy, ends in /api
TOOL_NAMES = [t["name"] for t in TOOLS]


def to_state(history):
    lines = []
    for m in history[-6:]:  # Jev only needs the recent situation
        if isinstance(m["content"], str):
            lines.append(f"{m['role'].capitalize()}: {m['content']}")
        else:
            for b in m["content"]:
                text = b.get("content") if isinstance(b, dict) else getattr(b, "text", None)
                if text:
                    lines.append(f"{m['role'].capitalize()}: {str(text)[:500]}")
    return "\n".join(lines)


def decide(history):
    criteria = {t["name"]: t["description"] for t in TOOLS} | {"answer": "No tool needed, answer directly"}
    r = httpx.post(DECISIONS_URL, timeout=30,
                   headers={"Authorization": f"Bearer {os.environ['ANTHROPIC_API_KEY']}"},
                   json={"model": "typesafe/jev-1.14", "state": to_state(history),
                         "questions": {"tool": {"type": "choice",
                                                "instructions": "Which tool should the agent call next?",
                                                "criteria": criteria}}})
    r.raise_for_status()
    a = r.json()["answers"]["tool"]
    return a["choice"], a["confidence"]


def agent_loop(history):
    while True:
        choice, confidence = decide(history)
        if confidence < 0.8:
            tools = TOOLS                                    # unsure: let the big model choose
        elif choice == "answer":
            tools = []                                       # no tool: just write
        else:
            tools = [t for t in TOOLS if t["name"] == choice]  # one tool: the big model fills the arguments
        kwargs = {"tools": tools} if tools else {}
        response = client.messages.create(model=MODEL, system=SYSTEM, messages=history, max_tokens=8000, **kwargs)
        # ... the rest as in J5 v2: print text, stop unless tool_use, run tools, append tool_results ...
```

`httpx` comes with the `anthropic` package, so no new dependency. This is a sketch: it's not tested in the repo, and the exact response fields may differ from the ones above; print `r.json()` once and adjust.

1. The router mostly helps weak big models: with one tool in `tools`, they can't pick the wrong one. It hurts when Jev's guess is wrong and confident.
2. One extra call per step, but Jev's is tiny (a few hundred tokens, a fraction of a cent), and the big model's request shrinks when `tools` holds one definition or none.
3. Cost and speed: a cheap, fast decision for the routine choice, the expensive model only for writing. Claude Code does the same with side calls to a small model (see the hidden call in [inspect-claude-code](../inspect-claude-code/)).

</details>
