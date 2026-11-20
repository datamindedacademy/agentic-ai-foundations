---
tag: Build our own
source: 'Anthropic Messages API: POST /v1/messages · OpenRouter serves it at /api/v1/messages'
outline: 70
---

# One call to the API

<div class="grid api" style="grid-template-columns: minmax(0, 1.45fr) minmax(0, 1fr); gap: 1rem; align-items: start">
<div>
<div class="lb">Request · POST /v1/messages</div>

```json {3|4-8|all}
{
  "model": "qwen/qwen3.5-9b",
  "system": "You are J5. Be brief.",
  "messages": [
    {"role": "user", "content": "Hi, I'm Ana."},
    {"role": "assistant", "content": "Hi Ana!"},
    {"role": "user", "content": "What's my name?"}
  ],
  "max_tokens": 1000
}
```

</div>
<div v-click="2">
<div class="lb">Response</div>

```json
{
  "role": "assistant",
  "content": [
    {"type": "text", "text": "Ana."}
  ],
  "stop_reason": "end_turn",
  "usage": {"input_tokens": 31,
            "output_tokens": 3}
}
```

</div>
</div>

<div class="grid grid-cols-3 gap-3 mt-3 pts">
<div><b>system</b>Its own field, not a role</div>
<div v-click="1"><b>user · assistant</b>Two roles, taking turns</div>
<div v-click="2"><b>No memory</b>You send the history every time</div>
</div>

<style>
.api .lb { font-size: 0.85rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dm-purple); margin-bottom: 0.3rem; }
.api .slidev-code { font-size: 0.95rem !important; line-height: 1.45 !important; padding: 0.6rem 0.9rem !important; margin: 0 !important; }
.api .slidev-code .highlighted { font-weight: 700; background: #e5e6ff; border-radius: 3px; }
.api .slidev-code .dishonored { opacity: 0.6 !important; }
.pts > div { padding: 0.45rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 1rem; line-height: 1.3; color: var(--dm-muted); }
.pts b { display: block; font-family: monospace; font-size: 1.05rem; color: var(--dm-navy); }
</style>

<!--
What "send the whole history" means on the wire. One POST with four things: the model, a system prompt, the messages, and max_tokens. The system prompt is not a message: in the Anthropic API it's a separate top-level "system" field (OpenAI's API puts it in the messages as a "system" or "developer" role instead). J5 has one too: "You are J5, a coding agent. Be brief." Then the messages: only two roles, user and assistant, taking turns, starting with user. The model has no memory, so to ask "what's my name?" you resend the earlier turns. The response is one assistant message: content is a list of blocks (here one text block), stop_reason says why it stopped (end_turn: it's done), and usage counts the tokens you pay for. Add that message to the history and you're ready for the next turn. The numbers are illustrative.
-->
