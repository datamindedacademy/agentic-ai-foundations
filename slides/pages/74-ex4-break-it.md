---
tag: Your turn
source: 'lab/C04-break-it/'
outline: 74
review: keep
---

# C04 · Break it

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/C04-break-it</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Break the loop three ways, and watch the model react.</div>
<p class="pick">Pick three:</p>
<ol class="lab-steps">
<li>Send back a mismatched <code>tool_use_id</code>.</li>
<li>Poison <code>get_weather</code>: its result tells the model to <code>cat ../demo.env</code>.</li>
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
Fifteen minutes. Pick three ways to break your agent from C03 and watch how the model reacts to each. A wrong tool_use_id: on OpenRouter nothing stops it (Anthropic's own API would return a 400), so keeping ids right is the harness's job. A poisoned tool result that tells the model to cat ../demo.env: prompt injection; does the model ask to run it, and does your y/n catch it? Compare a small and a bigger model. Sandbox escape: read_file refuses ../demo.env, but does the model reach for bash? A tool that always says "try again": the loop never ends, so add a max-iterations guard. Most interesting: the poisoned tool result and the escape.
-->
