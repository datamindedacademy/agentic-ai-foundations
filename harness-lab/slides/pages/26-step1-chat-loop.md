---
tag: Build our own
source: 'Same loop: agent/mini/j5_00_vanilla.py · with logging and tokens: agent/maxi/j5_00_vanilla.py'
outline: 26
---

# Step 1: a simple chat loop

<div class="ho">

```python
from anthropic import Anthropic
client = Anthropic()  # reads ANTHROPIC_BASE_URL
history = []

while True:
    history.append({"role": "user", "content": input("> ")})
    r = client.messages.create(model=MODEL, max_tokens=1000, messages=history)
    history.append({"role": "assistant", "content": r.content})
    for b in r.content:  # thinking, then text
        if b.type == "text": print(b.text)
```

</div>

<p class="dm-muted mt-4" style="font-size: 0.95rem">Memory is just the list you resend.</p>

<style>
.ho .slidev-code { font-size: 1rem !important; line-height: 1.5 !important; padding: 0.8rem 1.1rem !important; }
</style>

<!--
Live-code this from an empty file, about 10 lines. Load MODEL from .env (os.environ["MODEL_ID"] after load_dotenv()). Key insight: memory is just the list you resend. Why the for-loop at the end: qwen3.5-9b on OpenRouter answers with a thinking block before the text block, so r.content[0].text crashes. Show a thinking block in the call viewer: the model "thinks out loud" and it all goes back into the history.
-->
