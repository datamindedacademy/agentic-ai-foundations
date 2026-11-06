---
tag: From LLM to agent
outline: 33
timeline: tools
---


# Tool types

<div class="grid grid-cols-3 gap-4 mt-2">
<div class="pn" v-click="1">
<div class="hd"><span class="i-ph-toolbox-bold ico"></span> Built-in tools</div>
<div class="text-xs mb-2">Ready-made by the model provider or the harness. The model is trained to use them well.</div>
<div class="tl"><b>bash</b> <span class="dm-muted">run shell commands</span></div><div class="tl"><b>text editor</b> <span class="dm-muted">read and edit files</span></div><div class="tl"><b>web search</b> <span class="dm-muted">search with cited sources</span></div><div class="tl"><b>web fetch</b> <span class="dm-muted">read a web page or PDF</span></div><div class="tl"><b>code execution</b> <span class="dm-muted">run Python in a sandbox</span></div><div class="tl"><b>tool search</b> <span class="dm-muted">find the right tool among thousands</span></div><div class="tl"><b>memory</b> <span class="dm-muted">save notes across sessions</span></div><div class="tl"><b>computer use</b> <span class="dm-muted">click and type on a screen</span></div>
</div>
<div class="pn" v-click="2">
<div class="hd"><span class="i-ph-code-bold ico"></span> Custom tools</div>
<div class="text-xs mb-2">Own code, described with a name, a description and an input schema.</div>
<div class="code">@tool<br>def run_sql(query: str) -&gt; str:<br>&nbsp;&nbsp;&nbsp;&nbsp;"""Run a read-only SQL query on the<br>&nbsp;&nbsp;&nbsp;&nbsp;sales data and return the rows."""<br>&nbsp;&nbsp;&nbsp;&nbsp;return warehouse.execute(query)</div>
<div class="text-xs mt-2">The framework turns the function name, the docstring and the type hints into the tool description the model sees.</div>
</div>
<div class="pn" v-click="3">
<div class="hd"><img src="/img/logos/mcp.svg" class="w-4 h-4" alt="MCP logo"> Tools from MCP servers</div>
<div class="text-xs mb-2">Built and maintained by the company behind the target system. Connect once; the vendor keeps the tools up to date.</div>
<div><span class="chip"><img src="/img/logos/github.svg" alt="GitHub logo">GitHub</span><span class="chip"><img src="/img/logos/atlassian.svg" alt="Atlassian logo">Atlassian</span><span class="chip"><img src="/img/logos/notion.svg" alt="Notion logo">Notion</span><span class="chip"><img src="/img/logo-databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logo-snowflake.svg" alt="Snowflake logo">Snowflake</span></div>
<div class="text-xs mt-2 dm-muted">Only connect servers from parties that are trusted: their tools run with the user's access.</div>
</div>
</div>

<style>
.pn { padding: 0.55rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.68rem; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.35rem; font-size: 0.74rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.pn.navy { background: var(--dm-navy); color: #fff; border: none; font-weight: 700; }
.chip { display: inline-flex; align-items: center; gap: 0.25rem; padding: 0.08rem 0.45rem; margin: 0.12rem 0.2rem 0.12rem 0; border-radius: 999px; background: #fff; border: 1px solid var(--dm-card-border); font-size: 0.58rem; white-space: nowrap; }
.chip img { width: 0.85rem; height: 0.85rem; }
.code { font-family: monospace; font-size: 0.52rem; line-height: 1.45; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.55rem; white-space: pre; }
.tl { font-size: 0.6rem; padding: 0.12rem 0; border-bottom: 1px solid var(--dm-card-border); }
</style>

<!--
Built-in tools come with the model or the harness. Anthropic, for example, publishes bash, a text editor, web search, web fetch, code execution, tool search, a memory tool and computer use. Some run on Anthropic's servers (web search, web fetch, code execution, tool search): the result comes back in the same response. Others run in the application (bash, text editor, memory, computer use): Anthropic defines the schema and trains the model on it, the application executes the call.
Tool search matters once an agent has many tools: instead of putting thousands of tool descriptions in the context, the agent searches for the right one and loads only that.
Custom tools are own code: a Python function, an internal API. The tool definition is a name, a description and an input schema. Frameworks such as Pydantic AI generate that definition from the function: name, docstring and type hints. The description is what the model reads to decide when to call the tool, so it deserves the same care as a prompt.
Tools from MCP servers are built and maintained by the company behind the target system: GitHub, Atlassian, Notion, Databricks, Snowflake and hundreds more. Connect once, and the vendor keeps the tools in line with its own product. The next slide shows how MCP works.
MCP tools run with the access of the connected user. Anthropic's docs warn to connect only to servers that are trusted and to review their security practices first.
VERIFY: the list of companies with an official remote MCP server.
-->
