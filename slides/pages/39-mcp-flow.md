---
tag: From LLM to agent
outline: 39
---


# MCP flow

<div class="mt-1">
<svg viewBox="0 0 900 530" class="w-full" style="max-height: 24rem">
<defs><marker id="ah37" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #080635"/></marker></defs>
<g v-click="11"><path d="M174,82 Q174,74 182,74 L317.0,74 Q325.0,74 325.0,68 Q325.0,74 333.0,74 L468,74 Q476,74 476,82" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="325.0" y="60" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Harness</text></g>
<g v-click="12"><path d="M174,44 Q174,36 182,36 L427.0,36 Q435.0,36 435.0,30 Q435.0,36 443.0,36 L688,36 Q696,36 696,44" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="435.0" y="22" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text></g>
<line x1="62" y1="126" x2="62" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="6" y="88" width="112" height="38" rx="8" style="fill: #080635"/>
<text x="62" y="112" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">User</text>
<line x1="230" y1="126" x2="230" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="174" y="88" width="112" height="38" rx="8" style="fill: #080635"/>
<text x="230" y="104" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="230" dy="0">Server</tspan><tspan x="230" dy="14">(MCP client)</tspan></text>
<line x1="420" y1="126" x2="420" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="364" y="88" width="112" height="38" rx="8" style="fill: #FF3621"/>
<text x="420" y="104" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="420" dy="0">Databricks</tspan><tspan x="420" dy="14">MCP server</tspan></text>
<line x1="640" y1="126" x2="640" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="584" y="88" width="112" height="38" rx="8" style="fill: #080635"/>
<text x="640" y="112" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">LLM</text>
<line x1="840" y1="126" x2="840" y2="524" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="784" y="88" width="112" height="38" rx="8" style="fill: #FF3621"/>
<text x="840" y="104" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="840" dy="0">Databricks</tspan><tspan x="840" dy="14">SQL warehouse</tspan></text>
<g v-click="1"><path d="M62,164 L230,164" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="146.0" y="149" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Question</text><text x="146.0" y="160" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">“How many orders yesterday?”</text></g>
<g v-click="2"><path d="M230,204 L640,204" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="189" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tools</text><text x="535" y="200" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">tool list from tools/list</text></g>
<g v-click="3"><path d="M640,244 L230,244" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="229" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: tool call</text><text x="535" y="240" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">execute_sql(“SELECT count(*) …”)</text></g>
<g v-click="4"><path d="M230,284 L420,284" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="325.0" y="269" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">tools/call</text><text x="325.0" y="280" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">execute_sql</text></g>
<g v-click="5"><path d="M420,324 L840,324" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="740" y="309" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Run the query</text><text x="740" y="320" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">SQL statements API</text></g>
<g v-click="6"><path d="M840,364 L420,364" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="740" y="349" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Rows</text><text x="740" y="360" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">1284</text></g>
<g v-click="7"><path d="M420,404 L230,404" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="325.0" y="389" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Result</text><text x="325.0" y="400" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">1284 orders</text></g>
<g v-click="8"><path d="M230,444 L640,444" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="438" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tool result</text></g>
<g v-click="9"><path d="M640,484 L230,484" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="535" y="469" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: text</text><text x="535" y="480" text-anchor="middle" style="font-size: 11px; fill: #4b4b6b; font-family: DM Sans, sans-serif">“We had 1,284 orders yesterday.”</text></g>
<g v-click="10"><path d="M230,522 L62,522" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah37)"/><text x="146.0" y="516" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Answer to the user</text></g>
</svg>
</div>

<!--
Same request and response pattern as the agent loop (slide 36), now with an MCP server in it. The tool names and results are illustrative. Note the two Databricks blocks: the Databricks MCP server is the interface for agents, the SQL warehouse behind it is the platform that runs the query.
Everything appears step by step. The user asks how many orders there were yesterday. The server (the harness part that talks to the LLM) sends the LLM a request with the context and the tools. These tools came from the MCP server: when the connection started, the MCP client asked tools/list and got a name, a description and an input schema for execute_sql, list_tables, ask_genie and more, the same tool definitions as on slide 35.
The LLM responds with a tool call, execute_sql. The model never talks to Databricks: the server sends tools/call to the MCP server, which runs the query on the SQL warehouse and returns the rows as the result. The server adds the result to the context and calls the LLM again. This time the LLM responds in text and the server answers the user. If the LLM asks for another tool, the loop repeats.
Then the groupings. The harness is the server together with the MCP server: the code around the model. The harness plus the LLM is the agent. The SQL warehouse sits outside: it is the system the agent works on.
The messages between the MCP client and the MCP server are JSON-RPC 2.0, over HTTP for a remote server like Databricks' or over standard input and output for a local one.
TODO: VERIFY the Databricks tool names against the Databricks MCP docs.
-->
