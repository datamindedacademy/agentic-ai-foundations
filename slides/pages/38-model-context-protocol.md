---
tag: From LLM to agent
outline: 38
---


# Model context protocol

<div class="flex flex-col gap-2 mt-1">
<div v-click="1" class="pn">
<div class="hd"><span class="i-ph-plugs-bold ico"></span> The problem: every system has its own interface, and it keeps changing</div>
<div class="grid items-center gap-4" style="grid-template-columns: 1.3fr 1fr 1fr">
<div>REST endpoints, SDKs, authentication, pagination: complex, and they change with every release. Without a standard, every agent builds and maintains an integration with every system. Ideally the vendor, who knows the system best, maintains it once.</div>
<div><div class="cap">Without MCP: agents × systems</div><svg viewBox="0 0 170 104" style="height: 5.6rem; margin: 0 auto"><rect x="4" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><path d="M48,19 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,19 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,19 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/></svg></div>
<div><div class="cap">With MCP: agents + systems</div><svg viewBox="0 0 170 104" style="height: 5.6rem; margin: 0 auto"><rect x="4" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="68" y="30" width="34" height="44" rx="6" style="fill: #543EDC"/><text x="85" y="56" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">MCP</text><path d="M48,19 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,19" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M48,49 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,49" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M48,79 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,79" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/></svg></div>
</div>
</div>
<div class="grid grid-cols-3 gap-2">
<div v-click="2" class="pn">
<div class="hd"><img src="/img/logos/mcp.svg" class="w-4 h-4" alt="MCP logo"> An MCP server offers three primitives</div>
<div class="prim"><span class="i-ph-wrench-bold ico"></span><div><b>Tools</b>: actions the model can call. <span class="dm-muted">Model-controlled</span></div></div>
<div class="prim"><span class="i-ph-file-text-bold ico"></span><div><b>Resources</b>: data to read, such as a file or a schema. <span class="dm-muted">Application-controlled</span></div></div>
<div class="prim"><span class="i-ph-chat-text-bold ico"></span><div><b>Prompts</b>: reusable templates the user starts. <span class="dm-muted">User-controlled</span></div></div>
<div class="mt-1">In practice tools are by far the most used.</div>
</div>
<div v-click="3" class="pn">
<div class="hd"><img src="/img/logo-databricks.svg" class="w-4 h-4" alt="Databricks logo"> Example: the Databricks MCP server</div>
<div class="text-xs mb-1">Run by Databricks, remote over HTTP, OAuth login.</div>
<div class="tl"><b>Tools</b> <span class="dm-muted">execute_sql, list_tables, ask_genie</span></div>
<div class="tl"><b>Resources</b> <span class="dm-muted">table schemas and metadata</span></div>
<div class="tl"><b>Prompts</b> <span class="dm-muted">templates such as analyse this table</span></div>
<div class="text-xs mt-1">Databricks keeps the server in line with its own platform. The agent only connects.</div>
</div>
<div v-click="4" class="pn">
<div class="hd"><span class="i-ph-terminal-window-bold ico"></span> Alternative: bash tool + CLI + skill</div>
<div class="text-xs mb-1">The agent already has bash. Databricks already ships a CLI. A skill tells the agent how to use it.</div>
<div class="code">databricks tables list main sales<br>databricks api post /api/2.0/sql/statements \<br>&nbsp;&nbsp;--json '{"statement": "SELECT ..."}'</div>
<div class="text-xs mt-1"><b>+</b> no server, nothing in the context until needed. <b>-</b> needs a shell and the CLI, runs with the user's shell rights, text output instead of typed results.</div>
</div>
</div>
</div>

<style>
.pn { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.66rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.35rem; font-size: 0.74rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.cap { font-size: 0.55rem; font-weight: 700; color: var(--dm-purple); margin-bottom: 0.1rem; text-align: center; }
.prim { display: flex; gap: 0.4rem; align-items: flex-start; margin: 0.3rem 0; }
.prim .ico { color: var(--dm-purple); font-size: 1rem; flex: none; margin-top: 0.1rem; }
.code { font-family: monospace; font-size: 0.52rem; line-height: 1.45; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.55rem; white-space: pre; }
.tl { font-size: 0.6rem; padding: 0.15rem 0; border-bottom: 1px solid var(--dm-card-border); }
</style>

<!--
The problem MCP solves. Every system has its own interface: REST endpoints, SDKs, authentication, pagination. They are complex and they change. Without a standard, every agent has to build and maintain an integration with every system: agents times systems. The better place to maintain an integration is the vendor, who knows the system and ships the changes. MCP, the Model Context Protocol, is the open standard for that. Anthropic introduced it in November 2024; Claude, ChatGPT, VS Code, Cursor and many others support it. Each system builds one server, each agent one client: agents plus systems.
Three primitives. Tools are actions the model can call (run a query). Resources are data the application can read and add to the context (a table schema). Prompts are reusable templates that the user starts (analyse this table). Who decides differs: the model picks tools, the application picks resources, the user picks prompts. In practice tools are by far the most used.
Example: the Databricks MCP server, run by Databricks itself. Remote over HTTP with OAuth login. It offers tools such as execute_sql, list_tables and ask_genie, resources for table metadata and prompts. When Databricks changes its platform, Databricks updates the server and every agent benefits. The next slide shows the requests and responses.
Alternative: not every integration needs an MCP server. An agent with a bash tool can run the Databricks CLI, and a skill (next slide) explains when and how. Pro: no server to run, nothing in the context until the skill is loaded, the CLI is maintained by the vendor too. Con: it needs a shell and the CLI on the machine, the commands run with the user's shell rights, and the output is text, not typed results. MCP gives typed tools, works where there is no shell (a chat app) and can be hosted by the vendor.
Caveat for both: more tools in the context cost tokens, and tools run with the user's access. Connect few, trusted servers.
TODO: the storyline is a first draft. VERIFY: the Databricks tool, resource and prompt names (illustrative) and the CLI commands against the Databricks docs. The Anthropic Academy lesson needs a login and was not used as source text.
-->
