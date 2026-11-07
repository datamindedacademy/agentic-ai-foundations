---
tag: From LLM to agent
outline: 26
timeline: tools
---


# Harness and agent

<div class="grid mt-1" style="grid-template-columns: 1fr 18rem; gap: 1.2rem; align-items: center">
<div class="flex justify-center items-center">

<div class="grid" style="zoom: 0.68">
<div style="grid-area: 1 / 1" v-show="$clicks === 0">

```mermaid
---
config:
  theme: base
  look: handDrawn
  flowchart:
    padding: 12
    nodeSpacing: 30
    rankSpacing: 45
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
  T["<div style='width:110px;height:54px;margin:0 auto;background:url(/img/icon-tools.png) center/contain no-repeat'></div><b>Tools</b>&nbsp;"]
  M["<div style='width:88px;height:94px;margin:0 auto;background:url(/img/icon-memory.png) center/contain no-repeat'></div><b>Memory</b>&nbsp;"]
  L["<div style='width:100px;height:72px;margin:0 auto;background:url(/img/icon-llm.png) center/contain no-repeat'></div><b>LLM</b>&nbsp;"]
  E <-->|"question / answer&nbsp;"| O
  O <-->|call / result| T
  O <-->|store / load| M
  O <-->|context + tools / answer or tool call| L
```

</div>
<div style="grid-area: 1 / 1" v-show="$clicks === 1">

```mermaid
---
config:
  theme: base
  look: handDrawn
  flowchart:
    padding: 12
    nodeSpacing: 30
    rankSpacing: 45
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
  L["<div style='width:100px;height:72px;margin:0 auto;background:url(/img/icon-llm.png) center/contain no-repeat'></div><b>LLM</b>&nbsp;"]
  subgraph H["Harness&nbsp;"]
    O["<div style='width:48px;height:83px;margin:0 auto;background:url(/img/icon-orchestration.png) center/contain no-repeat'></div><b>Orchestration</b>&nbsp;"]
    T["<div style='width:110px;height:54px;margin:0 auto;background:url(/img/icon-tools.png) center/contain no-repeat'></div><b>Tools</b>&nbsp;"]
    M["<div style='width:88px;height:94px;margin:0 auto;background:url(/img/icon-memory.png) center/contain no-repeat'></div><b>Memory</b>&nbsp;"]
  end
  E <-->|"question / answer&nbsp;"| O
  O <-->|call / result| T
  O <-->|store / load| M
  O <-->|context + tools / answer or tool call| L
  style H stroke:#080635,stroke-width:3px,stroke-dasharray:8 6
```

</div>
<div style="grid-area: 1 / 1" v-show="$clicks >= 2">

```mermaid
---
config:
  theme: base
  look: handDrawn
  flowchart:
    padding: 12
    nodeSpacing: 30
    rankSpacing: 45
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
  subgraph A["Agent&nbsp;"]
    L["<div style='width:100px;height:72px;margin:0 auto;background:url(/img/icon-llm.png) center/contain no-repeat'></div><b>LLM</b>&nbsp;"]
    subgraph H["Harness&nbsp;"]
      O["<div style='width:48px;height:83px;margin:0 auto;background:url(/img/icon-orchestration.png) center/contain no-repeat'></div><b>Orchestration</b>&nbsp;"]
    T["<div style='width:110px;height:54px;margin:0 auto;background:url(/img/icon-tools.png) center/contain no-repeat'></div><b>Tools</b>&nbsp;"]
    M["<div style='width:88px;height:94px;margin:0 auto;background:url(/img/icon-memory.png) center/contain no-repeat'></div><b>Memory</b>&nbsp;"]
    end
  end
  E["<div style='width:110px;height:64px;margin:0 auto;background:url(/img/icon-entrypoint.png) center/contain no-repeat'></div><b>Entrypoint</b>&nbsp;"]
  E <-->|"question / answer&nbsp;"| O
  O <-->|call / result| T
  O <-->|store / load| M
  O <-->|context + tools / answer or tool call| L
  style H stroke:#080635,stroke-width:3px,stroke-dasharray:8 6
  style A stroke:#543edc,stroke-width:3px,stroke-dasharray:8 6
```

</div>
</div>

</div>
<div class="flex flex-col gap-3">
<div v-click="3" class="ctx-part">
<div class="hd"><span class="i-ph-eye-bold"></span> Eyes: read the world</div>
<div class="text-xs">Query a database, search the web, read files and documents.</div>
</div>
<div v-click="4" class="ctx-part">
<div class="hd"><span class="i-ph-hand-bold"></span> Hands: change the world</div>
<div class="text-xs">Send an email, update a CRM record, create a ticket, run code.</div>
</div>
<div v-click="5" class="ctx-part navy">Tools make the agent agentic: it no longer only talks, it looks things up and acts.</div>
</div>
</div>

<style>
.schema { display: flex; align-items: flex-start; justify-content: center; gap: 0.3rem; }
.grp { position: relative; padding: 1.6rem 0.7rem 0.6rem; }
.grp > .frame { position: absolute; inset: 0; border: 3px dashed var(--dm-purple); border-radius: 14px; pointer-events: none; }
.grp.harness { padding: 1.7rem 0.8rem 0.6rem; }
.grp.harness > .frame { border-color: var(--dm-navy); }
.grp-lbl { position: absolute; top: 0.25rem; left: 0.6rem; font-size: 0.8rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; }
.grp.harness .grp-lbl { color: var(--dm-navy); }
.arr { display: flex; flex-direction: column; align-items: center; }
.varr { display: flex; align-items: center; gap: 0.3rem; }
.schema .lbl { font-size: 0.5rem; color: var(--dm-muted); }
.ctx-part { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.3rem; }
.ctx-part.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
</style>

<!--
The same schema as the components slide, with one new building block on top: tools.
The orchestration now sends the model not only the context but also the list of available tools. The model answers with text or with a tool call. On a tool call, the orchestration runs the tool and sends the result back to the model, exactly as on the previous slide.
Tools are part of the harness: the harness decides which tools exist, runs them and checks what is allowed.
The orchestration together with its tools and memory is the harness: the code around the model. Harness plus LLM is the agent: an LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done. On the slide the Harness box appears on the first click, the Agent box on the second.
Tools give the agent eyes and hands. Eyes to read the world: query a database, search the web, read files. Hands to change it: send an email, update a record, create a ticket, run code.
That is what makes an agent agentic: it no longer only talks about the world, it looks things up and acts in it. The next slides show the loop this creates and how tools are connected in a standard way (MCP).
-->
