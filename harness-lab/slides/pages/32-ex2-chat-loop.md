---
tag: Your turn
source: 'harness-lab/2-chat-loop/README.md'
outline: 32
---

# Exercise 2 · Chat loop

<div class="lab-meta"><span class="pill">10 min</span><span class="lvl easy">Easy</span><code>harness-lab/2-chat-loop</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>See that memory is the list you resend.</div>
<ol class="lab-steps">
<li>Copy <code>j5_00_vanilla.py</code> to <code>2-chat-loop/my_agent.py</code> and run it.</li>
<li>Three turns: your name, a question, "What is my name?"</li>
<li>Note <code>input_tokens</code> per turn.</li>
<li>Amnesia: comment out the assistant append. What does it forget?</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>You can explain why turn 3 costs more than turn 1.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div><code>messages</code> grows by two each turn.</div>
</div>
</div>

<!--
Ten minutes, easy. The point: the model has no memory; the harness resends the whole history, so every turn costs more than the one before. The amnesia step makes it visible: without the assistant append, it forgets its own answers but still knows your name. The maxi question (why one turn makes several requests: calculate_tokens() inside log.debug(...)) is in the README for fast finishers.
-->
