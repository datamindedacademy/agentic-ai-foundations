---
tag: From LLM to agent
outline: 25
timeline: chatgpt
concepts: ['Context window']
---


# Components of a chatbot

<div class="grid mt-1" style="grid-template-columns: 1fr 19rem; gap: 1.2rem; align-items: center">
<div class="sch s24">
<div v-click="1" class="g" style="grid-area: 1 / 1"><div class="sn"><span class="i-ph-chat-circle-text-bold"></span><span>Entrypoint</span></div></div>
<div v-click="1" class="g" style="grid-area: 1 / 2"><div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30" style="width: 3rem; height: 1.3rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><div class="lbl">answer</div></div></div>
<div v-click="2" class="g" style="grid-area: 1 / 3"><div class="sn"><span class="i-ph-flow-arrow-bold"></span><span>Orchestration</span></div></div>
<div v-click="2" class="g" style="grid-area: 2 / 3"><div class="varr"><span class="lbl">store</span><svg viewBox="0 0 30 60" style="width: 1.3rem; height: 1.9rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#080635;stroke-width:1.5"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#080635;stroke-width:1.5"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><span class="lbl">load</span></div></div>
<div v-click="2" class="g" style="grid-area: 3 / 3"><div class="sn"><span class="i-ph-database-bold"></span><span>Memory</span></div></div>
<div v-click="3" class="g" style="grid-area: 1 / 4"><div class="arr"><div class="lbl">full context</div><svg viewBox="0 0 70 30" style="width: 3rem; height: 1.3rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><div class="lbl">answer</div></div></div>
<div v-click="3" class="g" style="grid-area: 1 / 5"><div class="sn sm"><span class="i-ph-brain-bold"></span><span>LLM</span></div></div>
</div>
<div class="flex flex-col gap-3">
<div v-click="4" class="ctx-part">
<div class="hd"><span class="i-ph-stack-bold"></span> The context grows every turn</div>
<div class="flex items-end gap-2">
<div class="stk"><div class="chips"><div class="chip s">system</div><div class="chip u">user</div></div><div class="slbl">turn 1</div></div>
<div class="stk"><div class="chips"><div class="chip s">system</div><div class="chip u">user</div><div class="chip a">assistant</div><div class="chip u">user</div></div><div class="slbl">turn 2</div></div>
<div class="stk"><div class="chips"><div class="chip s">system</div><div class="chip u">user</div><div class="chip a">assistant</div><div class="chip u">user</div><div class="chip a">assistant</div><div class="chip u">user</div></div><div class="slbl">turn 3</div></div>
</div>
<div class="text-xs dm-muted mt-2">After every turn the orchestration stores the full list in memory, one record per session.</div>
</div>
<div v-click="5" class="ctx-part">
<div class="hd"><span class="i-ph-frame-corners-bold"></span> The context window</div>
<div class="text-xs">The maximum number of tokens an LLM can handle in one call. When the context grows past it, the orchestration trims or summarises the oldest turns.</div>
</div>
</div>
</div>

<style>
.sn { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.15rem; min-width: 6rem; height: 3.6rem; padding: 0 0.6rem; border: 1.5px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.7rem; font-weight: 700; color: var(--dm-navy); text-align: center; }
.sn [class^="i-ph"] { font-size: 1.6rem; color: var(--dm-purple); }
.sn.sm { border-color: var(--dm-purple); }
.arr { display: flex; flex-direction: column; align-items: center; }
.varr { display: flex; align-items: center; gap: 0.3rem; }
.sch .lbl { font-size: 0.7rem; color: var(--dm-muted); text-align: center; line-height: 1.2; }
.s24 { display: grid; grid-template-columns: auto auto auto auto auto; align-items: center; justify-items: center; column-gap: 0.8rem; justify-content: center; }
.ctx-part { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.45rem; }
.stk { display: flex; flex-direction: column; align-items: center; gap: 0.2rem; }
.stk .chips { display: flex; flex-direction: column-reverse; gap: 2px; }
.stk .chip { width: 4.4rem; font-size: 0.7rem; text-align: center; padding: 1px 0; border-radius: 4px; }
.chip.s { background: var(--dm-navy); color: #fff; }
.chip.u { background: var(--dm-purple); color: #fff; }
.chip.a { background: #e5e6ff; color: var(--dm-navy); }
.stk .slbl { font-size: 0.7rem; color: var(--dm-muted); }
</style>

<!--
Every AI application has the same three building blocks. The entry point is where the user asks the question: a chat window, a Slack bot, a button in a product or an API. The LLM is the model behind an API, and it is stateless (see calling an LLM). In between sits the orchestration: the application code that receives the question, builds the message list, calls the model and passes the answer back.
The orchestration is also where the conversation lives. As on the previous slide, the context grows every turn: the system prompt, every question and every answer. After turn 3 the list already holds six messages, and all of them go to the LLM again with the next question.
After every turn the orchestration stores that message list in memory, for example a database, with one record per session. That stored context is the memory of the conversation.
The context window is the maximum number of tokens a model can handle in one call: instructions, the whole conversation and the answer together. Every turn adds to the context, so a long conversation eventually no longer fits.
When the context grows past the context window, the orchestration has to trim it or summarise the oldest turns. This is short-term memory for one session. The model itself never remembered anything: a session can be resumed later only because the orchestration loads the stored messages and sends them again.
This one cannot act yet; tools come on the next two slides.
The next slides add the other building blocks of the schema: tools and internal knowledge.
-->
