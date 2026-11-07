---
tag: From LLM to agent
outline: 25
timeline: tools
---


# Accessing the outside world

<div class="cb mt-1">
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>What was net revenue per region last quarter, compared to target?</div></div></div><div class="dir">→</div><div class="code"><div class="ln c">POST /v1/chat/completions</div><div class="ln ">{ "model": "gpt-4.1-mini",</div><div class="ln new">  "tools": [{ "type": "function", "function": { "name": "run_sql", "description": "Run a SQL query on the sales data", "parameters": {…} } }],</div><div class="ln ">  "messages": [</div><div class="ln ">    { "role": "system", "content": "You answer questions about sales data." },</div><div class="ln new">    { "role": "user", "content": "What was net revenue per region last quarter, compared to target?" } ] }</div></div></div>
<div v-click class="row"><div><div class="bub step"><span class="i-ph-gear-six-bold ico"></span><div><div class="who">LLM, not shown to Sofie</div>Asks to run the tool run_sql with a query.</div></div></div><div class="dir">←</div><div class="code"><div class="ln c">Response</div><div class="ln new">{ "role": "assistant", "tool_calls": [{ "id": "call_1", "function": { "name": "run_sql",</div><div class="ln new">    "arguments": { "query": "SELECT region, SUM(revenue), MAX(target) FROM sales WHERE quarter = '2026-Q3' GROUP BY region" } } }] }</div><div class="ln ">"finish_reason": "tool_calls"</div></div></div>
<div v-click class="row"><div><div class="bub step"><span class="i-ph-database-bold ico"></span><div><div class="who">Harness, not shown to Sofie</div>Runs the query and sends back the result.<table class="mini"><tr><td>Benelux</td><td>4.2</td><td>4.1</td></tr><tr><td>France</td><td>2.4</td><td>2.7</td></tr></table></div></div></div><div class="dir">→</div><div class="code"><div class="ln c">POST /v1/chat/completions</div><div class="ln ">{ "model": "gpt-4.1-mini",</div><div class="ln old">  "tools": [ run_sql ],</div><div class="ln ">  "messages": [</div><div class="ln old">    { "role": "system", "content": "You answer questions about sales data." },</div><div class="ln old">    { "role": "user", "content": "What was net revenue per region last quarter, compared to target?" },</div><div class="ln old">    { "role": "assistant", "tool_calls": [ call_1: run_sql(query) ] },</div><div class="ln new">    { "role": "tool", "tool_call_id": "call_1", "content": "region,revenue,target\nBenelux,4.2,4.1\nFrance,2.4,2.7" } ] }</div></div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>Q3 net revenue: Benelux €4.2M (102% of target), France €2.4M (89%).</div></div></div><div class="dir">←</div><div class="code"><div class="ln c">Response</div><div class="ln new">{ "role": "assistant", "content": "Q3 net revenue: Benelux €4.2M (102% of target), France €2.4M (89%)." }</div><div class="ln ">"finish_reason": "stop"</div></div></div>
</div>

<style>
.cb { display: flex; flex-direction: column; gap: 0.5rem; }
.cb .row { display: grid; grid-template-columns: 14rem 1.6rem 1fr; gap: 0.7rem; align-items: center; }
.cb .dir { text-align: center; color: var(--dm-muted); font-weight: 700; }
.cb .bub { display: flex; gap: 0.4rem; align-items: flex-start; font-size: 0.56rem; line-height: 1.3; padding: 0.3rem 0.5rem; border-radius: 10px; }
.cb .bub img { width: 1.2rem; height: 1.2rem; border-radius: 999px; flex-shrink: 0; }
.cb .bub .who { font-size: 0.47rem; color: var(--dm-muted); }
.cb .bub.user { background: var(--dm-purple); color: #fff; }
.cb .bub.user .who { color: #e5e6ff; }
.cb .bub.bot { background: var(--dm-card); border: 1px solid var(--dm-card-border); }
.cb .bub.step { background: #fff; border: 1px dashed var(--dm-card-border); }
.cb .bub .ico { font-size: 1.1rem; color: var(--dm-purple); flex-shrink: 0; }
.cb .mini { margin-top: 0.2rem; font-size: 0.48rem; border-collapse: collapse; }
.cb .mini td { padding: 0 0.4rem 0 0; border: none; background: none; }
.cb .code { font-family: monospace; font-size: 0.48rem; line-height: 1.42; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.28rem 0.55rem; white-space: pre-wrap; }
.cb .ln.c { color: var(--dm-muted); }
.cb .ln.old { color: #9a9ab0; }
.cb .ln.new { background: #e5e6ff; color: var(--dm-navy); font-weight: 700; border-radius: 3px; }
</style>

<!--
Back to Sofie's question from the talk to your data module: net revenue per region last quarter. A bare LLM cannot know this (see the chatbot slide). With a tool it can.
Step 1: the harness sends her question as before, plus a list of tools the model may use. Here one tool: run_sql, with a name, a description and a JSON schema of its parameters. The model only sees this description, never the database itself.
Step 2: the model does not answer. It returns a tool call: run the tool run_sql with this SQL query. The finish_reason tool_calls tells the harness that it has work to do. In the real API the arguments arrive as a JSON string.
Step 3: the harness, not the model, runs the query on the sales database and sends a new request: the full history, the tool call and a new message with role tool that holds the result.
Step 4: now the model has the numbers in its context and writes the answer for Sofie. Steps 2 and 3 stay invisible to her.
This is the key idea of tools: the model only decides which tool to call with which input. The harness executes it, and decides what is allowed: a read-only user, only certain tables, approval before anything is changed.
The numbers and the query are illustrative.
-->
