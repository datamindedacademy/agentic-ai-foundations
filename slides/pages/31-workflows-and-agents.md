---
tag: Timeline
outline: 31
timeline: workflows
source: '<a href="https://www.anthropic.com/engineering/building-effective-agents">Building effective agents</a>, Anthropic Engineering'
---

# A workflow fixes the steps, an agent chooses them

<div class="grid grid-cols-2 gap-5 mt-2">
<div v-click="1" class="pt">
<div class="hd"><span class="i-ph-arrow-right-bold ico"></span> Workflow: prompt chaining</div>
<div class="sub">The steps are fixed in code</div>
<svg viewBox="0 0 236 100" class="w-full" style="height: 7.6rem"><rect x="4" y="34" width="60" height="36" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="34.0" y="55.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Outline</text><rect x="88" y="34" width="60" height="36" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="118.0" y="55.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Check</text><rect x="172" y="34" width="60" height="36" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="202.0" y="55.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Write</text><path d="M64,52 L88,52" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M83.0,54.0 L88,52 L83.0,50.0" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M148,52 L172,52" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M167.0,54.0 L172,52 L167.0,50.0" style="fill: none; stroke: #080635; stroke-width: 1.4"/><rect x="68" y="14" width="16" height="16" rx="3" style="fill: #543EDC"/><path d="M71,22 L75,26 L81,18" style="fill: none; stroke: #fff; stroke-width: 1.8"/><text x="76" y="10" text-anchor="middle" style="font-size: 7px; fill: #4a4868; font-family: DM Sans, sans-serif">gate</text><text x="118" y="88" text-anchor="middle" style="font-size: 8px; fill: #080635; font-family: DM Sans, sans-serif">Fixed in code</text></svg>
<div class="ex"><b>Example:</b> outline, check against criteria, write the document.</div>
</div>
<div v-click="2" class="pt ag">
<div class="hd"><span class="i-ph-robot-bold ico"></span> Agent: orchestrator with subagents</div>
<div class="sub">The model chooses the steps</div>
<svg viewBox="0 0 236 134" class="w-full" style="height: 7.6rem"><rect x="78" y="4" width="80" height="26" rx="6" style="fill: #efeaff; stroke: #543EDC; stroke-width: 1.5"/><text x="118.0" y="20.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Lead agent</text><rect x="4" y="66" width="64" height="22" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="36.0" y="80.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Subagent</text><rect x="14" y="94" width="44" height="14" rx="3" style="fill: #fff; stroke: #543EDC; stroke-width: 1.2; stroke-dasharray: 3 2"/><text x="36" y="104" text-anchor="middle" style="font-size: 6.5px; fill: #543EDC; font-family: DM Sans, sans-serif">own context</text><rect x="86" y="66" width="64" height="22" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="118.0" y="80.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Subagent</text><rect x="96" y="94" width="44" height="14" rx="3" style="fill: #fff; stroke: #543EDC; stroke-width: 1.2; stroke-dasharray: 3 2"/><text x="118" y="104" text-anchor="middle" style="font-size: 6.5px; fill: #543EDC; font-family: DM Sans, sans-serif">own context</text><rect x="168" y="66" width="64" height="22" rx="6" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/><text x="200.0" y="80.0" text-anchor="middle" style="font-size: 8.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Subagent</text><rect x="178" y="94" width="44" height="14" rx="3" style="fill: #fff; stroke: #543EDC; stroke-width: 1.2; stroke-dasharray: 3 2"/><text x="200" y="104" text-anchor="middle" style="font-size: 6.5px; fill: #543EDC; font-family: DM Sans, sans-serif">own context</text><path d="M118,30 L36,66" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M118,30 L118,66" style="fill: none; stroke: #080635; stroke-width: 1.4"/><path d="M118,30 L200,66" style="fill: none; stroke: #080635; stroke-width: 1.4"/><text x="52" y="46" text-anchor="middle" style="font-size: 7px; fill: #4a4868; font-family: DM Sans, sans-serif">summary</text><text x="184" y="46" text-anchor="middle" style="font-size: 7px; fill: #4a4868; font-family: DM Sans, sans-serif">summary</text><text x="118" y="130" text-anchor="middle" style="font-size: 8px; fill: #080635; font-family: DM Sans, sans-serif">Model chooses the steps</text></svg>
<div class="ex"><b>Example:</b> a coding agent that explores a codebase and fixes an issue.</div>
</div>
</div>
<div v-click="3" class="goal">Start with the simplest pattern that works. Add autonomy only when it measurably helps.</div>

<style>
.pt { padding: 0.7rem 0.9rem; border-radius: 12px; border: 1px solid var(--dm-card-border); background: var(--dm-card); font-size: 0.74rem; }
.pt.ag { background: #e5e6ff; border-color: var(--dm-purple); }
.pt .hd { font-weight: 700; display: flex; align-items: center; gap: 0.4rem; font-size: 0.9rem; }
.pt .ico { color: var(--dm-purple); font-size: 1.2rem; }
.pt .sub { color: var(--dm-muted); margin: 0.1rem 0 0.5rem; }
.pt .ex { margin-top: 0.5rem; }
.goal { margin-top: 0.9rem; padding: 0.55rem 1rem; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 0.82rem; border-radius: 10px; text-align: center; }
</style>

<!--
Not every AI system should be a free agent. Anthropic's distinction: workflows orchestrate LLMs and tools through predefined code paths; agents let the LLM direct its own process and tool use. Two examples show the range.
Workflow, prompt chaining: a fixed sequence of calls, each working on the output of the previous one, with optional checks (gates) in between. Example: write an outline, check it against criteria, then write the document. The task splits cleanly into fixed steps, and each call has an easier job. Predictable, testable and cheap.
Agent, orchestrator with subagents: a lead agent decides at run time how to split the task and hands the parts to subagents, each with its own clean context that returns only a summary. Claude Code uses subagents to explore a codebase or review code. Flexible for open-ended problems, but with higher cost, higher latency and the risk that errors compound over many steps.
Other patterns, mentioned but not drawn. Routing: classify the input and send it to a specialised prompt or model. Parallelisation: run independent calls at the same time and combine the results, by sectioning a task or by voting. Evaluator and optimiser: one call generates, another reviews, and they loop until the result passes.
Use a workflow when the task is well defined and predictability matters. Use an agent when flexibility and model-driven decisions matter. Many business processes are best served by a workflow with one or two agent steps. Anthropic's advice: find the simplest solution possible and only add complexity when it measurably improves the outcome.
-->
