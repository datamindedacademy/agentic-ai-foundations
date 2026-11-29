---
tag: Extras
source: 'lab/extras/E01-inspect-claude-code/README.md'
outline: 95
---

# E01 · Inspect Claude Code's request

<div class="lab-meta"><span class="lvl easy">Easy</span><code>lab/extras/E01-inspect-claude-code</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You take apart what a real harness, Claude Code, sends to the model.</p>
<ol class="lab-steps">
<li>Run Claude Code through the proxy, or open the samples in <code>proxy/captures/</code></li>
<li>Mark the system prompt, the tools, the reminders and your own text</li>
<li>Find the hidden call: which model, and why?</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>Your pair can name every part of the request.</div>
</div>
<HarnessSchema :hl="['proxy']" harness-label="Claude Code" :agent-frame="false" orchestration="Its loop" memory="Its history" tools="Lots of tools" llm="Haiku" entry="Terminal" proxy="Proxy" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Easy, in pairs, about 15 minutes. The same walk as the demo, now yourself: live with Claude Code through the proxy, or with the scrubbed samples in proxy/captures/. Spot the difference: what changes when tools are added, and is it sent on every call? Predict input_tokens for turns 1 to 3 before you look. The hidden call goes to a small Haiku model, just to name the session.

Steps in full (README): spot the difference between J5 without and with tools; predict input_tokens for turns 1, 2 and 3, then check; mark the parts in 02_first_turn.json; find the hidden call in 01_session_title.json. Install and run commands for Claude Code are in the README.
-->
