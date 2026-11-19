---
tag: Reference
source: 'Repo: <a href="https://github.com/datamindedacademy/agentic-ai-foundations">datamindedacademy/agentic-ai-foundations</a> · J5 and the labs build on <a href="https://github.com/shareAI-lab/learn-claude-code">shareAI-lab/learn-claude-code</a> (MIT)'
outline: 43
---

# Six labs, one idea each

<div class="dm-compare labs" style="margin-top: -0.4rem">
<table>
<thead><tr><th>Lab</th><th>What you learn</th><th>Time</th></tr></thead>
<tbody>
<tr><td>1 · Setup check</td><td>Your own call, visible in the proxy</td><td>10 min</td></tr>
<tr><td>2 · Inspect traffic</td><td>Every part of Claude Code's request</td><td>15 min</td></tr>
<tr><td>3 · Chat loop</td><td>Memory is the list you resend</td><td>15 min</td></tr>
<tr class="hi"><td>4 · Add a tool, then break it</td><td>The tool loop, and how it fails</td><td>25 min</td></tr>
<tr><td>5 · Tool descriptions</td><td>Descriptions decide which tool gets picked</td><td>15 min</td></tr>
<tr><td>6 · Stretch</td><td>Your own data, compaction, permissions, a router</td><td>open</td></tr>
</tbody>
</table>
</div>

<div class="grid start mt-4" style="grid-template-columns: 13rem 1fr; gap: 1rem; align-items: center">
<div class="text-xs"><b>Everything is in <code>harness-lab/</code></b><br><span class="dm-muted">github.com/datamindedacademy/ agentic-ai-foundations</span></div>

```bash
proxy/start.sh                                              # terminal 1: the proxy
uv run --project agent python agent/mini/j5_00_vanilla.py   # terminal 2: J5
```

</div>

<style>
.labs table { font-size: 0.72rem; }
.start .slidev-code { font-size: 0.7rem !important; }
.labs td, .labs th { padding: 0.3rem 0.8rem; vertical-align: middle !important; }
.labs td:first-child { width: 15rem; }
.labs td:last-child, .labs th:last-child { width: 6rem; color: var(--dm-purple); font-weight: 700; }
.labs th:last-child { color: #fff; }
.labs tr.hi td { background: var(--dm-navy) !important; color: #fff !important; }
</style>

<!--
Reference slide at the end of the deck, for people continuing at home. 1 to 5 follow the talk, one lab per step; 6 is the open menu. Everyone works at their own pace. Stuck? The solution to each step is the matching file in agent/mini/ and agent/maxi/.
-->
