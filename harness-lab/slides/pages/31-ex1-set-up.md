---
tag: Your turn
source: 'harness-lab/1-setup-check/README.md'
outline: 31
---

# Exercise 1 · Set up

<div class="lab-meta"><span class="pill">10 min</span><span class="lvl easy">Easy</span><code>harness-lab/1-setup-check</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Your own J5 "hi", visible in the proxy.</div>
<ol class="lab-steps">
<li>Open the Codespace, or clone the repo and <code>uv sync</code>.</li>
<li><code>cp .env.example .env</code> and paste the key from your card.</li>
<li>Terminal 1: <code>proxy/start.sh</code></li>
<li>Terminal 2: run <code>agent/mini/j5_00_vanilla.py</code>, type "hi".</li>
<li>In the viewer, read <code>usage</code>.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>Your "hi" is in the viewer and you know its tokens.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div><code>http://127.0.0.1:8082</code>: <code>system</code>, <code>messages</code>, <code>usage</code>.</div>
</div>
</div>

<!--
Ten minutes, easy. Nobody moves on until everyone sees their own "hi" in the viewer. Walk around: the usual problems are a missing /api in the base URL, a key pasted with a trailing space, or the proxy not running. Last step: read usage, the numbers exercise 2 starts from. Full command for step 4: uv run --project agent python agent/mini/j5_00_vanilla.py
-->
