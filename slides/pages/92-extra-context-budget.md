---
tag: Extras
source: 'lab/extras/E04-context-budget/'
outline: 92
review: keep
---

# E04 · Context budget

<div class="lab-meta"><span class="lvl advanced">Advanced</span><code>lab/extras/E04-context-budget</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Keep the history small as it grows.</div>
<ol class="lab-steps">
<li>Print <code>input_tokens</code> and <code>len(history)</code> after each call.</li>
<li>Read a few files and watch them climb.</li>
<li>Add <code>/compact</code>: summarise the history into one message.</li>
<li>Compare, then compact automatically past a limit.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div><code>input_tokens</code> drops after compaction.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The biggest request, and what fills it.</div>
</div>
</div>

<!--
Advanced. Long sessions fill the context with old tool results. Watch the numbers climb on a task that reads a few files, then add /compact: send the history to the model with "Summarise this conversation for yourself: goals, decisions, files touched, open TODOs", and replace the history with one user message. Only compact between turns, never between a tool_use and its tool_result. Compaction changes the prefix, so the prompt cache starts over.
-->
