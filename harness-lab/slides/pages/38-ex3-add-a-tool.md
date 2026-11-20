---
tag: Your turn
source: 'harness-lab/3-add-a-tool/README.md'
outline: 38
---

# Exercise 3 · Add get_weather to J5 v2

<div class="lab-meta"><span class="pill">15 min</span><span class="lvl core">Core</span><code>harness-lab/3-add-a-tool</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Add your own tool and watch the loop call it.</div>
<ol class="lab-steps">
<li>Open <code>3-add-a-tool/starter.py</code>: J5 v2 with three TODOs.</li>
<li>Fill them in: a fake <code>get_weather(city)</code>, in <code>TOOL_HANDLERS</code> and <code>TOOLS</code>.</li>
<li>Ask "Do I need an umbrella in Ghent?" and count the calls.</li>
<li>Find the <code>tool_use</code> <code>id</code> and the matching <code>tool_use_id</code>.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>J5 answers with your fake weather.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div><code>tool_use</code> and <code>tool_result</code>, same id.</div>
</div>
</div>

<!--
Fifteen minutes, the core exercise. A fake get_weather(city) that returns a fixed string is enough: a function, one line in TOOL_HANDLERS, one entry in TOOLS. Count the calls for the umbrella question in the proxy (usually two: one tool_use, one answer), and point at the matching id and tool_use_id. J5 runs real shell commands from here on: read every command before you answer y. Students start from starter.py, which has the three TODOs marked. Keep it: exercise 4 breaks it.
-->
