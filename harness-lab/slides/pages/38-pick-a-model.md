---
tag: Extras
source: 'cp .env.example .env · docs/openrouter.md'
outline: 38
---

# One key, five models

<div class="grid" style="grid-template-columns: 25rem 1fr; gap: 1.6rem; align-items: start">
<div class="env">

```bash
# harness-lab/.env
ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api
ANTHROPIC_API_KEY=sk-or-v1-...
MODEL_ID=qwen/qwen3.5-9b
```

<p class="text-xs dm-muted mt-3">Keep the <code>/api</code>: OpenRouter's Messages API lives under <code>openrouter.ai/api</code>.</p>
</div>
<div class="dm-compare models">
<table>
<thead><tr><th>Model</th><th>Why pick it</th></tr></thead>
<tbody>
<tr class="hi"><td>qwen/qwen3.5-9b</td><td>Default: small and cheap</td></tr>
<tr><td>anthropic/claude-haiku-5.5</td><td>Compare with a Claude model</td></tr>
<tr><td>google/gemma-4-26b-a4b-it</td><td>A mid-size open model</td></tr>
<tr><td>mistralai/ministral-3b-2512</td><td>Weak: watch it get tool calls wrong</td></tr>
<tr><td>deepseek/deepseek-v4.1-flash</td><td>A strong open-weights model</td></tr>
</tbody>
</table>
</div>
</div>

<style>
.env .slidev-code { font-size: 0.8rem !important; line-height: 1.55 !important; }
.models table { font-size: 0.72rem; }
.models td:first-child { width: 14rem; font-family: monospace; font-size: 0.66rem; vertical-align: middle; }
.models tr.hi td:not(:first-child) { background: var(--dm-navy) !important; color: #fff; }
</style>

<!--
Five minutes, and nobody codes until everyone has a model answering. Quick check: run j5_00 and say hi. Each workshop key has a small budget, only works with the five workshop models, and is switched off after the session. Proxy: proxy/start.sh points at https://openrouter.ai, and ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api (note the /api). Bonus for the curious: typesafe/jev-1.14, a decision model that picks a tool instead of writing text (later in the extras).
-->
