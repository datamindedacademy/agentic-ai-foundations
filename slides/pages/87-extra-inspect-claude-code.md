---
tag: Extras
source: 'lab/extras/E01-inspect-claude-code/README.md'
outline: 87
review: keep
---

# E01 · Inspect Claude Code's request

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/extras/E01-inspect-claude-code</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Name every part of a real harness's request.</div>
<ol class="lab-steps">
<li>Spot the difference: J5 without and with tools, send "hi" to both.</li>
<li>Predict, then check: <code>input_tokens</code> for turns 1, 2 and 3.</li>
<li>Inspect a real request: in <code>02_first_turn.json</code>, mark system, tools, reminders and your text.</li>
<li>Find the hidden call in <code>01_session_title.json</code>: which model, and why?</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>Your pair can name every part of the request.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The size bar, the <code>new</code> markers and the cache fields.</div>
</div>
</div>

<!--
Easy, in pairs, about 15 minutes. The same walk as the demo, now yourself: live with Claude Code through the proxy, or with the scrubbed samples in proxy/captures/. Spot the difference: what changes when tools are added, and is it sent on every call? Predict input_tokens for turns 1 to 3 before you look. The hidden call goes to a small Haiku model, just to name the session.
-->
