---
tag: Extras
source: 'cp .env.example .env · docs/openrouter.md'
outline: 87
review: keep
reviewNote: "Extra"
---

# One key, five models

<div class="grid" style="grid-template-columns: 27.5rem minmax(0, 1fr); gap: 1rem; align-items: start">
<div class="env">

```bash
# lab/.env
ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api
ANTHROPIC_API_KEY=sk-or-v1-...
MODEL_ID=qwen/qwen3.5-9b
```

<p class="dm-muted mt-3" style="font-size: 1rem">Keep the <code>/api</code>: OpenRouter's Messages API lives under <code>openrouter.ai/api</code>.</p>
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
.env .slidev-code { font-size: 0.9rem !important; line-height: 1.55 !important; padding: 0.6rem 0.8rem !important; }
.models table { font-size: 0.95rem; }
.models td, .models th { padding: 0.35rem 0.6rem; vertical-align: middle; line-height: 1.25; }
.models.dm-compare td:first-child { width: auto; font-family: monospace; font-size: 0.85rem; vertical-align: middle; white-space: nowrap; }
.models tr.hi td:not(:first-child) { background: var(--dm-navy) !important; color: #fff; }
</style>

<!--
Five minutes, and nobody codes until everyone has a model answering. Quick check: run j5_00 and say hi. Each workshop key has a small budget, only works with the five workshop models, and is switched off after the session. Proxy: proxy/start.sh points at https://openrouter.ai, and ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api (note the /api). Bonus for the curious: typesafe/jev-1.14, a decision model that picks a tool instead of writing text (later in the extras).
-->
