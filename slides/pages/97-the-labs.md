---
tag: Reference
source: 'Repo: <a href="https://github.com/datamindedacademy/agentic-ai-foundations">datamindedacademy/agentic-ai-foundations</a> · J5 and the labs build on <a href="https://github.com/shareAI-lab/learn-claude-code">shareAI-lab/learn-claude-code</a> (MIT)'
outline: 97
review: keep
---

# Five exercises, plus extras

<div class="dm-compare labs" style="margin-top: -0.4rem">
<table>
<thead><tr><th>Exercise</th><th>What you learn</th><th>Level</th><th>Time</th></tr></thead>
<tbody>
<tr><td>C01 · Set up</td><td>Your own call, visible in the proxy</td><td>Easy</td><td>10 min</td></tr>
<tr><td>C02 · No memory</td><td>Memory is the list you resend</td><td>Easy</td><td>10 min</td></tr>
<tr class="hi"><td>C03 · Add get_weather</td><td>The tool loop</td><td>Main</td><td>15 min</td></tr>
<tr><td>C04 · Break it</td><td>How the loop fails</td><td>Medium</td><td>15 min</td></tr>
<tr><td>C05 · Descriptions, mini eval</td><td>Descriptions pick the tool</td><td>Medium</td><td>15 min</td></tr>
</tbody>
</table>
</div>

<div class="xchips"><b>Extras</b><span>Inspect Claude Code <em class="lvl easy">Easy</em></span><span>Own data <em class="lvl medium">Medium</em></span><span>Permission policy <em class="lvl medium">Medium</em></span><span>Context budget <em class="lvl advanced">Advanced</em></span><span>Jev router <em class="lvl advanced">Advanced</em></span><span>Take home</span></div>

<p class="mt-3 mb-2" style="font-size: 1rem"><b>Everything is in <code>lab/</code></b> <span class="dm-muted">· github.com/datamindedacademy/agentic-ai-foundations</span></p>

<div class="start">

```bash
proxy/start.sh                                             # terminal 1
uv run --project agent python agent/mini/j5_00_vanilla.py  # terminal 2
```

</div>

<style>
.labs table { font-size: 0.95rem; }
.start .slidev-code { font-size: 0.95rem !important; line-height: 1.5 !important; }
.labs td, .labs th { padding: 0.25rem 0.8rem; vertical-align: middle !important; }
.labs.dm-compare td:first-child { width: 15rem; }
.labs td:nth-child(3), .labs td:last-child { width: 6rem; color: var(--dm-purple); font-weight: 700; }
.labs tr.hi td { background: var(--dm-navy) !important; color: #fff !important; }
.xchips { display: flex; flex-wrap: wrap; align-items: center; gap: 0.4rem 0.5rem; margin-top: 0.7rem; font-size: 0.95rem; }
.xchips b { color: var(--dm-purple); text-transform: uppercase; font-size: 0.85rem; letter-spacing: 0.05em; margin-right: 0.2rem; }
.xchips span { display: inline-flex; align-items: center; gap: 0.35rem; padding: 0.15rem 0.6rem; border: 1.5px solid var(--dm-card-border); border-radius: 999px; background: var(--dm-card); color: var(--dm-navy); }
.xchips em { font-style: normal; font-size: 0.85rem; padding: 0 0.45rem !important; }
</style>

<!--
Reference slide at the end of the deck, for people continuing at home. The five exercises follow the talk; C03 is the main one; the extras go further. Everyone works at their own pace. Stuck? Every folder has a solution, and each J5 version is in agent/mini/ and agent/maxi/.
-->
