---
tag: From LLM to agent
outline: 27
timeline: tools
concepts: ['Agent', 'Harness', 'Tool']
---


# Harness and agent

<div class="grid mt-1" style="grid-template-columns: 1fr 18rem; gap: 1.2rem; align-items: center">
<div class="sch s26">
<div class="sn"><span class="i-ph-chat-circle-text-bold"></span><span>Entrypoint</span></div>
<div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30" style="width: 3.4rem; height: 1.5rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><div class="lbl">answer</div></div>
<div class="grp agent">
<div v-click="2" class="frame"><div class="grp-lbl">Agent</div></div>
<div class="flex items-center gap-2">
<div class="grp harness">
<div v-click="1" class="frame"><div class="grp-lbl">Harness</div></div>
<div class="flex flex-col items-center">
<div class="sn"><span class="i-ph-wrench-bold"></span><span>Tools</span></div>
<div class="varr"><span class="lbl">result</span><svg viewBox="0 0 30 60" style="width: 1.3rem; height: 1.9rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#080635;stroke-width:1.5"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#080635;stroke-width:1.5"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><span class="lbl">call</span></div>
<div class="sn"><span class="i-ph-flow-arrow-bold"></span><span>Orchestration</span></div>
<div class="varr"><span class="lbl">store</span><svg viewBox="0 0 30 60" style="width: 1.3rem; height: 1.9rem"><line x1="9" y1="56" x2="9" y2="4" style="stroke:#080635;stroke-width:1.5"/><path d="M4 12 L9 3 L14 12" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="21" y1="4" x2="21" y2="56" style="stroke:#080635;stroke-width:1.5"/><path d="M16 48 L21 57 L26 48" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><span class="lbl">load</span></div>
<div class="sn"><span class="i-ph-database-bold"></span><span>Memory</span></div>
</div>
</div>
<div class="arr"><div class="lbl">context + tools</div><svg viewBox="0 0 70 30" style="width: 3.4rem; height: 1.5rem"><line x1="3" y1="9" x2="65" y2="9" style="stroke:#080635;stroke-width:1.5"/><path d="M57 4 L66 9 L57 14" style="fill:none;stroke:#080635;stroke-width:1.5"/><line x1="5" y1="21" x2="67" y2="21" style="stroke:#080635;stroke-width:1.5"/><path d="M13 16 L4 21 L13 26" style="fill:none;stroke:#080635;stroke-width:1.5"/></svg><div class="lbl">answer or tool call</div></div>
<div class="sn sm"><span class="i-ph-brain-bold"></span><span>LLM</span></div>
</div>
</div>
</div>
<div class="flex flex-col gap-3">
<div v-click="3" class="ctx-part">
<div class="hd"><span class="i-ph-eye-bold"></span> Eyes: get information</div>
<div class="text-xs">Query a database, search the web, read files and documents.</div>
</div>
<div v-click="4" class="ctx-part">
<div class="hd"><span class="i-ph-hand-bold"></span> Hands: make changes</div>
<div class="text-xs">Send an email, update a CRM record, create a ticket, run code.</div>
</div>
<div v-click="5" class="ctx-part navy">Tools make the agent agentic: it no longer only talks, it looks things up and acts.</div>
</div>
</div>

<style>
.sn { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.15rem; min-width: 6rem; height: 3.6rem; padding: 0 0.6rem; border: 1.5px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.7rem; font-weight: 700; color: var(--dm-navy); text-align: center; }
.sn [class^="i-ph"] { font-size: 1.6rem; color: var(--dm-purple); }
.sn.sm { border-color: var(--dm-purple); }
.arr { display: flex; flex-direction: column; align-items: center; }
.varr { display: flex; align-items: center; gap: 0.3rem; }
.sch .lbl { white-space: nowrap; font-size: 0.7rem; color: var(--dm-muted); text-align: center; line-height: 1.2; }
.s26 { display: flex; align-items: center; justify-content: center; gap: 0.3rem; }
.grp { position: relative; padding: 1.5rem 0.7rem; }
.grp > .frame { position: absolute; inset: 0; border: 2px dashed var(--dm-purple); border-radius: 14px; pointer-events: none; }
.grp.harness > .frame { border-color: var(--dm-navy); }
.grp-lbl { position: absolute; top: 0.25rem; left: 0.6rem; font-size: 0.8rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; }
.grp.harness .grp-lbl { color: var(--dm-navy); }
.ctx-part { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; }
.ctx-part .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.3rem; }
.ctx-part.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
</style>

<!--
The same schema as the components slide, with one new building block on top: tools.
The orchestration now sends the model not only the context but also the list of available tools. The model answers with text or with a tool call. On a tool call, the orchestration runs the tool and sends the result back to the model, exactly as on the previous slide.
Tools are part of the harness: the harness decides which tools exist, runs them and checks what is allowed.
The orchestration together with its tools and memory is the harness: the code around the model. Harness plus LLM is the agent: an LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done. On the slide the Harness box appears on the first click, the Agent box on the second.
Tools give the agent eyes and hands. Eyes to get information: query a database, search the web, read files. Hands to make changes: send an email, update a record, create a ticket, run code.
That is what makes an agent agentic: it no longer only talks about the world, it looks things up and acts in it. The next slides show the loop this creates and how tools are connected in a standard way (MCP).
-->
