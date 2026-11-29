---
tag: Your turn
source: 'lab/C03-add-a-tool/README.md'
outline: 81
---

# C03 · Add get_weather to J5 v2

<div class="lab-meta"><span class="lvl core">Main</span><code>lab/C03-add-a-tool</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You give J5 a weather tool and watch the loop call it.</p>
<ol class="lab-steps">
<li>Fill in the three TODOs in <code>starter.py</code></li>
<li>Ask "Do I need an umbrella in Ghent?"</li>
<li>In the viewer, match the <code>tool_use</code> to its <code>tool_result</code></li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>J5 answers with your fake weather.</div>
</div>
<HarnessSchema :hl="['tools']" gate harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" llm="Any model" tools="+ get_weather" entry="Terminal" proxy="Proxy" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Fifteen minutes, the main exercise: the one everyone should do. A fake get_weather(city) that returns a fixed string is enough: a function, one line in TOOL_HANDLERS, one entry in TOOLS. Count the calls for the umbrella question in the proxy (usually two: one tool_use, one answer), and point at the matching id and tool_use_id. J5 runs real shell commands from here on: read every command before you answer y. Students start from starter.py, which has the three TODOs marked. Keep it: C04 breaks it. Bonus for fast finishers: swap the fake data for Open-Meteo (geocoding API, then forecast API, standard-library urllib, no key); the solution is in the README. Asking about two cities usually gives two tool_use blocks in one response.
-->
