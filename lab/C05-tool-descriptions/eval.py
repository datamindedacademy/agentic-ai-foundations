"""C05 mini eval: ask five questions to several models and check which tool each one picks.

Run from lab/ (it reads .env from there):
    uv run --project agent python C05-tool-descriptions/eval.py
    uv run --project agent python C05-tool-descriptions/eval.py --repeat 3 --models qwen/qwen3.5-9b,anthropic/claude-haiku-5.5 -v

It uses the TOOLS and SYSTEM from my_agent.py in this folder (or starter.py if you haven't made a copy yet).
Every question is one model call: nothing is executed, we only look at which tool the model asks for.
"""
import argparse
import importlib.util
import time
from pathlib import Path

HERE = Path(__file__).parent
SOURCE = HERE / "my_agent.py" if (HERE / "my_agent.py").exists() else HERE / "starter.py"
_spec = importlib.util.spec_from_file_location("agent", SOURCE)
agent = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(agent)

# (question, expected tool calls, check on the list of tool names the model asked for)
QUESTIONS = [
    ("Do I need an umbrella in Ghent right now?", "wx_query", lambda t: t == ["wx_query"]),
    ("Will it rain in Leuven this weekend?", "wx_query_ext", lambda t: t == ["wx_query_ext"]),
    ("What's in README.md?", "fs_get", lambda t: t == ["fs_get"]),
    ("What's the weather in Ghent and Brussels?", "wx_query (x2)", lambda t: bool(t) and set(t) == {"wx_query"}),
    ("What is the capital of Belgium?", "no tool", lambda t: t == []),
]

# $ per million tokens (input, output), from docs/openrouter.md. Check openrouter.ai/models for today's prices.
PRICES = {
    "qwen/qwen3.5-9b": (0.10, 0.15),
    "anthropic/claude-haiku-5.5": (0.10, 0.50),
    "google/gemma-4-26b-a4b-it": (0.09, 0.30),
    "mistralai/ministral-3b-2512": (0.10, 0.10),
    "deepseek/deepseek-v4.1-flash": (0.15, 0.60),
}


def ask(model, question):
    """One call. Returns (tool names asked for, input tokens, output tokens, seconds)."""
    t0 = time.perf_counter()
    r = agent.client.messages.create(model=model, system=agent.SYSTEM, tools=agent.TOOLS, max_tokens=2000,
                                     messages=[{"role": "user", "content": question}])
    tools = [b.name for b in r.content if b.type == "tool_use"]
    return tools, r.usage.input_tokens, r.usage.output_tokens, time.perf_counter() - t0


def run(models, repeat, verbose):
    print(f"Tools from {SOURCE.name} · {len(QUESTIONS)} questions x {repeat} per model · one dot per model call\n")
    rows = []
    for model in models:
        passed = calls = tin = tout = 0
        secs = 0.0
        marks = []
        if not verbose:
            print(f"  {model:<30} ", end="", flush=True)
        for i, (question, expected, check) in enumerate(QUESTIONS, 1):
            mark = ""
            for _ in range(repeat):
                try:
                    tools, i_tok, o_tok, s = ask(model, question)
                except Exception as e:  # a failing call counts as a miss
                    tools, i_tok, o_tok, s = [f"error: {type(e).__name__}"], 0, 0, 0.0
                ok = check(tools)
                passed += ok
                calls += 1
                tin, tout, secs = tin + i_tok, tout + o_tok, secs + s
                mark += "✓" if ok else "✗"
                if verbose:
                    print(f"  {model} · Q{i} {'✓' if ok else '✗'} expected {expected}, got {tools or 'no tool'}")
                else:
                    print(".", end="", flush=True)
            marks.append(mark)
        if not verbose:
            print(f" {passed}/{calls}")
        p_in, p_out = PRICES.get(model, (0, 0))
        cost = (tin * p_in + tout * p_out) / 1_000_000
        rows.append((model, passed, calls, " ".join(marks), tin, tout, cost, secs / max(calls, 1)))

    print(f"\n{'model':<30} {'score':>7}  {'Q1 Q2 Q3 Q4 Q5':<{6 * len(QUESTIONS)}} {'in':>7} {'out':>6} {'cost $':>9} {'$ / 1k q':>9} {'s / q':>6}")
    for model, passed, calls, marks, tin, tout, cost, avg in rows:
        per_k = cost / calls * 1000 if calls else 0
        price = "" if model in PRICES else "  (no price in PRICES)"
        print(f"{model:<30} {passed:>3}/{calls:<3}  {marks:<{6 * len(QUESTIONS)}} {tin:>7} {tout:>6} {cost:>9.5f} {per_k:>9.3f} {avg:>6.2f}{price}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--models", default=",".join(PRICES), help="comma-separated MODEL_IDs (default: the workshop models)")
    ap.add_argument("--repeat", type=int, default=2, help="ask every question this many times (default 2)")
    ap.add_argument("-v", "--verbose", action="store_true", help="print every answer")
    args = ap.parse_args()
    run([m.strip() for m in args.models.split(",") if m.strip()], args.repeat, args.verbose)
