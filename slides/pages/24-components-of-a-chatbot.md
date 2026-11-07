---
tag: From LLM to agent
outline: 24
timeline: chatgpt
---


# Components of a chatbot

<div class="grid mt-1" style="grid-template-columns: 1fr 19rem; gap: 1.2rem; align-items: center">
<div class="flex justify-center items-center">

<div class="grid" style="zoom: 0.78">
<div style="grid-area: 1 / 1" v-show="$clicks === 1">

```mermaid
---
config:
  theme: base
  look: handDrawn
  flowchart:
    padding: 12
    nodeSpacing: 40
    rankSpacing: 50
  themeVariables:
    fontFamily: DM Sans, Arial, sans-serif
    fontSize: 15px
    primaryColor: "#ffffff"
    primaryBorderColor: "#080635"
    primaryTextColor: "#080635"
    lineColor: "#080635"
    clusterBkg: "#ffffff"
    clusterBorder: "#543edc"
---
flowchart TB
  E["<div style='width:110px;height:64px;margin:0 auto;background:url(/img/icon-entrypoint.png) center/contain no-repeat'></div><b>Entrypoint</b>&nbsp;"]
```

</div>
<div style="grid-area: 1 / 1" v-show="$clicks === 2">

```mermaid
---
config:
  theme: base
  look: handDrawn
  flowchart:
    padding: 12
    nodeSpacing: 40
    rankSpacing: 50
  themeVariables:
    fontFamily: DM Sans, Arial, sans-serif
    fontSize: 15px
    primaryColor: "#ffffff"
    primaryBorderColor: "#080635"
    primaryTextColor: "#080635"
    lineColor: "#080635"
    clusterBkg: "#ffffff"
    clusterBorder: "#543edc"
---
flowchart TB
  E["<div style='width:110px;height:64px;margin:0 auto;background:url(/img/icon-entrypoint.png) center/contain no-repeat'></div><b>Entrypoint</b>&nbsp;"]
  O["<div style='width:48px;height:83px;margin:0 auto;background:url(/img/icon-orchestration.png) center/contain no-repeat'></div><b>Orchestration</b>&nbsp;"]
  M["<div style='width:88px;height:94px;margin:0 auto;background:url(/img/icon-memory.png) center/contain no-repeat'></div><b>Memory</b>&nbsp;"]
  E <-->|"question / answer&nbsp;"| O
  O <-->|store / load| M
```

</div>
<div style="grid-area: 1 / 1" v-show="$clicks >= 3">

```mermaid
---
config:
  theme: base
  look: handDrawn
  flowchart:
    padding: 12
    nodeSpacing: 40
    rankSpacing: 50
  themeVariables:
    fontFamily: DM Sans, Arial, sans-serif
    fontSize: 15px
    primaryColor: "#ffffff"
    primaryBorderColor: "#080635"
    primaryTextColor: "#080635"
    lineColor: "#080635"
    clusterBkg: "#ffffff"
    clusterBorder: "#543edc"
---
flowchart TB
  E["<div style='width:110px;height:64px;margin:0 auto;background:url(/img/icon-entrypoint.png) center/contain no-repeat'></div><b>Entrypoint</b>&nbsp;"]
  O["<div style='width:48px;height:83px;margin:0 auto;background:url(/img/icon-orchestration.png) center/contain no-repeat'></div><b>Orchestration</b>&nbsp;"]
  M["<div style='width:88px;height:94px;margin:0 auto;background:url(/img/icon-memory.png) center/contain no-repeat'></div><b>Memory</b>&nbsp;"]
  L["<div style='width:100px;height:72px;margin:0 auto;background:url(/img/icon-llm.png) center/contain no-repeat'></div><b>LLM</b>&nbsp;"]
  E <-->|"question / answer&nbsp;"| O
  O <-->|store / load| M
  O <-->|full context / answer| L
```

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
