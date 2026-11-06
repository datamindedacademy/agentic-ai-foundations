---
tag: From LLM to agent
outline: 31
timeline: tools
---


# Harness and agent

<div class="grid mt-1" style="grid-template-columns: 1fr 18rem; gap: 1.2rem; align-items: center">
<div class="schema">
<img src="/img/schema-entrypoint.png" class="el" style="height: 3.8rem; margin-top: 9.5rem" alt="Entrypoint: a person pointing at a search">
<div class="arr-wrap" style="margin-top: 10rem"><div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30" style="width: 3.4rem; height: 1.5rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer</div></div></div>
<div class="grp agent">
<div v-click="2" class="frame"><div class="grp-lbl">Agent</div></div>
<div class="flex items-start gap-1">
<div class="grp harness">
<div v-click="1" class="frame"><div class="grp-lbl">Harness</div></div>
<div class="flex flex-col items-center">
<img src="/img/schema-tools.png" class="el" style="height: 3.8rem" alt="Tools: a gear">
<div class="varr"><span class="lbl">result</span><svg viewBox="0 0 30 60" style="width: 1.4rem; height: 2rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><span class="lbl">call</span></div>
<img src="/img/schema-orchestration.png" class="el" style="height: 4.8rem" alt="Orchestration: a figure with a top hat">
<div class="varr"><span class="lbl">store</span><svg viewBox="0 0 30 60" style="width: 1.4rem; height: 2rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><span class="lbl">load</span></div>
<img src="/img/schema-memory.png" class="el" style="height: 4rem" alt="Memory: a database with a lock">
</div>
</div>
<div class="arr-wrap" style="margin-top: 8.6rem"><div class="arr"><div class="lbl">context + tools</div><svg viewBox="0 0 70 30" style="width: 3.4rem; height: 1.5rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#1a1a2e;stroke-width:1.6"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#1a1a2e;stroke-width:1.6"/></svg><div class="lbl">answer or tool call</div></div></div>
<img src="/img/schema-llm.png" class="el" style="height: 3.8rem; margin-top: 8.1rem" alt="LLM: a cloud with a key">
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
The orchestration together with its tools and memory is the harness: the code around the model. Harness plus LLM is the agent. On the slide the Harness box appears on the first click, the Agent box on the second.
Tools give the agent eyes and hands. Eyes to read the world: query a database, search the web, read files. Hands to change it: send an email, update a record, create a ticket, run code.
That is what makes an agent agentic: it no longer only talks about the world, it looks things up and acts in it. The next slides show the loop this creates and how tools are connected in a standard way (MCP).
-->
