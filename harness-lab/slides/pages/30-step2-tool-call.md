---
tag: Build our own
source: 'agent/mini/j5_01_bash.py · with logging: agent/maxi/j5_01_bash.py'
outline: 30
---

# Step 2: add a tool call

<div class="grid ho" style="grid-template-columns: 1.15fr 1fr; gap: 1.2rem; align-items: start">
<div>

```python
while True:
    r = client.messages.create(model=MODEL, max_tokens=1000,
        tools=TOOLS, messages=history)
    history.append({"role": "assistant", "content": r.content})
    if r.stop_reason != "tool_use":
        break  # done: show the answer
    results = [{"type": "tool_result",
        "tool_use_id": b.id,
        "content": run_bash(b.input["command"])}
        for b in r.content if b.type == "tool_use"]
    history.append({"role": "user", "content": results})
```

</div>
<div class="steps">
<div class="st"><span class="n">1</span><b>The model asks</b> <span class="dm-muted">It can only return a <code>tool_use</code> block.</span></div>

```json {3}
"stop_reason": "tool_use",
"content": [{ "type": "tool_use",
    "id": "toolu_01",
    "name": "bash",
    "input": { "command": "ls *.py | wc -l" } }]
```

<div class="run"><span class="i-ph-hand-bold"></span><b>You run it</b> <span class="dm-muted">Your code runs it, on your machine.</span></div>
<div class="st"><span class="n">2</span><b>Loop until done</b> <span class="dm-muted">Results go back as a user turn.</span></div>

```json {3}
{ "role": "user", "content": [
  { "type": "tool_result",
    "tool_use_id": "toolu_01",
    "content": "7" } ] }
```

</div>
</div>

<style>
.ho .slidev-code { font-size: 0.74rem !important; line-height: 1.45 !important; }
.steps { display: flex; flex-direction: column; gap: 0.35rem; font-size: 0.72rem; }
.steps .slidev-code-wrapper { margin: 0 !important; }
.steps .st { display: flex; align-items: center; gap: 0.45rem; margin-top: 0.1rem; }
.steps .st .n { flex: none; width: 1.3rem; height: 1.3rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 0.7rem; display: flex; align-items: center; justify-content: center; }
.steps .run { display: flex; align-items: center; gap: 0.4rem; padding: 0.3rem 0.7rem; margin-left: 1.4rem; border-left: 2px dashed var(--dm-purple); }
.steps .run [class^="i-ph"] { color: var(--dm-purple); font-size: 1rem; }
.steps b { color: var(--dm-navy); }
.steps .slidev-code .dishonored { opacity: 0.6 !important; }
.steps .slidev-code .highlighted { font-weight: 700; background: #e5e6ff; border-radius: 3px; }
</style>

<!--
TOOLS is one dict: name "bash", a description, and an input_schema with a required "command" string. Test prompt: "how many Python files are in this repo, and which is the longest?" Then count the model calls in the proxy for that one question. Small models are flaky at tool calls: if qwen refuses, switch MODEL_ID to anthropic/claude-haiku-5.5. The right column pairs the two halves: the tool_use block the model returns and the tool_result the harness sends back carry the same id; the id and the result "7" are illustrative.
-->
