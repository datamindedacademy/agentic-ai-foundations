---
tag: From LLM to agent
outline: 40
---


# Limitations of the agent

<div class="flex flex-col gap-4 mt-2">
<div v-click="1" class="schema">
<img src="/img/schema-user.png" class="el" style="height: 6.6rem" alt="User: a person pointing">
<div class="arr-wrap"><div class="arr"><div class="lbl">goal</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<img src="/img/schema-agent.png" class="el" style="height: 6.6rem" alt="Agent: a friendly robot">
<div class="arr-wrap"><div class="arr"><div class="lbl">action</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">observation</div></div></div>
<img src="/img/schema-world.png" class="el" style="height: 6.6rem" alt="External world: a globe">
</div>
<div class="grid grid-cols-3 gap-3">
<div v-click="2" class="ctx-part">
<div class="hd"><span class="i-ph-brain-bold"></span> Limited attention</div>
<img src="/img/attention-llm.png" class="w-full object-contain" style="max-height: 4.6rem" alt="LLM context degradation: performance drops as context length grows">
<div class="text-xs mt-1">The fuller the context, the worse the answers.</div>
</div>
<div v-click="3" class="ctx-part">
<div class="hd"><span class="i-ph-snowflake-bold"></span> Frozen</div>
<div class="text-xs">It only knows its training data, up to a cut-off date.</div>
</div>
<div v-click="4" class="ctx-part">
<div class="hd"><span class="i-ph-buildings-bold"></span> Generic</div>
<div class="text-xs">It knows nothing about your own data.</div>
</div>
</div>
<div v-click="5" class="ctx-part navy text-center">Context is king</div>
</div>

<style>
.schema { display: flex; align-items: flex-start; justify-content: center; gap: 0.3rem; }
.arr-wrap { margin-top: 2rem; }
.arr { display: flex; flex-direction: column; align-items: center; }
.schema .lbl { font-size: 0.55rem; color: var(--dm-muted); }
.ctx-part { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.3rem; }
.ctx-part .hd span { color: var(--dm-purple); font-size: 1rem; }
.ctx-part.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; font-size: 1rem; padding: 0.6rem; }
</style>

<!--
Start from the picture: a user interacts with an agent to influence the external world. The user gives a goal and gets an answer. The agent acts on the world (an action: run a query, send an email) and observes the result, which is what tools do (slide 35). The user never touches the world directly.
But the LLM inside the agent has limits. Limited attention: the fuller the context window, the worse the answers, even if the right information is in there (slide 23). Frozen: it only knows its training data, up to a cut-off date. Generic: it knows nothing about the company's own data.
So what goes into the context is decisive: not too little, or the agent guesses, and not too much, or its attention degrades. Managing that is context engineering, the next slide.
-->
