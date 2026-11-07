---
tag: Timeline
outline: 30
timeline: mcp
source: '<a href="https://modelcontextprotocol.io/docs/getting-started/intro">What is the Model Context Protocol?</a>, <a href="https://modelcontextprotocol.io/docs/learn/architecture">Architecture overview</a>, <a href="https://docs.databricks.com/aws/en/generative-ai/mcp/">Databricks: MCP</a>'
---

# MCP lets a vendor build the interface once for every agent

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid grid-cols-2 gap-4 mt-2">
<div v-click="1" class="pn">
<div class="cap">Without MCP: agents × systems</div>
<svg viewBox="0 0 170 98" style="height: 8.6rem; margin: 0 auto; display: block"><rect x="4" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><path d="M48,19 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,19 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,19 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,49 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,19" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,49" style="fill: none; stroke: #b0adc9; stroke-width: 1"/><path d="M48,79 L122,79" style="fill: none; stroke: #b0adc9; stroke-width: 1"/></svg>
</div>
<div v-click="2" class="pn">
<div class="cap">With MCP: agents + systems</div>
<svg viewBox="0 0 170 98" style="height: 8.6rem; margin: 0 auto; display: block"><rect x="4" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="8" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="22" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="38" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="52" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><rect x="4" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="26" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text><rect x="122" y="68" width="44" height="22" rx="5" style="fill: #fff; stroke: #080635; stroke-width: 1.4"/><text x="144" y="82" text-anchor="middle" style="font-size: 8px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">System</text><path d="M48,19 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,19" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M48,49 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,49" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M48,79 L68,52" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><path d="M102,52 L122,79" style="fill: none; stroke: #543EDC; stroke-width: 1.4"/><rect x="68" y="30" width="34" height="44" rx="6" style="fill: #543EDC"/><text x="85" y="56" text-anchor="middle" style="font-size: 9px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">MCP</text></svg>
</div>
</div>
<div v-click="3" class="mt-3">
<div class="vend">Vendors build the server once</div>
<div class="flex justify-center gap-3 mt-2"><span class="chip"><img src="/img/logos/github.svg" alt="GitHub logo">GitHub</span><span class="chip"><img src="/img/logos/atlassian.svg" alt="Atlassian logo">Atlassian</span><span class="chip"><img src="/img/logos/notion.svg" alt="Notion logo">Notion</span><span class="chip"><img src="/img/logos/databricks.svg" alt="Databricks logo">Databricks</span><span class="chip"><img src="/img/logos/snowflake.svg" alt="Snowflake logo">Snowflake</span></div>
</div>
<div v-click="4" class="foot dm-muted">Connect only trusted servers: their tools run with the user's access.</div>

<style>
.pn { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; }
.cap { font-size: 0.78rem; font-weight: 700; color: var(--dm-purple); margin-bottom: 0.3rem; text-align: center; }
.vend { text-align: center; font-weight: 700; font-size: 0.9rem; color: var(--dm-navy); }
.chip { display: inline-flex; align-items: center; gap: 0.4rem; padding: 0.3rem 0.8rem; border-radius: 999px; background: #fff; border: 1px solid var(--dm-card-border); font-weight: 700; font-size: 0.72rem; color: var(--dm-navy); }
.chip img { width: 1.1rem; height: 1.1rem; }
.foot { text-align: center; font-size: 0.72rem; margin-top: 0.9rem; }
.tbc { position: absolute; top: -0.3rem; right: 0; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
The problem: every system has its own interface, with REST endpoints, SDKs, authentication and pagination, and it changes with every release. Without a standard every agent builds and maintains an integration with every system: agents times systems.
The vendor knows the system best. Ideally the vendor builds the interface once and keeps it in line with its own product.
The Model Context Protocol (MCP) is the open standard for that. Anthropic introduced it in November 2024; Claude, ChatGPT, VS Code, Cursor and many others support it. Each system builds one server, each agent one client: agents plus systems instead of agents times systems.
Example: GitHub, Atlassian, Notion, Databricks and Snowflake run MCP servers for their own platforms. When Databricks changes its platform, Databricks updates the server and every agent benefits. The agent only sees tools with a name, a description and an input schema, as on the tools slides.
Caveat: every connected tool costs tokens in the context, and MCP tools run with the access of the connected user. Connect few, trusted servers.
VERIFY: the list of companies with an official remote MCP server.
-->
