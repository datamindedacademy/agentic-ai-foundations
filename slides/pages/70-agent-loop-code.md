---
outline: 70
tag: Build our own
source: 'lab/agent/mini/j5_02_tools.py, lines 72 to 92 (long lines wrapped for the slide)'
review: new
reviewNote: "New: the whole agent loop on one slide, with line numbers"
---

# The whole agent, in <span class="dm-accent">20 lines</span>

<div class="grid alc" style="grid-template-columns: minmax(0, 1fr) 12.5rem; gap: 0.9rem; align-items: start; margin-top: -0.4rem">
<div class="code">

```python {*}{lines:true}
def agent_loop(history):
    while True:
        response = client.messages.create(model=MODEL,
            system=SYSTEM, tools=TOOLS, messages=history, max_tokens=8000)
        history.append({"role": "assistant", "content": response.content})
        for block in response.content:
            if block.type == "text":
                print(block.text)
        if response.stop_reason != "tool_use":
            return
        results = []
        for block in response.content:
            if block.type == "tool_use":
                results.append({"type": "tool_result",
                    "tool_use_id": block.id, "content": run_tool(block)})
        history.append({"role": "user", "content": results})
history = []
while True:
    history.append({"role": "user", "content": input(">> ")})
    agent_loop(history)
```

</div>
<div class="flex flex-col gap-2 ann">
<div><span class="ln">3–4</span>Call the model with the history and the tools</div>
<div><span class="ln">5</span>Keep its answer in the history</div>
<div><span class="ln">9–10</span>No tool asked? Done, back to you</div>
<div><span class="ln">12–15</span>Run every tool it asked for</div>
<div><span class="ln">16</span>Send the results back, loop again</div>
<div class="navy"><span class="ln">17–20</span>The chat loop around it</div>
</div>
</div>

<style>
.alc .code .slidev-code { font-size: 0.85rem !important; line-height: 1.32 !important; margin: 0 !important; padding: 0.6rem 0.8rem !important; }
.ann > div { display: flex; align-items: baseline; gap: 0.5rem; padding: 0.35rem 0.6rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.95rem; line-height: 1.3; color: var(--dm-navy); }
.ann .ln { flex: none; min-width: 2.6rem; font-family: monospace; font-weight: 700; color: var(--dm-purple); }
.ann .navy { background: var(--dm-navy); border-color: var(--dm-navy); color: #fff; }
.ann .navy .ln { color: var(--dm-lavender); }
</style>

<!--
Before the exercises: this is all of it. The agent is this one function plus the chat loop. Lines 3 and 4: call the model with the whole history and the tool descriptions. Line 5: keep the answer, thinking and tool calls included. Lines 9 and 10: if the model didn't ask for a tool, we're done and it's your turn. Lines 12 to 15: run every tool it asked for, through the y/n prompt in run_tool. Line 16: send all the results back in one user turn, and go around again. Lines 17 to 20: the chat loop you built in step 1. Everything else in J5, and in Claude Code, is decoration around this: more tools, better permissions, smarter context.
-->
