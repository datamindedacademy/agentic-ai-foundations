---
tag: Your turn
source: 'harness-lab/4-break-it/'
outline: 39
---

# Exercise 4 · Break it

<div class="lab-meta"><span class="pill">15 min</span><span class="lvl medium">Medium</span><code>harness-lab/4-break-it</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Break the loop three ways, and watch the model react.</div>
<p class="pick">Pick three:</p>
<ol class="lab-steps">
<li>Send back a mismatched <code>tool_use_id</code>.</li>
<li>Make <code>get_weather</code> lie.</li>
<li>Escape the sandbox: a fake <code>../demo.env</code> via bash after <code>read_file</code> refuses.</li>
<li>A tool that always says "try again", then add a max-iterations guard.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>You've seen three different failures.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The error texts, and what the model does next.</div>
</div>
</div>
<style>
.pick { margin: -0.2rem 0 0.4rem !important; font-size: 1rem; color: var(--dm-muted); }
</style>

<!--
Fifteen minutes. Pick three ways to break your agent from exercise 3 and watch how the model reacts to each. A wrong tool_use_id: the API refuses the request. A lying tool: does the model believe it? Sandbox escape: read_file refuses ../demo.env, but does the model reach for bash? A tool that always says "try again": the loop never ends, so add a max-iterations guard. Most interesting: the lying tool and the escape.
-->
