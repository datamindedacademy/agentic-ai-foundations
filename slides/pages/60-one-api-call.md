---
tag: Build our own
source: 'Anthropic Messages API: POST /v1/messages · OpenRouter serves it at /api/v1/messages'
outline: 61
review: new
reviewNote: "Reworked: bridge to Stefan's slide 23, same call in Anthropic's format"
---

# The same call, in Anthropic's format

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
<div><b>system</b>A separate field. OpenAI puts it in the messages, as role "system"</div>
<div v-click="1"><b>user · assistant</b>Two roles, taking turns</div>
<div v-click="2"><b>stop_reason</b>Why it stopped. OpenAI calls it finish_reason</div>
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
Stefan's "Calling an LLM" slide showed OpenAI's Chat Completions format, the one most providers copy. J5 uses Anthropic's Messages API, because that's what Claude Code speaks and what the proxy shows. Same idea, a few different field names. One POST with the model, a system prompt, the messages and max_tokens. Click 1: the system prompt is not a message here but a separate top-level "system" field. J5 has one too: "You are J5, a coding agent. Be brief." Click 2: two roles, user and assistant, taking turns; the model has no memory, so you resend the earlier turns. Click 3: the response is one assistant message, content is a list of blocks, and stop_reason (OpenAI: finish_reason) says why it stopped. The numbers are illustrative.
-->
