---
tag: Timeline
outline: 30
timeline: context
---

# Context engineering decides what the agent sees


<div class="grid gap-4 mt-2" style="grid-template-columns: 2fr 5fr">
<div>
<div v-click="1" class="h">Why: three limits of the LLM</div>
<div v-click="1" class="cd">
<div class="t"><span class="i-ph-gauge-bold ico"></span> Limited attention</div>
<img src="/img/attention-llm.png" class="w-full object-contain" style="max-height: 4.2rem" alt="LLM context degradation: performance drops as context length grows">
</div>
<div v-click="2" class="cd"><div class="t"><span class="i-ph-snowflake-bold ico"></span> Frozen</div>Knowledge stops at the cut-off.</div>
<div v-click="3" class="cd"><div class="t"><span class="i-ph-buildings-bold ico"></span> Generic</div>No company data.</div>
</div>
<div>
<div v-click="4" class="h">How: curate the context window</div>
<div v-click="4" class="win">
<div class="wl">Context window</div>
<div class="flex flex-col gap-2">
<div v-click="5" class="rw">
<div class="ch hl"><span class="i-ph-file-text-bold ico"></span><div><b>AGENTS.md</b><br>always loaded</div></div>
<div class="code"># AGENTS.md<br>Build: npm run build<br>Test: npm test<br>Style: TypeScript, no default exports<br>Never commit to main.</div>
</div>
<div v-click="6" class="rw">
<div class="ch hl"><span class="i-ph-lightbulb-bold ico"></span><div><b>Skills</b><br>loaded when needed</div></div>
<div class="code">&#45;&#45;&#45;<br><b class="fl">name: pdf</b><br><b class="fl">description: Read, fill in and merge PDF files. Use when a task involves a PDF.</b><br>allowed-tools: Read, Bash(python scripts/*)<br>&#45;&#45;&#45;<br># Working with PDFs<br>## Fill in a form<br>Read forms.md first, then run scripts/fill_form.py.<br>Compare the result with examples/filled-form.pdf.<br>## Merge or split files<br>See reference.md for all options.</div>
</div>
<div v-click="7" class="ch dots"><span class="i-ph-dots-three-bold ico"></span></div>
</div>
</div>
</div>
</div>
<div v-click="8" class="goal">The goal: the smallest set of high-signal tokens that makes the right answer likely.</div>

<style>
.h { font-weight: 700; font-size: 0.85rem; color: var(--dm-navy); margin-bottom: 0.4rem; }
.cd { padding: 0.4rem 0.7rem; margin-bottom: 0.4rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.72rem; }
.cd .t { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; font-size: 0.78rem; margin-bottom: 0.1rem; }
.ico { color: var(--dm-purple); font-size: 1.1rem; flex: none; }
.win { padding: 0.7rem 0.8rem 0.5rem; border: 2px dashed var(--dm-purple); border-radius: 14px; position: relative; margin-top: 0.7rem; }
.wl { position: absolute; top: -0.65rem; left: 0.9rem; background: #fff; padding: 0 0.5rem; font-weight: 700; font-size: 0.72rem; color: var(--dm-purple); }
.ch { display: flex; align-items: center; gap: 0.5rem; padding: 0.45rem 0.6rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; line-height: 1.3; }
.ch.hl { border-color: var(--dm-purple); }
.ch.dots { justify-content: center; padding: 0.1rem 0.6rem; }
.ch.dots .ico { font-size: 1.6rem; }
.rw { display: grid; grid-template-columns: 8rem 1fr; gap: 0.6rem; align-items: center; }
.pn { padding: 0.45rem 0.7rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.66rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.3rem; font-size: 0.72rem; }
.code { font-family: monospace; font-size: 0.54rem; line-height: 1.4; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.3rem 0.5rem; white-space: pre; }
.code .fl { color: var(--dm-purple); font-weight: 700; }
.cap { margin-top: 0.3rem; font-size: 0.6rem; color: var(--dm-muted); line-height: 1.3; }
.goal { margin-top: 0.7rem; padding: 0.55rem 1rem; background: var(--dm-navy); color: #fff; font-weight: 700; font-size: 0.8rem; border-radius: 10px; text-align: center; }
</style>

<!--
The LLM inside an agent has three limits. Limited attention: the fuller the context window, the worse the answers, even when the right information is in there. Performance drops by 13.9% to 85% as the context grows, and the optimal range sits well below the maximum window (Du et al.). Frozen: it only knows its training data, up to a cut-off date. Generic: it knows nothing about the company's own data.
So what goes into the context is decisive: not too little, or the agent guesses, and not too much, or its attention degrades. Prompt engineering is wording one instruction well. Context engineering is broader: an agent runs many steps, and at every step something decides what goes into the window. The goal is the smallest set of high-signal tokens that makes the right answer likely (Anthropic).
The main options, one line each. AGENTS.md: a plain file with the instructions every session needs: how to build and test, the style, the rules. It is always loaded, so keep it short (Claude Code reads CLAUDE.md, the same idea). Skills: a folder with a SKILL.md for one kind of task. Only its name and description (about 100 tokens) are always loaded; the rest is read when the task matches the description, and linked files and scripts only when the instructions point to them. This is called progressive disclosure. Tools and MCP: what the agent can look up and do. Retrieval (RAG): fetch the right documents when needed, paste them into the prompt and let the model answer from them. Subagents: a helper agent that works in its own clean context and returns only a summary, so the main context stays small. Compaction: summarise the oldest part of the history.
Four groups after Lance Martin, notes only: write (notes, memory files), select (RAG, tool search, MCP, skills), compress (summaries, compaction), isolate (subagents, sandbox).
VERIFY: Du et al., Context Length Alone Hurts LLM Performance Despite Perfect Retrieval (arXiv:2510.05381), source of the chart.
References: Effective context engineering for AI agents (https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic. Context engineering for agents (https://rlancemartin.github.io/2025/06/23/context_engineering), Lance Martin. AGENTS.md (https://agents.md). Du et al., arXiv:2510.05381 (https://arxiv.org/abs/2510.05381)
-->
