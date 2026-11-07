---
tag: Timeline
outline: 32
timeline: context
source: '<a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">Effective context engineering for AI agents</a>, Anthropic. <a href="https://rlancemartin.github.io/2025/06/23/context_engineering">Context engineering for agents</a>, Lance Martin. <a href="https://agents.md">AGENTS.md</a>. Du et al., <a href="https://arxiv.org/abs/2510.05381">arXiv:2510.05381</a>'
---

# Context engineering decides what the agent sees

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid gap-5 mt-2" style="grid-template-columns: 2fr 3fr">
<div>
<div v-click="1" class="h">Why: three limits of the LLM</div>
<div v-click="1" class="cd">
<div class="t"><span class="i-ph-gauge-bold ico"></span> Limited attention</div>
<img src="/img/attention-llm.png" class="w-full object-contain" style="max-height: 5.6rem" alt="LLM context degradation: performance drops as context length grows">
</div>
<div v-click="2" class="cd"><div class="t"><span class="i-ph-snowflake-bold ico"></span> Frozen</div>Knowledge stops at the cut-off.</div>
<div v-click="3" class="cd"><div class="t"><span class="i-ph-buildings-bold ico"></span> Generic</div>No company data.</div>
</div>
<div>
<div v-click="4" class="h">How: curate the context window</div>
<div v-click="4" class="win">
<div class="wl">Context window</div>
<div class="grid grid-cols-2 gap-2">
<div v-click="5" class="ch"><span class="i-ph-file-text-bold ico"></span><div><b>AGENTS.md</b><br>always loaded</div></div>
<div v-click="6" class="ch"><span class="i-ph-lightbulb-bold ico"></span><div><b>Skills</b><br>loaded when needed</div></div>
<div v-click="7" class="ch"><span class="i-ph-wrench-bold ico"></span><div><b>Tools and MCP</b><br>look up and act</div></div>
<div v-click="8" class="ch"><span class="i-ph-magnifying-glass-bold ico"></span><div><b>Retrieval</b><br>the right documents</div></div>
<div v-click="9" class="ch"><span class="i-ph-users-three-bold ico"></span><div><b>Subagents</b><br>own clean context</div></div>
<div v-click="10" class="ch"><span class="i-ph-arrows-in-simple-bold ico"></span><div><b>Compaction</b><br>summarise history</div></div>
</div>
</div>
</div>
</div>
<div v-click="11" class="goal">The goal: the smallest set of high-signal tokens that makes the right answer likely.</div>

<style>
.h { font-weight: 700; font-size: 0.85rem; color: var(--dm-navy); margin-bottom: 0.4rem; }
.cd { padding: 0.4rem 0.7rem; margin-bottom: 0.4rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.72rem; }
.cd .t { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; font-size: 0.78rem; margin-bottom: 0.1rem; }
.ico { color: var(--dm-purple); font-size: 1.1rem; flex: none; }
.win { padding: 0.9rem 0.8rem 0.8rem; border: 2px dashed var(--dm-purple); border-radius: 14px; position: relative; margin-top: 0.7rem; min-height: 12rem; }
.wl { position: absolute; top: -0.65rem; left: 0.9rem; background: #fff; padding: 0 0.5rem; font-weight: 700; font-size: 0.72rem; color: var(--dm-purple); }
.ch { display: flex; align-items: center; gap: 0.5rem; padding: 0.45rem 0.6rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; line-height: 1.3; }
.goal { margin-top: 0.7rem; padding: 0.55rem 1rem; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 0.8rem; border-radius: 10px; text-align: center; }
.tbc { position: absolute; top: -0.3rem; right: 0; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
The LLM inside an agent has three limits. Limited attention: the fuller the context window, the worse the answers, even when the right information is in there. Performance drops by 13.9% to 85% as the context grows, and the optimal range sits well below the maximum window (Du et al.). Frozen: it only knows its training data, up to a cut-off date. Generic: it knows nothing about the company's own data.
So what goes into the context is decisive: not too little, or the agent guesses, and not too much, or its attention degrades. Prompt engineering is wording one instruction well. Context engineering is broader: an agent runs many steps, and at every step something decides what goes into the window. The goal is the smallest set of high-signal tokens that makes the right answer likely (Anthropic).
The main options, one line each. AGENTS.md: a plain file with the instructions every session needs, always loaded (Claude Code reads CLAUDE.md, the same idea). Skills: knowledge for one kind of task that loads only when the task needs it. Tools and MCP: what the agent can look up and do. Retrieval (RAG): fetch the right documents when needed, paste them into the prompt and let the model answer from them. Subagents: a helper agent that works in its own clean context and returns only a summary, so the main context stays small. Compaction: summarise the oldest part of the history.
Four groups after Lance Martin, notes only: write (notes, memory files), select (RAG, tool search, MCP, skills), compress (summaries, compaction), isolate (subagents, sandbox).
VERIFY: Du et al., Context Length Alone Hurts LLM Performance Despite Perfect Retrieval (arXiv:2510.05381), source of the chart.
-->
