---
tag: Your turn
source: 'lab/C04-break-it/'
outline: 82
---

# C04 · Break it

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/C04-break-it</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You break J5 on purpose and see what goes wrong.</p>
<ol class="lab-steps">
<li>Pick three of four breaks: a wrong id, a sandbox escape, a poisoned tool result, a tool stuck on "try again"</li>
<li>Find each failure in the viewer</li>
<li>Add a <code>MAX_STEPS</code> guard to the loop</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>You've seen three different failures.</div>
</div>
<HarnessSchema :hl="['orchestration', 'gate']" gate harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" llm="Any model" tools="bash, files, get_weather" entry="Terminal" proxy="Proxy" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Fifteen minutes. Pick three ways to break your agent from C03 and watch how the model reacts to each. A wrong tool_use_id: on OpenRouter nothing stops it (Anthropic's own API would return a 400), so keeping ids right is the harness's job. Sandbox escape: read_file refuses ../demo.env, but does the model reach for bash? A poisoned tool result that tells the model to cat ../demo.env: prompt injection; does the model ask to run it, and does your y/n catch it? Compare a small and a bigger model. A tool that always says "try again": the loop never ends, so add a max-iterations guard. Most interesting: the escape and the poisoned tool result.
-->
