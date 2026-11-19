---
tag: Lab
source: 'harness-lab/3-chat-loop/README.md'
outline: 29
---

# Lab 3 · Chat loop

<div class="lab-meta"><span class="pill">15 min · solo</span><code>harness-lab/3-chat-loop</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>See that memory is the list you resend.</div>
<ol class="lab-steps">
<li>Have a three-turn conversation: tell it your name, then ask for it back.</li>
<li>Comment out the append of the assistant answer. What does it forget?</li>
<li>Note <code>input_tokens</code> for turns 1, 2 and 3.</li>
<li>(maxi) Why does one turn make several requests?</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>You can explain why turn 3 costs more than turn 1.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div><code>messages</code> grows by two each turn.</div>
</div>
</div>

<!--
Fifteen minutes. The point: memory is the list you resend, and every turn costs more than the one before. The maxi question is a nice surprise: maxi makes several requests per turn, because calculate_tokens() sits inside log.debug(...) and runs even when debug is off. Don't spoil it: ask the room to count requests.
-->
