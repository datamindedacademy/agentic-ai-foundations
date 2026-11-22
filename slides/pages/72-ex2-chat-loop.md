---
tag: Your turn
source: 'lab/2-chat-loop/README.md'
outline: 72
review: new
reviewNote: "Reworked: optional step 5 (no system prompt, no user messages)"
---

# Exercise 2 · Chat loop

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/2-chat-loop</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>See that memory is the list you resend.</div>
<ol class="lab-steps">
<li>Run <code>2-chat-loop/starter.py</code>: J5 v0, ready to go.</li>
<li>Three turns: your name, a question, "What is my name?"</li>
<li>Note <code>input_tokens</code> per turn.</li>
<li>Amnesia: comment out the assistant append. What does it forget?</li>
<li>More? Drop the system prompt, or keep your own messages out of the history.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>You can explain why turn 3 costs more than turn 1.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div><code>messages</code> grows by two each turn.</div>
</div>
</div>

<!--
Ten minutes, easy. The point: the model has no memory; the harness resends the whole history, so every turn costs more than the one before. The amnesia step makes it visible: without the assistant append, it forgets its own answers but still knows your name. The maxi question (why one turn makes several requests: calculate_tokens() inside log.debug(...)) is in the README for fast finishers. Step 5 is optional: without the system prompt, J5 stops saying it's J5 and gets chattier; without your earlier messages in the history, it only sees its own answers and your latest question, and loses track of what you asked.
-->
