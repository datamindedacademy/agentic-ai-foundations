---
tag: Lab
source: 'harness-lab/2-inspect-traffic/README.md'
outline: 15
---

# Lab 2 · Inspect traffic

<div class="lab-meta"><span class="pill">15 min · pairs</span><code>harness-lab/2-inspect-traffic</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Name every part of Claude Code's request.</div>
<ol class="lab-steps">
<li>Run Claude Code through the proxy, or open the samples in <code>proxy/captures/</code>.</li>
<li>In <code>02_first_turn.json</code>, mark system, tools, system-reminders and your own text. Who wrote each reminder?</li>
<li>Find <code>cache_control</code>: what does it tell the API?</li>
<li>Find the hidden call in <code>01_session_title.json</code>: which model, and why?</li>
<li>Predict <code>input_tokens</code> for turns 1, 2 and 3, then check.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>Your pair can name every part of the request.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The size bar, the Tools fold-out and <code>usage</code>.</div>
</div>
</div>

<!--
Fifteen minutes, in pairs. Anyone with Claude Code can run it through the proxy; everyone else uses the samples in proxy/captures/. The hidden call is the fun one: 01_session_title.json goes to a small Haiku model with a tiny prompt, just to name the session. The token prediction prepares Act 3: the first turn is ~16k, and every next turn is that plus the whole history.
-->
