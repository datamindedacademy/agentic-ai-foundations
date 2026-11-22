---
tag: Your turn
source: 'lab/5-tool-descriptions/README.md'
outline: 75
review: keep
---

# Exercise 5 · Tool descriptions and a mini eval

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/5-tool-descriptions</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Make the model pick the right tool, without changing code.</div>
<ol class="lab-steps">
<li>Run <code>starter.py</code>: two overlapping weather tools, both "Gets weather."</li>
<li>Score the five questions on the right.</li>
<li>Rewrite only the descriptions, score again.</li>
<li>Compare models: the same five on other <code>MODEL_ID</code>s.</li>
</ol>
</div>
<div class="lab-side">
<div class="dm-compare qs">
<table>
<tbody>
<tr><td>Umbrella in Ghent now?</td><td>get_weather</td></tr>
<tr><td>Rain in Leuven this weekend?</td><td>get_forecast</td></tr>
<tr><td>What's in README.md?</td><td>read_file</td></tr>
<tr><td>Ghent and Brussels weather?</td><td>get_weather ×2</td></tr>
<tr><td>Capital of Belgium?</td><td>no tool</td></tr>
</tbody>
</table>
</div>
<div class="callout"><div class="lbl">Done when</div>The score went up, same code.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The <code>tools</code> the model sees.</div>
</div>
</div>

<style>
.qs table { font-size: 0.9rem; margin: 0 !important; }
.qs td { padding: 0.3rem 0.55rem !important; vertical-align: middle !important; line-height: 1.25; }
.qs.dm-compare td:first-child { width: auto; }
.qs td:last-child { font-family: monospace; white-space: nowrap; }
.lab-side { gap: 0.55rem; }
.lab-grid { grid-template-columns: 1fr 22.5rem; }
</style>

<!--
Fifteen minutes. The model picks tools by their descriptions, so descriptions are code. starter.py has get_weather and an overlapping get_forecast(city, days), both described as "Gets weather." Score five questions, rewrite only the descriptions, score again. Expected: umbrella in Ghent now → get_weather; rain in Leuven this weekend → get_forecast; what's in README.md → read_file, not bash cat; weather in Ghent and Brussels → get_weather twice; capital of Belgium → no tool. Then the model comparison, a poor man's benchmark: the same five questions on other MODEL_IDs; what is the cheapest model that gets all five?
-->
