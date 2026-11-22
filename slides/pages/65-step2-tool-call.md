---
tag: Build our own
source: 'agent/mini/j5_01_bash.py · with logging: agent/maxi/j5_01_bash.py'
outline: 65
review: keep
---

# Step 2: add a tool call

<div class="lab-meta"><span class="pill">J5 v1</span><code>agent/mini/j5_01_bash.py</code></div>

<div class="grid tc2" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.2rem; align-items: start">
<div class="flex flex-col gap-2">
<div class="ts"><span class="n">1</span><div><b>You describe the tool</b>Name, description, input schema: sent on every call.</div></div>
<div v-click="1" class="ts"><span class="n">2</span><div><b>The model asks</b><code>stop_reason: "tool_use"</code>, with an <code>id</code>.</div></div>
<div v-click="2" class="ts"><span class="n">3</span><div><b>Your code runs it</b>Sent back as a user turn, same <code>id</code>.</div></div>
<div v-click="2" class="callout mt-1">Loop until <code>stop_reason</code> isn't <code>tool_use</code>.</div>
</div>
<div class="panels">
<div v-click.hide="1" class="pnl">
<div class="lb">TOOLS · sent with the request</div>

```python
TOOLS = [{
    "name": "bash",
    "description": "Run a shell command.",
    "input_schema": {
        "type": "object",
        "properties": {
            "command": {"type": "string"}},
        "required": ["command"]},
}]
```

</div>
<div v-click="1" class="pnl"><div v-click.hide="2">
<div class="lb">The model's response</div>

```json {5}
{
  "stop_reason": "tool_use",
  "content": [{
    "type": "tool_use",
    "id": "toolu_01",
    "name": "bash",
    "input": {"command": "ls *.py | wc -l"}
  }]
}
```

</div></div>
<div v-click="2" class="pnl">
<div class="lb">Your next request: a user turn</div>

```json {5}
{
  "role": "user",
  "content": [{
    "type": "tool_result",
    "tool_use_id": "toolu_01",
    "content": "7"
  }]
}
```

</div>
</div>
</div>

<style>
.tc2 .panels { display: grid; }
.tc2 .pnl { grid-area: 1 / 1; }
.tc2 .lb { font-size: 0.85rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dm-purple); margin-bottom: 0.3rem; }
.tc2 .slidev-code { font-size: 1.05rem !important; line-height: 1.45 !important; padding: 0.7rem 1rem !important; }
.tc2 .slidev-code .highlighted { font-weight: 700; background: #e5e6ff; border-radius: 3px; }
.tc2 .slidev-code .dishonored { opacity: 0.65 !important; }
.ts { display: flex; gap: 0.7rem; align-items: flex-start; padding: 0.5rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 1rem; line-height: 1.35; color: var(--dm-muted); }
.ts b { display: block; font-size: 1.1rem; color: var(--dm-navy); }
.ts .n { flex: none; margin-top: 0.1rem; width: 1.4rem; height: 1.4rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 0.85rem; display: flex; align-items: center; justify-content: center; }
</style>

<!--
TOOLS is one dict: name "bash", a description, and an input_schema with a required "command" string. Test prompt: "how many Python files are in this repo, and which is the longest?" Then count the model calls in the proxy for that one question. Small models are flaky at tool calls: if qwen refuses, switch MODEL_ID to anthropic/claude-haiku-5.5.

Three clicks, one piece of JSON each. 1: the tool definition you send along (TOOLS). 2: the model answers with stop_reason tool_use and a tool_use block with an id. 3: your code runs the command and sends a tool_result back as a user turn, with the same id. Then the loop repeats until stop_reason isn't tool_use. The id and the result "7" are illustrative. This is J5 v1, j5_01_bash.py.
-->
