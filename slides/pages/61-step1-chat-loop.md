---
tag: Build our own
source: 'Same loop: agent/mini/j5_00_vanilla.py · with logging and tokens: agent/maxi/j5_00_vanilla.py'
outline: 62
review: new
reviewNote: "Reworked: new lines highlighted per click, line numbers"
---

# Step 1: a simple chat loop

<div class="lab-meta"><span class="pill">J5 v0</span><code>agent/mini/j5_00_vanilla.py</code></div>

<div class="grid b0" style="grid-template-columns: 16.5rem minmax(0, 1fr); gap: 1.2rem; align-items: start">
<div>
<div class="fl">
<div :class="{ hl: $clicks < 7 && $clicks === 0 }"><span class="n">1</span>Client and system prompt</div>
<div v-click="1" :class="{ hl: $clicks < 7 && $clicks === 1 }"><span class="n">2</span>Start an empty history</div>
<div v-click="2" :class="{ hl: $clicks < 7 && $clicks === 2 }"><span class="n">3</span>Read your input</div>
<div v-click="3" :class="{ hl: $clicks < 7 && $clicks === 3 }"><span class="n">4</span>Call the model</div>
<div v-click="4" :class="{ hl: $clicks < 7 && $clicks === 4 }"><span class="n">5</span>Append the answer</div>
<div v-click="5" :class="{ hl: $clicks < 7 && $clicks === 5 }"><span class="n">6</span>Print the text</div>
<div v-click="6" class="loop" :class="{ hl: $clicks < 7 && $clicks === 6 }"><span class="i-ph-arrow-counter-clockwise-bold"></span>Loop: back to 3</div>
</div>
<p v-click="6" class="mem">Memory is just the list you resend.</p>
<div v-click="7"></div>
</div>
<div class="code">
<div :class="{ hl: $clicks < 7 && $clicks === 0 }">

```python {*}{lines:true,startLine:1}
from anthropic import Anthropic
client = Anthropic()  # reads ANTHROPIC_BASE_URL
SYSTEM = "You are J5, a coding agent. Be brief."
```

</div>
<div v-click="1" :class="{ hl: $clicks < 7 && $clicks === 1 }">

```python {*}{lines:true,startLine:4}
history = []
```

</div>
<div v-click="6" :class="{ hl: $clicks < 7 && $clicks === 6 }">

```python {*}{lines:true,startLine:5}
while True:
```

</div>
<div v-click="2" :class="{ hl: $clicks < 7 && $clicks === 2 }">

```python {*}{lines:true,startLine:6}
    history.append({"role": "user",
                    "content": input("> ")})
```

</div>
<div v-click="3" :class="{ hl: $clicks < 7 && $clicks === 3 }">

```python {*}{lines:true,startLine:8}
    r = client.messages.create(model=MODEL,
        system=SYSTEM, messages=history,
        max_tokens=1000)
```

</div>
<div v-click="4" :class="{ hl: $clicks < 7 && $clicks === 4 }">

```python {*}{lines:true,startLine:11}
    history.append({"role": "assistant",
                    "content": r.content})
```

</div>
<div v-click="5" :class="{ hl: $clicks < 7 && $clicks === 5 }">

```python {*}{lines:true,startLine:13}
    for b in r.content:  # skip the thinking block
        if b.type == "text": print(b.text)
```

</div>
</div>
</div>

<style>
.b0 .code { padding: 0.6rem 0; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; }
.b0 .code .slidev-code { font-size: 1rem !important; line-height: 1.3 !important; margin: 0 !important; padding: 0 1rem !important; border: none !important; border-radius: 0 !important; background: transparent !important; }
.b0 .code .slidev-code-wrapper { margin: 0 !important; }
.fl { display: flex; flex-direction: column; gap: 0.35rem; }
.fl > div { display: flex; align-items: center; gap: 0.6rem; padding: 0.3rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 1.05rem; color: var(--dm-navy); }
.fl .n { flex: none; width: 1.4rem; height: 1.4rem; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 0.85rem; display: flex; align-items: center; justify-content: center; }
.fl .loop { background: var(--dm-navy); border-color: var(--dm-navy); color: #fff; font-weight: 700; }
.fl .loop [class^="i-ph"] { font-size: 1.3rem; color: var(--dm-lavender); flex: none; }
.b0 .code > div { border-left: 4px solid transparent; transition: background 0.25s, border-color 0.25s; }
.b0 .code > div.hl { background: #fff3cf; border-left-color: #f5b700; }
.fl > div.hl { border-color: var(--dm-purple); box-shadow: 0 0 0 2px var(--dm-purple); }
.mem { margin-top: 0.5rem !important; font-size: 1.05rem; line-height: 1.3; font-weight: 700; color: var(--dm-purple); }
</style>

<!--
Live-code this from an empty file, about 10 lines. Load MODEL from .env (os.environ["MODEL_ID"] after load_dotenv()). Key insight: memory is just the list you resend. Build it one click at a time, the flow on the left and the code on the right: a client and a system prompt, an empty history, read your input, call the model with the whole history, append the answer, print the text, and only then wrap it in while True. That's J5 v0, j5_00_vanilla.py. Why the for-loop at the end: qwen3.5-9b on OpenRouter answers with a thinking block before the text block, so r.content[0].text crashes. Show a thinking block in the call viewer: the model "thinks out loud" and it all goes back into the history.
-->
