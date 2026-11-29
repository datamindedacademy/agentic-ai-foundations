---
tag: Build our own
source: 'agent/mini/j5_01_bash.py'
outline: 72
---

# Step 2 in code: run the tool, send back the result

<div class="lab-meta"><span class="pill">J5 v1</span><code>agent/mini/j5_01_bash.py</code> · <code>agent_loop</code>, shortened</div>

<div class="tc3">

```python {5-6|7-12|13}
while True:
    response = client.messages.create(model=MODEL, system=SYSTEM, tools=TOOLS,
                                      messages=history, max_tokens=8000)
    history.append({"role": "assistant", "content": response.content})
    if response.stop_reason != "tool_use":
        return                          # a text answer: back to you
    results = []
    for block in response.content:
        if block.type == "tool_use":
            output = run_bash(block.input["command"])
            results.append({"type": "tool_result",
                            "tool_use_id": block.id, "content": output})
    history.append({"role": "user", "content": results})  # and loop: call the model again
```

</div>

<style>
.tc3 .slidev-code { font-size: 0.95rem !important; line-height: 1.5 !important; padding: 0.8rem 1rem !important; }
</style>

<!--
The same three steps, now as code: about ten lines. Click through the highlights. 1: no tool_use, so it's a text answer: return to the prompt. 2: for every tool_use block, run the command and wrap the output in a tool_result with the same id. 3: the results go back as a user turn, and the while loop calls the model again. That's the whole agent loop. The print of the text blocks is left out here; the full file is j5_01_bash.py.
-->
