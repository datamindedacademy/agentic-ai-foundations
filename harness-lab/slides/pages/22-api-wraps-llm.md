---
tag: Build our own
source: '<a href="https://docs.claude.com/en/api/messages">docs.claude.com: Messages API</a>'
outline: 22
---

# An API wraps the LLM

<div class="grid mt-3 api" style="grid-template-columns: 19rem 1fr; gap: 1.6rem; align-items: center">
<div>
<div class="wrap">
<div class="io l">JSON in →</div>
<div class="box">
<div class="hd">HTTP API · <code>POST /v1/messages</code></div>
<div class="llm">LLM</div>
</div>
<div class="io r">→ JSON out</div>
</div>
<div class="servers"><span>LM Studio</span><span>OpenRouter</span><span>Anthropic</span></div>
<p class="text-xs dm-muted text-center mt-1">Same API, different servers</p>
</div>
<div class="flex flex-col gap-2">
<div class="lb">Request</div>

```jsonc
{ "model": "qwen/qwen3.5-9b",      // which model
  "system": "You are J5…",         // instructions
  "messages": [ … ],               // the whole conversation
  "tools": [ … ],                  // what it may ask for
  "max_tokens": 1000 }             // answer length cap
```

<div class="lb mt-1">Response</div>

```jsonc
{ "content": [ … ],         // text, thinking or tool_use blocks
  "stop_reason": "end_turn", // or "tool_use"
  "usage": { "input_tokens": 23, "output_tokens": 9 } }
```

</div>
</div>

<style>
.api .slidev-code { font-size: 0.72rem !important; line-height: 1.45 !important; margin: 0 !important; }
.api .lb { font-size: 0.62rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dm-purple); }
.wrap { display: flex; align-items: center; gap: 0.4rem; }
.wrap .io { font-size: 0.62rem; font-weight: 700; color: var(--dm-navy); white-space: nowrap; writing-mode: vertical-rl; transform: rotate(180deg); }
.wrap .io.r { transform: none; }
.wrap .box { flex: 1; padding: 0.7rem; border: 2px dashed var(--dm-purple); border-radius: 14px; background: var(--dm-card); }
.wrap .hd { font-size: 0.66rem; font-weight: 700; color: var(--dm-purple); text-align: center; margin-bottom: 0.6rem; }
.wrap .llm { height: 7rem; display: flex; align-items: center; justify-content: center; background: var(--dm-navy); color: #fff; border-radius: 10px; font-family: 'El Messiri', Arial, serif; font-size: 2rem; font-weight: 700; }
.servers { display: flex; justify-content: center; gap: 0.4rem; margin-top: 0.8rem; }
.servers span { padding: 0.1rem 0.6rem; border: 1.5px solid var(--dm-purple); border-radius: 999px; font-size: 0.62rem; color: var(--dm-purple); font-weight: 700; }
</style>

<!--
Nobody calls the model directly. A server wraps it in an HTTP API: JSON in, JSON out. LM Studio, OpenRouter and Anthropic all offer the same Messages API, which is why we could swap them under Claude Code. Walk the fields: model, system, messages (the whole conversation, every time), tools (what the model may ask for), max_tokens. Back come content (text, thinking or tool_use blocks), stop_reason (end_turn, or tool_use when it wants a tool) and usage (the tokens you pay for). That's the whole contract our agent needs.
-->
