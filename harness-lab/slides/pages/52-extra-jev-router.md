---
tag: Extras
source: 'harness-lab/extras/jev-router/ · the Jev slides above'
outline: 52
---

# Extra · Jev router

<div class="lab-meta"><span class="lvl advanced">Advanced</span><code>harness-lab/extras/jev-router</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Jev picks the tool, a bigger model writes the answer.</div>
<ol class="lab-steps">
<li>Send the conversation to Jev as <code>state</code> on <code>/api/alpha/decisions</code>.</li>
<li>Ask "which tool?" as a choice question.</li>
<li>Low confidence? Fall back to the normal agent loop.</li>
<li>Let qwen or Haiku write the final answer.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>A question goes through Jev and gets answered.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>Two kinds of calls per turn.</div>
</div>
</div>

<!--
Advanced. A two-model harness: Jev (typesafe/jev-1.14) answers typed questions such as "which tool next?" with probabilities, a text model writes the answer. If Jev is unsure, fall back to the normal agent loop. Works with the workshop key.

TODO: The meetup's j5_03_jev.py router is not in harness-lab/agent/. Port it into extras/jev-router, or leave the router as a build-it-yourself option?
-->
