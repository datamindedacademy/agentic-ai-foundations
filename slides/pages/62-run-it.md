---
tag: Build our own
source: 'docs/talk-runbook.md · .env: ANTHROPIC_BASE_URL=http://127.0.0.1:8080/api'
outline: 62
review: keep
---

# Run it through the proxy

<div class="flow small mt-3">
<div class="sn navy"><span class="i-ph-terminal-window-bold"></span><b>Terminal</b><span class="sub">you type "hi"</span></div>
<div class="step"><div class="arr">→</div><div class="sn"><span class="i-ph-robot-bold"></span><b>J5</b><span class="sub">our harness</span></div></div>
<div class="step"><div class="arr">→</div><div class="sn navy"><span class="i-ph-eye-bold"></span><b>Proxy :8080</b><span class="sub">viewer :8082</span></div></div>
<div class="step"><div class="arr">→</div><div class="sn"><span class="i-ph-cloud-bold"></span><b>OpenRouter</b><span class="sub">qwen/qwen3.5-9b</span></div></div>
</div>

<div class="cmd mt-5">

```bash
proxy/start.sh                                              # terminal 1
uv run --project agent python agent/mini/j5_00_vanilla.py   # terminal 2
```

</div>

<div class="grid grid-cols-3 gap-4 mt-5 seen">
<div><span class="i-ph-arrow-right-bold"></span><p><b>One <code>POST</code> per turn</b>Every message you type is one call to the model.</p></div>
<div><span class="i-ph-stack-bold"></span><p><b><code>messages</code> grows by two</b>Your question and the answer are added each turn.</p></div>
<div><span class="i-ph-trend-up-bold"></span><p><b><code>usage.input_tokens</code> climbs</b>The whole history goes along again, and you pay for it again.</p></div>
</div>

<style>
.cmd .slidev-code { font-size: 1rem !important; line-height: 1.6 !important; }
.seen > div { display: flex; align-items: flex-start; gap: 0.6rem; padding: 0.6rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; color: var(--dm-navy); }
.seen p { margin: 0 !important; font-size: 1rem; line-height: 1.35; color: var(--dm-muted); }
.seen p b { display: block; font-size: 1.1rem; color: var(--dm-navy); margin-bottom: 0.15rem; }
.seen [class^="i-ph"] { color: var(--dm-purple); font-size: 1.4rem; flex: none; margin-top: 0.1rem; }
</style>

<!--
Same proxy as the story, now in front of OpenRouter. .env already points ANTHROPIC_BASE_URL at http://127.0.0.1:8080/api, so J5 talks to the proxy without knowing it. Type "hi", then open the viewer: one POST per turn, the messages list grows by two each turn, and usage shows the input tokens. Compare with what Claude Code sent.
-->
