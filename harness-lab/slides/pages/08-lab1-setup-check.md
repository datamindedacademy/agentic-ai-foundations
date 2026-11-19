---
tag: Lab
source: 'harness-lab/1-setup-check/README.md'
outline: 8
---

# Lab 1 · Setup check

<div class="lab-meta"><span class="pill">10 min · solo</span><code>harness-lab/1-setup-check</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Your own model call, visible in the proxy.</div>
<ol class="lab-steps">
<li>Open the Codespace, or clone the repo and run <code>uv sync</code>.</li>
<li><code>cp .env.example .env</code>: your OpenRouter key and <code>MODEL_ID=qwen/qwen3.5-9b</code>.</li>
<li>Terminal 1: <code>proxy/start.sh</code></li>
<li>Terminal 2: <code>uv run --project agent python agent/mini/j5_00_vanilla.py</code> and type "hi".</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>Your "hi" and the answer show in the viewer.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>Open <code>http://127.0.0.1:8082</code>: one <code>POST /v1/messages</code> per turn.</div>
</div>
</div>

<!--
Ten minutes. Nobody moves on until everyone sees their own "hi" in the viewer. Walk around: the usual problems are a missing /api in the base URL, a key pasted with a trailing space, or the proxy not running.
-->
