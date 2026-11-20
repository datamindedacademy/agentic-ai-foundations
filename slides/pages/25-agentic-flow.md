---
tag: From LLM to agent
outline: 25
timeline: tools
---


# Agentic flow

<div class="mt-1">
<svg viewBox="0 0 960 490" class="w-full" style="max-height: 22rem">
<defs><marker id="ah34" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #080635"/></marker></defs>
<g v-click="10"><path d="M198,82 Q198,74 206,74 L332.0,74 Q340.0,74 340.0,68 Q340.0,74 348.0,74 L474,74 Q482,74 482,82" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="340.0" y="60" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Harness</text></g>
<g v-click="11"><path d="M198,44 Q198,36 206,36 L497.0,36 Q505.0,36 505.0,30 Q505.0,36 513.0,36 L804,36 Q812,36 812,44" style="fill: none; stroke: #080635; stroke-width: 2"/><text x="505.0" y="22" text-anchor="middle" style="font-size: 13px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Agent</text></g>
<line x1="70" y1="116" x2="70" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="18" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="70" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">User</text>
<line x1="250" y1="116" x2="250" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="198" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="250" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">Server</text>
<line x1="430" y1="116" x2="430" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="378" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="430" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">Tool</text>
<line x1="760" y1="116" x2="760" y2="472" style="stroke: #b9b5d9; stroke-width: 1.4; stroke-dasharray: 4 4"/>
<rect x="708" y="88" width="104" height="28" rx="8" style="fill: #080635"/>
<text x="760" y="106" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif">LLM</text>
<g v-click="1"><path d="M70,148 L250,148" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="160.0" y="132" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Question</text><text x="160.0" y="144" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">“How many orders did we have yesterday?”</text></g>
<g v-click="2"><path d="M250,208 L760,208" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="192" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tools</text><text x="595" y="204" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">messages + tool list (run_sql)</text></g>
<g v-click="3"><path d="M760,254 L250,254" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="238" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: tool call</text><text x="595" y="250" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">run_sql(“SELECT count(*) FROM orders …”)</text></g>
<g v-click="4"><path d="M250,296 L430,296" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="340" y="280" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Run the tool</text><text x="340" y="292" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">execute the query</text></g>
<g v-click="5"><path d="M430,336 L250,336" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="340" y="320" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Result</text><text x="340" y="332" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">1284</text></g>
<g v-click="6"><path d="M250,370 L760,370" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="364" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Request: context + tool result</text></g>
<g v-click="7"><path d="M760,412 L250,412" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="595" y="396" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Response: text</text><text x="595" y="408" text-anchor="middle" style="font-size: 10px; font-weight: 400; fill: #4b4b6b; font-family: DM Sans, sans-serif">“We had 1,284 orders yesterday.”</text></g>
<g v-click="8"><path d="M250,458 L70,458" style="fill: none; stroke: #080635; stroke-width: 1.6" marker-end="url(#ah34)"/><text x="160.0" y="452" text-anchor="middle" style="font-size: 10.5px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Answer to the user</text></g>
<g v-click="9"><path d="M830,196 Q838,196 838,204 L838,301.0 Q838,309.0 846,309.0 Q838,309.0 838,317.0 L838,414 Q838,422 830,422" style="fill: none; stroke: #543EDC; stroke-width: 2"/><text x="854" y="307.0" text-anchor="start" style="font-size: 13px; font-weight: 700; fill: #543EDC; font-family: DM Sans, sans-serif"><tspan x="854" dy="0">Agent</tspan><tspan x="854" dy="15">loop</tspan></text></g>
</svg>
</div>

<!--
Everything from the previous slides comes together in one sequence of requests and responses, shown with an example.
The user asks: "How many orders did we have yesterday?" The server sends the LLM a request with the context and the list of tools (harness and agent).
The LLM responds with a tool call, run_sql, instead of an answer. The server runs the query, gets 1284 and adds the result to the context.
The harness sends a second request with the whole context, including the result. This time the LLM responds in text and the harness passes the answer to the user. The loop repeats until the LLM answers in text; coding agents easily run dozens of passes in one turn.
Every pass is a full LLM call with the whole context, so cost and time grow with every tool call. That is why harnesses limit the number of steps, summarise long contexts and ask for approval before risky tools. Around this loop sits the session: context is loaded from and stored in memory (see the components slide).
-->
