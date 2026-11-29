---
tag: Extras
source: 'lab/extras/E04-context-budget/'
outline: 98
---

# E04 · Context budget

<div class="lab-meta"><span class="lvl advanced">Advanced</span><code>lab/extras/E04-context-budget</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You keep the history small as a session grows.</p>
<ol class="lab-steps">
<li>Watch <code>input_tokens</code> climb while J5 reads a few files</li>
<li>Add <code>/compact</code>: summarise the history into one message</li>
<li>Compact automatically past a limit</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div><code>input_tokens</code> drops after compaction.</div>
</div>
<HarnessSchema :hl="['memory']" harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" entry="Terminal" proxy="Proxy" tools="bash, files" llm="Any model" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Advanced. Long sessions fill the context with old tool results. Watch the numbers climb on a task that reads a few files, then add /compact: send the history to the model with "Summarise this conversation for yourself: goals, decisions, files touched, open TODOs", and replace the history with one user message. Only compact between turns, never between a tool_use and its tool_result. Compaction changes the prefix, so the prompt cache starts over.
-->
