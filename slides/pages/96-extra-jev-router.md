---
tag: Extras
source: 'lab/extras/E05-jev-router/ · the Jev slides above'
outline: 102
---

# E05 · Jev router

<div class="lab-meta"><span class="lvl advanced">Advanced</span><code>lab/extras/E05-jev-router</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You split the work over two models: Jev picks the tool, a bigger model writes the answer.</p>
<ol class="lab-steps">
<li>Ask Jev "which tool?", with the conversation as <code>state</code></li>
<li>Low confidence? Fall back to the normal loop</li>
<li>Let qwen or Haiku write the answer</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>A question goes through Jev and gets answered.</div>
</div>
<HarnessSchema :hl="['orchestration', 'llm']" harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" entry="Terminal" proxy="Proxy" tools="bash, files" llm="Jev + qwen" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Advanced. A two-model harness: Jev (typesafe/jev-1.14) answers typed questions such as "which tool next?" with probabilities, a text model writes the answer. If Jev is unsure, fall back to the normal agent loop. Works with the workshop key.

TODO: The meetup's j5_03_jev.py router is not in lab/agent/. Port it into extras/E05-jev-router, or leave the router as a build-it-yourself option?
-->
