---
tag: From LLM to agent
outline: 26
timeline: chatgpt
---

# A bare LLM cannot see your data

<div class="grid mt-1" style="grid-template-columns: 16rem minmax(0, 1fr); gap: 1.6rem; align-items: center">
<div class="flex flex-col gap-3">
<div v-click="1" class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>Net revenue per region last quarter?</div></div>
<div v-click="2" class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>Sorry, I have no access to your sales data.</div></div>
</div>
<div v-click="3" class="sch s24b">
<div v-click="4" class="g" style="grid-area: 1 / 3"><div class="sn db"><span class="i-ph-table-bold"></span><span>Sales database</span><div class="rows"><span>Benelux 4.2</span><span>France 2.4</span></div></div></div>
<div v-click="4" class="g" style="grid-area: 2 / 3"><div class="gap-q"><svg viewBox="0 0 10 60" style="width: 0.5rem; height: 2.4rem"><line x1="5" y1="2" x2="5" y2="58" style="stroke:#543EDC;stroke-width:2;stroke-dasharray:5 4"/></svg><span class="q">?</span><span class="q-lbl">how does the LLM get this?</span></div></div>
<div class="g" style="grid-area: 3 / 1"><div class="sn"><span class="i-ph-chat-circle-text-bold"></span><span>Entrypoint</span></div></div>
<div class="g" style="grid-area: 3 / 2"><div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30" style="width: 3rem; height: 1.3rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><div class="lbl">answer</div></div></div>
<div class="g" style="grid-area: 3 / 3"><div class="sn"><span class="i-ph-flow-arrow-bold"></span><span>Orchestration</span></div></div>
<div class="g" style="grid-area: 3 / 4"><div class="arr"><div class="lbl">full context</div><svg viewBox="0 0 70 30" style="width: 3rem; height: 1.3rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><div class="lbl">answer</div></div></div>
<div class="g" style="grid-area: 3 / 5"><div class="sn sm"><span class="i-ph-brain-bold"></span><span>LLM</span></div></div>
<div class="g" style="grid-area: 4 / 3"><div class="varr"><span class="lbl">store</span><svg viewBox="0 0 30 60" style="width: 1.3rem; height: 1.9rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#080635;stroke-width:1.5"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#080635;stroke-width:1.5"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><span class="lbl">load</span></div></div>
<div class="g" style="grid-area: 5 / 3"><div class="sn"><span class="i-ph-database-bold"></span><span>Memory</span></div></div>
</div>
</div>

<style>
.sn { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.15rem; min-width: 6rem; height: 3.6rem; padding: 0 0.6rem; border: 1.5px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.8rem; font-weight: 700; color: var(--dm-navy); text-align: center; }
.sn [class^="i-ph"] { font-size: 1.6rem; color: var(--dm-purple); }
.sn.sm { border-color: var(--dm-purple); }
.sn.db { height: auto; padding: 0.4rem 0.7rem; border: 2px dashed var(--dm-purple); background: #f4f3ff; }
.sn.db .rows { display: flex; flex-direction: column; margin-top: 0.15rem; font-family: monospace; font-size: 0.75rem; font-weight: 400; color: var(--dm-muted); line-height: 1.3; }
.arr { display: flex; flex-direction: column; align-items: center; }
.varr { display: flex; align-items: center; gap: 0.3rem; }
.sch .lbl { font-size: 0.8rem; color: var(--dm-muted); text-align: center; line-height: 1.2; }
.s24b { display: grid; grid-template-columns: auto auto auto auto auto; align-items: center; justify-items: center; column-gap: 0.8rem; justify-content: center; }
.gap-q { position: relative; display: flex; align-items: center; justify-content: center; }
.gap-q .q-lbl { position: absolute; left: calc(50% + 1.2rem); white-space: nowrap; font-size: 0.8rem; font-weight: 700; color: var(--dm-purple); }
.gap-q .q { position: absolute; display: inline-flex; width: 1.6rem; height: 1.6rem; align-items: center; justify-content: center; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 1rem; }
.bub { display: flex; gap: 0.5rem; align-items: flex-start; font-size: 0.9rem; line-height: 1.35; padding: 0.55rem 0.75rem; border-radius: 12px; }
.bub img { width: 1.6rem; height: 1.6rem; border-radius: 999px; flex-shrink: 0; }
.bub .who { font-size: 0.75rem; color: var(--dm-muted); }
.bub.user { background: var(--dm-purple); color: #fff; margin-right: 1.5rem; }
.bub.user .who { color: #e5e6ff; }
.bub.bot { background: var(--dm-card); border: 1px solid var(--dm-card-border); color: var(--dm-navy); margin-left: 1.5rem; }
</style>

<!--
The chatbot from the previous slide: entrypoint, orchestration with memory, and the LLM.
Sofie asks it for net revenue per region last quarter. The chatbot cannot answer. At best it says it has no access, at worst it makes up a plausible number.
The answer exists: it sits in the company's sales database. But the LLM only knows two things: what it learned in training, and what is in the context the orchestration sends it. Sofie's sales figures are in neither. Your own data, the data that matters at work, is not in the weights.
So the question is: how can the LLM get to that data? Copying the whole database into the prompt does not work: it does not fit in the context window and it is out of date tomorrow. We need a way for the LLM to ask for exactly the data it needs, when it needs it.
The next slide shows the answer: tools.
The numbers are illustrative, the same as on the next slide.
-->
