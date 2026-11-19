---
tag: Build our own
outline: 23
---

# The flow we're going to build

<svg viewBox="0 0 900 370" class="w-full" style="max-height: 22rem">
<defs>
<marker id="ah7" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #080635"/></marker>
<marker id="ah7c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #fc6b51"/></marker>
<marker id="ah7p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" style="fill: #543edc"/></marker>
</defs>
<!-- main row -->
<rect x="10" y="166" width="150" height="68" rx="34" style="fill: #080635"/>
<text x="85" y="196" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="85">You type</tspan><tspan x="85" dy="18">a message</tspan></text>
<path d="M160,200 L205,200" style="stroke: #080635; stroke-width: 1.8" marker-end="url(#ah7)"/>
<rect x="208" y="158" width="190" height="84" rx="12" style="fill: #fff; stroke: #080635; stroke-width: 1.5"/>
<text x="303" y="193" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Send the whole history</text>
<text x="303" y="215" text-anchor="middle" style="font-size: 15px; fill: #4a4868; font-family: DM Sans, sans-serif">+ system prompt + tools</text>
<path d="M398,200 L443,200" style="stroke: #080635; stroke-width: 1.8" marker-end="url(#ah7)"/>
<rect x="446" y="166" width="150" height="68" rx="12" style="fill: #fff; stroke: #543edc; stroke-width: 1.5"/>
<text x="521" y="205" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Model answers</text>
<path d="M596,200 L631,200" style="stroke: #080635; stroke-width: 1.8" marker-end="url(#ah7)"/>
<polygon points="634,200 714,136 794,200 714,264" style="fill: #080635"/>
<text x="714" y="196" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="714">Asks for</tspan><tspan x="714" dy="18">a tool?</tspan></text>
<!-- yes: the tool path -->
<path d="M714,136 L714,62 L652,62" style="fill: none; stroke: #fc6b51; stroke-width: 2" marker-end="url(#ah7c)"/>
<rect x="388" y="30" width="262" height="64" rx="12" style="fill: #fff; stroke: #fc6b51; stroke-width: 2"/>
<text x="519" y="57" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #080635; font-family: DM Sans, sans-serif">Run the tools</text>
<text x="519" y="78" text-anchor="middle" style="font-size: 15px; fill: #4a4868; font-family: DM Sans, sans-serif">add the results to the history</text>
<path d="M388,62 L303,62 L303,154" style="fill: none; stroke: #fc6b51; stroke-width: 2" marker-end="url(#ah7c)"/>
<text x="726" y="100" style="font-size: 15px; font-weight: 700; fill: #fc6b51; font-family: DM Sans, sans-serif">yes</text>
<text x="726" y="118" style="font-size: 15px; fill: #fc6b51; font-family: monospace">tool_use</text>
<!-- no: the answer -->
<path d="M714,264 L714,304" style="stroke: #543edc; stroke-width: 2" marker-end="url(#ah7p)"/>
<rect x="624" y="308" width="180" height="56" rx="28" style="fill: #543edc"/>
<text x="714" y="331" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #fff; font-family: DM Sans, sans-serif"><tspan x="714">Show the answer,</tspan><tspan x="714" dy="17">wait for you</tspan></text>
<text x="726" y="280" style="font-size: 15px; font-weight: 700; fill: #543edc; font-family: DM Sans, sans-serif">no</text>
<text x="752" y="280" style="font-size: 15px; fill: #543edc; font-family: monospace">end_turn</text>
</svg>

<p class="dm-muted" style="margin-top: -3.6rem; max-width: 33rem; font-size: 1rem">The orange path is the agent part: the model keeps asking for tools until it has an answer. Without tools, it's a plain chat loop.</p>

<!--
This is the whole agent. Walk it once with an example: "how many Python files are here?" → the model answers with a tool_use block (stop_reason = tool_use) → the harness runs ls → appends a tool_result → sends everything again → the model now answers with text (stop_reason = end_turn) → done. Step 1 builds the purple part (J5 v0), steps 2 to 4 add the orange part (v1 and v2).
-->
