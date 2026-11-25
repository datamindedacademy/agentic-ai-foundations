---
tag: Your turn
source: 'lab/C05-tool-descriptions/README.md'
outline: 77
review: new
reviewNote: "Reworked: eval.py runs the five questions on every model, with cost per 1,000 questions"
---

# C05 · Tool descriptions and a mini eval

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/C05-tool-descriptions</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Measure, improve the descriptions, measure again. Then pick the cheapest model that passes.</div>
<ol class="lab-steps">
<li>Run <code>eval.py</code>: every model, the five questions on the right, both tools described as "Gets weather."</li>
<li>Rewrite only the descriptions. Run it again.</li>
<li>Which models improved? Strong ones may pass even with vague descriptions.</li>
<li>Pick the cheapest per 1,000 questions, not per token.</li>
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
<div class="callout"><div class="lbl">Done when</div>You can name the cheapest model that passes, and why.</div>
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
Fifteen minutes. eval.py asks the five questions to every workshop model, twice each, checks which tool each one asks for, and adds up tokens, cost and time per model. Round 1 with both weather tools described as "Gets weather.", round 2 after rewriting only the descriptions. Expect strong models (Haiku, DeepSeek) to pass even in round 1: they guess from the tool names and the schema. Small models gain the most, and that's the point: good descriptions let a cheaper, faster model do the job. Then cost: compare dollars per 1,000 questions, not the price per token. A model that thinks before it answers spends output tokens on thinking, so a low price per token can still mean a higher cost per question. A mini eval: fixed inputs, an expected behaviour, a score; the agent evaluation module does this properly.
-->
