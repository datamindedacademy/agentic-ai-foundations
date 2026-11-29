---
tag: Your turn
source: 'lab/C05-tool-descriptions/README.md'
outline: 83
---

# C05 · Tool descriptions and a mini eval

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/C05-tool-descriptions</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You test which models pick the right tool, then improve the descriptions.</p>
<ol class="lab-steps">
<li>Run <code>eval.py</code> on every model</li>
<li>Rewrite only the tool descriptions, run it again</li>
<li>Pick the cheapest model that scores full marks</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>You can name the cheapest model that passes, and why.</div>
</div>
<HarnessSchema :hl="['tools', 'llm']" harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" tools="wx_query, fs_get, ..." llm="5 models" entry="eval.py" proxy="Proxy" />
</div>

<style>
.ex .hs { zoom: 0.7; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Fifteen minutes. eval.py asks the five questions to every workshop model, twice each, checks which tool each one asks for, and adds up tokens, cost and time per model. Round 1 with both weather tools described as "Gets weather.", round 2 after rewriting only the descriptions. The tool names are cryptic on purpose (wx_query, wx_query_ext, fs_get), like many internal APIs: with names like get_weather and get_forecast, every model guesses right and there is nothing to improve. Small models gain the most, and that's the point: good descriptions let a cheaper, faster model do the job. Then cost: compare dollars per 1,000 questions, not the price per token. A model that thinks before it answers spends output tokens on thinking, so a low price per token can still mean a higher cost per question. A mini eval: fixed inputs, an expected behaviour, a score; the agent evaluation module does this properly.

The five questions: umbrella in Ghent now (wx_query), rain in Leuven this weekend (wx_query_ext), what's in README.md (fs_get), Ghent and Brussels weather (wx_query twice), capital of Belgium (no tool).
-->
