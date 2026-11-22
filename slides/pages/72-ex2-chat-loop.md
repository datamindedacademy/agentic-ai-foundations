---
tag: Your turn
source: 'lab/2-chat-loop/README.md'
outline: 72
review: new
reviewNote: "Reworked: clearer steps, the goal is how J5 remembers"
---

# Exercise 2 · The model has no memory

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/2-chat-loop</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>See how J5 "remembers": it resends the whole conversation.</div>
<ol class="lab-steps">
<li>Run <code>2-chat-loop/starter.py</code>. Say your name, ask anything, then ask "What is my name?"</li>
<li>In the viewer, open the third call: your name is in <code>messages</code>. Compare <code>input_tokens</code> per turn.</li>
<li>Break it: comment out the line that saves J5's answer (the TODO). Ask "What did you just say?"</li>
<li>Optional: remove the system prompt, ask "Who are you?"</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>You can explain how J5 knows your name on turn 3.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>Every turn sends all earlier messages again.</div>
</div>
</div>

<!--
Ten minutes, easy. The point: the model has no memory; the harness resends the whole history, so every turn costs more than the one before. The amnesia step makes it visible: without the assistant append, it forgets its own answers but still knows your name. The maxi question (why one turn makes several requests: calculate_tokens() inside log.debug(...)) is in the README for fast finishers. Step 5 is optional: without the system prompt, J5 stops saying it's J5 and gets chattier; without your earlier messages in the history, it only sees its own answers and your latest question, and loses track of what you asked.
-->
