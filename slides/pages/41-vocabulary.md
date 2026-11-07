---
tag: Intermezzo
outline: 41
timeline: agents
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---


# Intermezzo: vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: 1.4rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="vocab-two mt-4">
<div class="dm-compare vocab-table">

| The model | |
|---|---|
| **Token** | A piece of text the model reads and writes, about three quarters of an English word. Usage and prices are counted in tokens. |
| **Context window** | The maximum number of tokens a model can handle in one call: instructions, input and answer together. |
| **Frontier model** | One of the most capable models of the moment, such as GPT, Claude or Gemini. Closed, only available through an API. |
| **Open weights model** | A model whose trained parameters are published, so it can be downloaded and run on own infrastructure. |
| **SLM** | Small language model: small enough to run on a laptop, phone or edge device. |

</div>
<div class="dm-compare vocab-table">

| The agent | |
|---|---|
| **Agent** | An LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done. |
| **Harness** | The code around the model: orchestration, tools and memory. Harness plus LLM is the agent. |
| **Tool** | A function the LLM can ask the harness to run: its eyes (read the world) and hands (change it). |
| **MCP** | Model Context Protocol: an open standard for offering tools, so a vendor maintains one server for every agent. |
| **Context engineering** | Curating what goes into the context window at every step: not too much, not too little. |
| **AGENTS.md** | A plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md. |
| **Skill** | A folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it. |
| **Subagent** | An agent started by another agent to do part of a task in its own clean context. |
| **Trace** | The record of every LLM call and tool call in a turn, to debug, measure and audit an agent. |

</div>
</div>

<style>
.vocab-two { display: grid; grid-template-columns: 1fr 1fr; gap: 1rem; align-items: start; }
.vocab-table td:first-child { width: 7rem; }
.vocab-table table { font-size: 0.6rem; }
.vocab-table td, .vocab-table th { padding-top: 0.22rem; padding-bottom: 0.22rem; }
</style>

<!--
Intermezzo at the end of the timeline: a recap of the terms from the last slides, in two groups, the model and the agent, before moving on to what agents are used for.
The model. Token: the unit the model reads and writes, about three quarters of an English word; context windows, usage and prices are counted in tokens. Context window: the maximum number of tokens a model can handle in one call, instructions, input and answer together. Frontier model: one of the most capable models of the moment, closed and only available through an API. Open weights model: the trained parameters are published, so it can be downloaded and run on own infrastructure. SLM: a small language model that runs on a laptop, phone or edge device.
The agent.
An agent is an LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done.
The harness is the code around the model: orchestration, tools and memory. Harness plus LLM is the agent.
A tool is a function the LLM can ask the harness to run: its eyes to read the world and its hands to change it.
MCP, the Model Context Protocol, is an open standard for offering tools: a vendor maintains one server that every agent can use.
Context engineering is curating what goes into the context window at every step: not too much, not too little.
AGENTS.md is a plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md.
A skill is a folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it (progressive disclosure).
A subagent is an agent started by another agent to do part of a task in its own clean context.
A trace is the record of every LLM call and tool call in a turn, used to debug, measure and audit an agent.
-->
