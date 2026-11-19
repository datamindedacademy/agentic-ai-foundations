---
tag: Lab
source: 'harness-lab/4-add-a-tool/README.md'
outline: 33
---

# Lab 4 · Add a tool, then break it

<div class="lab-meta"><span class="pill">25 min · solo</span><code>harness-lab/4-add-a-tool</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Add a tool, then see how the loop fails.</div>
<ol class="lab-steps">
<li>Copy <code>agent/mini/j5_02_tools.py</code> to <code>4-add-a-tool/my_agent.py</code>.</li>
<li>Add a fake <code>get_weather(city)</code> to <code>TOOLS</code> and <code>TOOL_HANDLERS</code>.</li>
<li>Ask "Do I need an umbrella in Ghent?" and count the calls.</li>
<li>Break it three ways: a wrong <code>tool_use_id</code>, a tool that lies, read <code>../.env</code> via bash after read_file refuses, a tool that always says "try again", or answer n.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>You've seen three different failures.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The <code>tool_use</code> / <code>tool_result</code> pairs and the error texts.</div>
</div>
</div>

<!--
Twenty-five minutes, the main lab. First make it work: a fake get_weather(city) that returns a fixed string is enough. Count the calls for the umbrella question in the proxy (usually two: one tool_use, one answer). Then break it, and watch how the model reacts to each failure. Most interesting: the lying tool (does the model believe it?) and ../.env (read_file refuses, but does the model reach for bash?).
-->
