---
tag: Intermezzo
outline: 39
timeline: agents
---


# Intermezzo

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -0.2rem; right: 0" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="dm-compare vocab-table mt-4">

| Term | Meaning |
|---|---|
| **Token** | A piece of text the model reads and writes, about three quarters of an English word. Usage and prices are counted in tokens. |
| **Context window** | The maximum number of tokens a model can handle in one call: instructions, input and answer together. |
| **Open weights model** | A model whose trained parameters are published, so it can be downloaded and run on own infrastructure. |
| **Agent** | An LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done. |
| **Harness** | The code around the model: orchestration, tools and memory. Harness plus LLM is the agent. |
| **Tool** | A function the LLM can ask the harness to run: its eyes (get information) and hands (make changes). |
| **MCP** | Model Context Protocol: an open standard for offering tools, so a vendor maintains one server for every agent. |
| **Context engineering** | Curating what goes into the context window at every step: not too much, not too little. |
| **AGENTS.md** | A plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md. |
| **Skill** | A folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it. |
| **Subagent** | An agent started by another agent to do part of a task in its own clean context. |

</div>

<!--
Intermezzo at the end of the timeline: a recap of the terms from the last slides in one list, first the model, then the agent, before moving on to what agents are used for.
The model. Token: the unit the model reads and writes, about three quarters of an English word; context windows, usage and prices are counted in tokens. Context window: the maximum number of tokens a model can handle in one call, instructions, input and answer together. Open weights model: the trained parameters are published, so it can be downloaded and run on own infrastructure.
The agent.
An agent is an LLM that keeps calling tools in a loop, deciding the next step itself, until it decides the job is done.
The harness is the code around the model: orchestration, tools and memory. Harness plus LLM is the agent.
A tool is a function the LLM can ask the harness to run: its eyes to get information and its hands to make changes.
MCP, the Model Context Protocol, is an open standard for offering tools: a vendor maintains one server that every agent can use.
Context engineering is curating what goes into the context window at every step: not too much, not too little.
AGENTS.md is a plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md.
A skill is a folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it (progressive disclosure).
A subagent is an agent started by another agent to do part of a task in its own clean context.
References: Icon: Flaticon (https://www.flaticon.com/free-icon/8086346)
-->
