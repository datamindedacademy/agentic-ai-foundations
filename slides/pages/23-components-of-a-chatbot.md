---
tag: From LLM to agent
outline: 23
timeline: chatgpt
---


# Components of a chatbot

<div class="grid mt-1" style="grid-template-columns: 1fr 19rem; gap: 1.2rem; align-items: center">
<div class="schema">
<img v-click="1" src="/img/schema-entrypoint.png" class="el" style="height: 4.6rem; margin-top: 4.2rem" alt="Entrypoint: a person pointing at a search">
<div v-click="1" class="arr-wrap" style="margin-top: 5rem"><div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<div class="grp agent">
<div class="flex items-start gap-1">
<div class="grp harness">
<div class="flex flex-col items-center">
<img v-click="2" src="/img/schema-orchestration.png" class="el" style="height: 5.8rem" alt="Orchestration: a figure with a top hat">
<div v-click="2" class="varr"><span class="lbl">store</span><svg viewBox="0 0 30 60" style="width: 1.5rem; height: 2.6rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><span class="lbl">load</span></div>
<img v-click="2" src="/img/schema-memory.png" class="el" style="height: 5rem" alt="Memory: a database with a lock">
</div>
</div>
<div v-click="3" class="arr-wrap" style="margin-top: 3.4rem"><div class="arr"><div class="lbl">full context</div><svg viewBox="0 0 70 30" style="width: 3.6rem; height: 1.6rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<img v-click="3" src="/img/schema-llm.png" class="el" style="height: 4.6rem; margin-top: 2.6rem" alt="LLM: a cloud with a key">
</div>
</div>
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
<div class="hd"><span class="i-ph-arrow-counter-clockwise-bold"></span> Resume a session</div>
<div class="text-xs">Load the stored context from memory, add the new question and send it all to the LLM again.</div>
</div>
</div>
</div>

<style>
.schema { display: flex; align-items: flex-start; justify-content: center; gap: 0.3rem; }
.grp { position: relative; padding: 1.2rem 0.6rem 0.5rem; }
.grp > .frame { position: absolute; inset: 0; border: 1.5px dashed var(--dm-purple); border-radius: 14px; pointer-events: none; }
.grp.agent { padding: 1.3rem 0.7rem 0.6rem; }
.grp.harness { padding: 1.3rem 0.7rem 0.5rem; }
.grp.harness > .frame { border-color: var(--dm-navy); }
.grp.harness .grp-lbl { white-space: normal; line-height: 1.25; }
.grp-lbl { position: absolute; top: 0.25rem; left: 0.6rem; font-size: 0.55rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; }
.grp.harness .grp-lbl { color: var(--dm-navy); }
.arr { display: flex; flex-direction: column; align-items: center; }
.varr { display: flex; align-items: center; gap: 0.3rem; }
.schema .lbl { font-size: 0.52rem; color: var(--dm-muted); }
.ctx-part { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.45rem; }
.stk { display: flex; flex-direction: column; align-items: center; gap: 0.2rem; }
.stk .chips { display: flex; flex-direction: column; gap: 2px; }
.stk .chip { width: 4.4rem; font-size: 0.46rem; text-align: center; padding: 1px 0; border-radius: 4px; }
.chip.s { background: var(--dm-navy); color: #fff; }
.chip.u { background: var(--dm-purple); color: #fff; }
.chip.a { background: #e5e6ff; color: var(--dm-navy); }
.stk .slbl { font-size: 0.55rem; color: var(--dm-muted); }
</style>

<!--
Every AI application has the same three building blocks. The entry point is where the user asks the question: a chat window, a Slack bot, a button in a product or an API. The LLM is the model behind an API, and it is stateless (see calling an LLM). In between sits the orchestration: the application code that receives the question, builds the message list, calls the model and passes the answer back.
The orchestration is also where the conversation lives. As on the previous slide, the context grows every turn: the system prompt, every question and every answer. After turn 3 the list already holds six messages, and all of them go to the LLM again with the next question.
After every turn the orchestration stores that message list in memory, for example a database, with one record per session. That stored context is the memory of the conversation.
Because of that, a session can be resumed later. When a user reopens an old chat in ChatGPT or Claude, the application loads the stored messages, adds the new question and sends everything to the model again. The model itself never remembered anything.
When the context grows too long for the context window, the orchestration has to trim it or summarise the oldest turns. This is short-term memory for one session.
This one cannot act yet; tools come on the next two slides.
The next slides add the other building blocks of the schema: tools and internal knowledge.
-->
