---
tag: From LLM to agent
outline: 41
timeline: agents
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---


# Vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -1.2rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="dm-compare vocab-table mt-4">

| Term | Definition |
|---|---|
| **Agent** | An LLM in a loop with tools that decides its own steps to reach a goal. |
| **Harness** | The code around the model: orchestration, tools and memory. Harness plus LLM is the agent. |
| **Tool** | A function the LLM can ask the harness to run: its eyes (read the world) and hands (change it). |
| **MCP** | Model Context Protocol: an open standard for offering tools, so a vendor maintains one server for every agent. |
| **Context engineering** | Curating what goes into the context window at every step: not too much, not too little. |
| **AGENTS.md** | A plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md. |
| **Skill** | A folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it. |
| **Subagent** | An agent started by another agent to do part of a task in its own clean context. |
| **Trace** | The record of every LLM call and tool call in a turn, to debug, measure and audit an agent. |

</div>

<style>
.vocab-table td:first-child { width: 13rem; white-space: nowrap; }
.vocab-table table { font-size: 0.72rem; }
.vocab-table td, .vocab-table th { padding-top: 0.28rem; padding-bottom: 0.28rem; }
</style>

<!--
A recap of the terms from the section on agents, before moving on to what agents are used for.
An agent is an LLM in a loop, with tools, that decides its own steps to reach a goal.
The harness is the code around the model: orchestration, tools and memory. Harness plus LLM is the agent.
A tool is a function the LLM can ask the harness to run: its eyes to read the world and its hands to change it.
MCP, the Model Context Protocol, is an open standard for offering tools: a vendor maintains one server that every agent can use.
Context engineering is curating what goes into the context window at every step: not too much, not too little.
AGENTS.md is a plain file with instructions that is always loaded into the context. Claude Code calls it CLAUDE.md.
A skill is a folder with a SKILL.md and linked files that the agent loads in layers, only when a task needs it (progressive disclosure).
A subagent is an agent started by another agent to do part of a task in its own clean context.
A trace is the record of every LLM call and tool call in a turn, used to debug, measure and audit an agent.
-->
