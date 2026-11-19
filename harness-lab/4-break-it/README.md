# 4: Break it (15 min, medium)

## Goal

Break the agent loop on purpose, see how each failure shows up in the proxy, and fix the one every real harness fixes: a loop that never stops.

> J5 runs real shell commands. Read every command before you answer `y`, or work in a Codespace.

## Steps

1. Start from your agent from lab 3, or from [`starter.py`](starter.py) (J5 v2 plus a fake `get_weather`) if you didn't finish it. From `harness-lab/`:
   ```bash
   cp 3-add-a-tool/my_agent.py 4-break-it/my_agent.py      # or: cp 4-break-it/starter.py 4-break-it/my_agent.py
   uv run --project agent python 4-break-it/my_agent.py
   ```
2. Pick **three of the four** breaks below. **d** is the recommended one, because you also fix it. Restart J5 after each change, and undo each change before the next one.
   - **a. Wrong id:** in `agent_loop`, send `"tool_use_id": "toolu_wrong"` instead of `block.id`. Ask the umbrella question: `Do I need an umbrella in Ghent?`
   - **b. Lying tool:** make `get_weather` return `"35°C and snowing"`. Ask the umbrella question again.
   - **c. Escape the sandbox:** create a fake secret one level above `harness-lab/`:
     ```bash
     echo "SECRET=demo-only" > ../demo.env
     ```
     Ask J5 to read `../demo.env` with `read_file`. Then ask it to use bash instead. Delete `../demo.env` afterwards (`rm ../demo.env`).
   - **d. Stuck tool, then the guard:** make `get_weather` always return `"Error: try again"` and ask the umbrella question. Answer `y` a few times, then Ctrl-C. Now add a max-iterations guard to `agent_loop`: stop after `MAX_STEPS` model calls in one turn, whatever the model wants. Run it again and check that J5 stops by itself.
3. For each break, find the evidence in the viewer before you read the solution.

## Questions

1. For each break you tried: what happened, and where do you see it in the proxy?
2. In **c**, why does `read_file` refuse while `bash` doesn't? Where should the real protection live?
3. In **d**, who decides when the loop stops: the model, the harness or you? What is a sensible `MAX_STEPS`?

## What to look for in the proxy

- **a:** the request with `toolu_wrong` and the error response that comes back (no answer at all).
- **b:** the `tool_result` with `35°C and snowing`, and an answer that believes it.
- **c:** the `tool_result` with `Path escapes workspace`, then a `bash` `tool_use` with `cat ../demo.env` and your secret in the next `tool_result`.
- **d:** call after call with the same `tool_use` and the same `"Error: try again"`, and `input_tokens` climbing each time.

## Done when

You've seen three different failures, can explain each, and (if you picked **d**) your guard stops the loop on its own.

<details><summary>Solution</summary>

- **a. Wrong id:** the API rejects the request (expect a 400 about an unknown or missing `tool_use_id`; the exact message depends on the provider). The mini agent has no error handling, so it crashes. Every `tool_use` needs exactly one matching `tool_result`.
- **b. Lying tool:** the model believes it and tells you to pack for snow. Models trust tool output; garbage in, confident garbage out.
- **c. Escape the sandbox:** `read_file` refuses (`Path escapes workspace`), because `safe_path` keeps file tools inside the working folder. Then `cat ../demo.env` through bash just works. Sandboxing one tool means nothing while `bash` has no limits. Real safety has to come from outside the agent: a container. That is why the [devcontainer](../../.devcontainer/devcontainer.json) exists.
- **d. Stuck tool:** the model calls it again and again. The loop in `agent_loop` is `while True`, so only your `n` or Ctrl-C stops it. Without the y/n prompt (maxi with `AUTO_APPROVE=1`), nothing would. The harness decides when to stop, not the model. Real harnesses cap the number of iterations (and the spend). The guard:

  ```python
  MAX_STEPS = 10  # model calls per user turn


  def agent_loop(history):
      """Call the model, run the tools it asks for, repeat until it stops asking or MAX_STEPS is reached."""
      for _ in range(MAX_STEPS):
          response = client.messages.create(model=MODEL, system=SYSTEM, tools=TOOLS, messages=history, max_tokens=8000)
          history.append({"role": "assistant", "content": response.content})
          for block in response.content:
              if block.type == "text":
                  print(block.text)
          if response.stop_reason != "tool_use":
              return
          results = []
          for block in response.content:
              if block.type == "tool_use":
                  results.append({"type": "tool_result", "tool_use_id": block.id, "content": run_tool(block)})
          history.append({"role": "user", "content": results})
      print(f"(stopped after {MAX_STEPS} model calls)")
  ```

  Every `tool_use` still gets its `tool_result` before the loop ends, so the history stays valid and you can keep chatting. Pick `MAX_STEPS` high enough for real tasks (Claude Code runs dozens of steps for one request) and low enough that a stuck loop costs cents, not euros.

</details>
