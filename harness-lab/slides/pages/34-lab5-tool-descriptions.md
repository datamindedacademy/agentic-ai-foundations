---
tag: Lab
source: 'harness-lab/5-tool-descriptions/README.md'
outline: 34
---

# Lab 5 · Tool descriptions

<div class="lab-meta"><span class="pill">15 min · solo</span><code>harness-lab/5-tool-descriptions</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Make the model pick the right tool, without changing code.</div>
<ol class="lab-steps">
<li>Run <code>starter.py</code>: <code>get_weather</code> and an overlapping <code>get_forecast(city, days)</code>, both described as "Gets weather."</li>
<li>Score five questions (right).</li>
<li>Rewrite only the descriptions.</li>
<li>Score again.</li>
<li class="stretch">Stretch: try other <code>MODEL_ID</code>s.</li>
</ol>
</div>
<div class="lab-side">
<div class="dm-compare qs">
<table>
<tbody>
<tr><td>Umbrella in Ghent now?</td><td>get_weather</td></tr>
<tr><td>Rain in Leuven this weekend?</td><td>get_forecast</td></tr>
<tr><td>What's in README.md?</td><td>read_file</td></tr>
<tr><td>Weather in Ghent and Brussels?</td><td>get_weather ×2</td></tr>
<tr><td>Capital of Belgium?</td><td>no tool</td></tr>
</tbody>
</table>
</div>
<div class="callout"><div class="lbl">Done when</div>The score went up without changing code.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The <code>tools</code> list the model sees.</div>
</div>
</div>

<style>
.qs table { font-size: 0.6rem; margin: 0 !important; }
.qs td { padding: 0.22rem 0.5rem !important; vertical-align: middle !important; }
.qs td:last-child { font-family: monospace; white-space: nowrap; }
.lab-side { gap: 0.6rem; }
.lab-grid { grid-template-columns: 1fr 19rem; }
</style>

<!--
Fifteen minutes. The model picks tools by their descriptions, so descriptions are code. Score five questions with vague descriptions, then rewrite only the descriptions and score again. Expected answers: umbrella in Ghent now → get_weather; rain in Leuven this weekend → get_forecast; what's in README.md → read_file, not bash cat; weather in Ghent and Brussels → get_weather twice; capital of Belgium → no tool. Stretch: try other MODEL_IDs; the weak models show the difference best.
-->
