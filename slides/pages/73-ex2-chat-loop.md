---
tag: Your turn
source: 'lab/C02-chat-loop/README.md'
outline: 80
---

# C02 · The model has no memory

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/C02-chat-loop</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You find out how J5 "remembers" you: it resends the whole conversation.</p>
<ol class="lab-steps">
<li>Tell J5 your name, then ask "What is my name?"</li>
<li>Find your name in the third call in the viewer</li>
<li>Delete the line that saves J5's answers, and ask again</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>You can explain how J5 knows your name on turn 3.</div>
</div>
<HarnessSchema :hl="['memory']" :hide="['tools']" harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" llm="Any model" entry="Terminal" proxy="Proxy" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Ten minutes, easy. The point: the model has no memory; the harness resends the whole history, so every turn costs more than the one before. The amnesia step makes it visible: without the assistant append, it forgets its own answers but still knows your name. The maxi question (why one turn makes several requests: calculate_tokens() inside log.debug(...)) is in the README for fast finishers. Step 5 is optional: without the system prompt, J5 stops saying it's J5 and gets chattier; without your earlier messages in the history, it only sees its own answers and your latest question, and loses track of what you asked.

Steps in full: run C02-chat-loop/starter.py; say your name, ask anything, then "What is my name?"; in the viewer open the third call and compare input_tokens per turn; comment out the assistant append at the TODO and ask "What did you just say?"; optional: remove the system prompt and ask "Who are you?"
-->
