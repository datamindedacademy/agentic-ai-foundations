---
tag: From LLM to agent
outline: 35
timeline: agents
---


# Harnesses differ in how much of the stack they provide

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="mx mt-1">
<div class="mrow gh"><div></div><div class="g g2" style="grid-column: 2 / span 2">Core</div><div class="g g1" style="grid-column: 4 / span 2">Context management</div><div class="g g3" style="grid-column: 6 / span 3">Interfaces</div><div class="g g0" style="grid-column: 9">User</div></div>
<div class="mrow ch"><div></div><div>Agent loop</div><div>Custom agentic workflows</div><div>Instruction files</div><div>Skills</div><div>Generic tools</div><div>Plugins</div><div>MCP servers</div><div>User interface</div></div>
<div v-click="1" class="mrow cat"><div style="grid-column: 1 / span 9"><span class="kind k3">Framework and SDK</span></div></div>
<div v-click="1" class="mrow"><div class="nm"><img src="/img/logos/anthropic.svg" class="w-4 h-4" alt="Anthropic API SDK logo"><b>Anthropic API SDK</b></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell c"></div><div class="cell c"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="1" class="mrow"><div class="nm"><img src="/img/logos/pydanticai.svg" class="w-4 h-4" alt="Pydantic AI logo"><b>Pydantic AI</b></div><div class="cell p"></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="1" class="mrow"><div class="nm"><span class="i-ph-cube-bold" style="color: var(--dm-purple)"></span><b>Agno</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell u"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="1" class="mrow"><div class="nm"><img src="/img/logos/claude.svg" class="w-4 h-4" alt="Claude Agent SDK logo"><b>Claude Agent SDK</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell u"></div></div>
<div v-click="2" class="mrow cat"><div style="grid-column: 1 / span 9"><span class="kind k1">Ready-made</span></div></div>
<div v-click="2" class="mrow"><div class="nm"><img src="/img/logos/githubcopilot.svg" class="w-4 h-4" alt="GitHub Copilot logo"><b>GitHub Copilot</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell u"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="2" class="mrow"><div class="nm"><img src="/img/logos/claude.svg" class="w-4 h-4" alt="Claude logo"><b>Claude Code and Claude apps</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="2" class="mrow"><div class="nm"><img src="/img/logos/openclaw.svg" class="w-4 h-4" alt="OpenClaw logo"><b>OpenClaw</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="2" class="mrow"><div class="nm"><span class="i-ph-terminal-window-bold" style="color: var(--dm-purple)"></span><b>OpenCode</b></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="3" class="mrow cat"><div style="grid-column: 1 / span 9"><span class="kind k2">Low-code</span></div></div>
<div v-click="3" class="mrow"><div class="nm"><img src="/img/logos/copilot.svg" class="w-4 h-4" alt="Microsoft Copilot Studio logo"><b>Microsoft Copilot Studio</b></div><div class="cell p"></div><div class="cell p"></div><div class="cell c"></div><div class="cell u"></div><div class="cell p"></div><div class="cell u"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="3" class="mrow"><div class="nm"><img src="/img/logos/n8n.svg" class="w-4 h-4" alt="n8n logo"><b>n8n</b></div><div class="cell p"></div><div class="cell p"></div><div class="cell c"></div><div class="cell u"></div><div class="cell p"></div><div class="cell c"></div><div class="cell c"></div><div class="cell p"></div></div>
<div v-click="3" class="mrow"><div class="nm"><img src="/img/logo-databricks.svg" class="w-4 h-4" alt="Databricks logo"><b>Databricks Genie</b><span class="llmtag">incl. LLM</span></div><div class="cell p"></div><div class="cell u"></div><div class="cell c"></div><div class="cell u"></div><div class="cell p"></div><div class="cell u"></div><div class="cell u"></div><div class="cell p"></div></div>
<div class="legend"><span><i class="cell p"></i> out of the box</span><span><i class="cell c"></i> configurable: settings, files, forms</span><span><i class="cell u"></i> custom: you build it in code</span></div>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<style>
.mrow { display: grid; grid-template-columns: 11rem repeat(8, 1fr); gap: 0.18rem; align-items: center; margin-top: 0.14rem; }
.mrow .nm { display: flex; align-items: center; gap: 0.4rem; font-size: 0.62rem; white-space: nowrap; }
.mrow .cell { height: 0.95rem; border-radius: 4px; }
.llmtag { margin-left: 0.2rem; padding: 0 0.3rem; border-radius: 999px; background: #e5e6ff; color: var(--dm-navy); font-size: 0.48rem; font-weight: 700; }
.mrow .llm { text-align: center; font-size: 0.55rem; color: var(--dm-muted); white-space: nowrap; }
.cell.p { background: var(--dm-purple); }
.cell.c { background: var(--dm-lavender); }
.cell.u { background: #f5f4fe; }
.mrow.gh .g { text-align: center; font-size: 0.62rem; font-weight: 700; padding-top: 0.15rem; border-top: 2.5px solid var(--dm-muted); color: var(--dm-muted); }
.mrow.gh .g1 { border-top-color: var(--dm-purple); color: var(--dm-purple); }
.mrow.gh .g2 { border-top-color: var(--dm-navy); color: var(--dm-navy); }
.mrow.gh .g3 { border-top-color: var(--dm-deep-purple); color: var(--dm-deep-purple); }
.mrow.ch div { text-align: center; font-size: 0.54rem; font-weight: 700; line-height: 1.15; }
.mrow.ax { margin-top: 0.1rem; }
.axl { display: flex; align-items: center; gap: 0.4rem; font-size: 0.5rem; color: var(--dm-muted); }
.axl .line { flex: 1; border-top: 1.5px solid var(--dm-muted); position: relative; }
.axl .line::after { content: ''; position: absolute; right: -1px; top: -4px; border-left: 6px solid var(--dm-muted); border-top: 3.5px solid transparent; border-bottom: 3.5px solid transparent; }
.mrow.cat { margin-top: 0.4rem; }
.kind { display: inline-block; padding: 0.02rem 0.5rem; border-radius: 999px; font-size: 0.58rem; font-weight: 700; white-space: nowrap; }
.kind.k1 { background: var(--dm-purple); color: #fff; }
.kind.k2 { background: #e5e6ff; color: var(--dm-navy); }
.kind.k3 { background: var(--dm-navy); color: #fff; }
.legend { display: flex; gap: 1.2rem; margin-top: 0.5rem; font-size: 0.55rem; color: var(--dm-muted); }
.legend span { display: flex; align-items: center; gap: 0.3rem; }
.legend .cell { width: 1.1rem; height: 0.7rem; display: inline-block; }
</style>

<!--
Every agent product is a harness around a model, but they do not all cover the same parts. This map shows eight capabilities in four groups. The model itself is not on the map: the LLM is never part of the harness.
Core: the agent loop (call the model, run tools, repeat) and custom agentic workflows (fixed steps, subagents, hooks around the loop). This is the engine.
Context management: how the agent takes in the content it needs. Instruction files are the simple system for that: a file such as AGENTS.md or CLAUDE.md that is always loaded into the context. Skills do the same on demand, in layers (progressive disclosure).
Interfaces: how the agent reaches the world and gets extended. Generic tools such as bash, file access and web search. MCP servers that offer the tools of other systems. Plugins that bundle skills, MCP servers, hooks and subagents into one installable package.
User: the user interface, the way people reach the agent: a terminal, a code editor, a chat app, a visual canvas. Ready-made and low-code products bring one out of the box; with a framework or SDK you build it yourself.
Why no column for custom tools: none of the products has that concept. Own tools come in through an MCP server, a skill with a script or a plugin. Only in a framework do you write a tool as a function in code.
Three levels per capability. Out of the box: it is there and works as is. Configurable: you set it up with settings, files or forms, without writing code. Custom: you build it yourself in code.
Frameworks and SDKs give you the most control and ask for the most code. The Anthropic API SDK is the lowest level: calling the model and defining tools; you write the loop, with the tool runner helper as a shortcut. The Claude Agent SDK has the loop and the generic tools of Claude Code out of the box and lets you configure instruction files, MCP servers, skills, plugins and workflows. Pydantic AI and Agno give you the loop, tool definitions, memory and tracing; the rest is code.
Ready-made harnesses, such as Claude Code, GitHub Copilot, OpenClaw and OpenCode, have the loop and the generic tools out of the box. You configure instruction files, skills, MCP servers, plugins (where the product has them) and workflows with subagents and hooks. You cannot change the loop.
Low-code tools, Microsoft Copilot Studio, n8n and Databricks Genie, have the loop and the tools out of the box. Copilot Studio and n8n add a visual canvas and a workflow engine with an agent step inside. Databricks Genie is a ready-made agent for questions on your data: you configure its instructions, example queries and the tables it may use. It also comes with its own LLM, hosted by Databricks, so there is no model to choose or connect (the tag "incl. LLM"). The model stays outside the harness: Genie only bundles the two. Skills and plugins are not their vocabulary.
The more is out of the box, the faster you start and the less you can change. The more is custom, the more control you have and the more you maintain. Pick the level that fits the own stack and the people who will maintain it. The landscape changes every few months.
VERIFY: which level each product offers per capability (the cells are a first draft; especially plugins and skills for GitHub Copilot, OpenCode, n8n and the frameworks, and everything for Databricks Genie), and the descriptions and licences of each harness.
-->
