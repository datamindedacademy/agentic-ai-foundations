---
tag: From LLM to agent
outline: 29
timeline: tools
---



# How to become agentic?

<div class="cb mt-1">
<div v-click class="row"><div><div class="bub user"><img src="/avatars/person-6.png" alt="Sofie"><div><div class="who">Sofie</div>Net revenue per region last quarter?</div></div></div><div class="dir">→</div><div>

```json {2-4,6}
{ "model": "gpt-4.1-mini",
  "tools": [{ "name": "run_sql",
    "description": "Run a read-only SQL query on the sales database and return the rows.",
    "parameters": { "query": "the SQL query to run" } }],
  "messages": [
    { "role": "user", "content": "Net revenue per region last quarter?" } ] }
```

</div></div>
<div v-click class="row"><div><div class="bub step"><span class="i-ph-gear-six-bold ico"></span><div><div class="who">LLM, not shown to Sofie</div>Asks to run run_sql</div></div></div><div class="dir">←</div><div>

```json {1-3}
{ "role": "assistant", "tool_calls": [{ "name": "run_sql",
    "arguments": { "query": "SELECT region, SUM(revenue) AS revenue, MAX(target) AS target
                             FROM sales WHERE quarter = '2026-Q3' GROUP BY region" } }],
  "finish_reason": "tool_calls" }
```

</div></div>
<div v-click class="row"><div><div class="bub step"><span class="i-ph-database-bold ico"></span><div><div class="who">Harness, not shown to Sofie</div>Runs the query</div></div></div><div class="dir">→</div><div>

```json {2-5}
{ "model": "gpt-4.1-mini", "tools": [ run_sql ], "messages": [
  { "role": "user", "content": "Net revenue per region last quarter?" },
  { "role": "assistant", "tool_calls": [{ "name": "run_sql", "arguments": { ... } }] },
  { "role": "tool",
    "content": "region,revenue,target\nBenelux,4.2,4.1\nFrance,2.4,2.7" } ] }
```

</div></div>
<div v-click class="row"><div><div class="bub bot"><img src="/avatars/bot.png" alt="Chatbot"><div><div class="who">Chatbot</div>Benelux €4.2M, France €2.4M.</div></div></div><div class="dir">←</div><div>

```json {1}
{ "role": "assistant", "content": "Q3 net revenue: Benelux €4.2M, France €2.4M.",
  "finish_reason": "stop" }
```

</div></div>
</div>

<style>
.cb { display: flex; flex-direction: column; gap: 0.35rem; }
.cb .row { display: grid; grid-template-columns: 11rem 1.4rem minmax(0, 1fr); gap: 0.5rem; align-items: center; }
.cb .dir { text-align: center; color: var(--dm-muted); font-weight: 700; }
.cb .bub { display: flex; gap: 0.4rem; align-items: flex-start; font-size: 0.7rem; line-height: 1.3; padding: 0.3rem 0.5rem; border-radius: 10px; }
.cb .bub img { width: 1.2rem; height: 1.2rem; border-radius: 999px; flex-shrink: 0; }
.cb .bub .who { font-size: 0.7rem; color: var(--dm-muted); }
.cb .bub.user { background: var(--dm-purple); color: #fff; }
.cb .bub.user .who { color: #e5e6ff; }
.cb .bub.bot { background: var(--dm-card); border: 1px solid var(--dm-card-border); }
.cb .bub.step { background: #fff; border: 1px dashed var(--dm-card-border); }
.cb .bub .ico { font-size: 1.1rem; color: var(--dm-purple); flex-shrink: 0; }
.cb .slidev-code-wrapper, .cb .slidev-code { margin: 0 !important; }
.cb .slidev-code { font-size: 0.7rem !important; line-height: 1.3 !important; padding: 0.3rem 0.6rem !important; }
</style>

<!--
Back to Sofie's question from the talk to your data module: net revenue per region last quarter. A bare LLM cannot know this (see the chatbot slide). With a tool it can.
Step 1: the harness sends her question as before (the system prompt is left out here to keep it short), plus a list of tools the model may use. Here one tool: run_sql, with a name, a description and a JSON schema of its parameters. The model only sees this description, never the database itself.
Step 2: the model does not answer. It returns a tool call: run the tool run_sql with this SQL query. The finish_reason tool_calls tells the harness that it has work to do. In the real API the arguments arrive as a JSON string.
Step 3: the harness, not the model, runs the query on the sales database and sends a new request. As on the chatbot slide, the context grows: Sofie's question, the tool call and a new message with role tool that holds the result. Every message is sent again.
Step 4: now the model has the numbers in its context and writes the answer for Sofie. Steps 2 and 3 stay invisible to her.
This is the key idea of tools: the model only decides which tool to call with which input. The harness executes it, and decides what is allowed: a read-only user, only certain tables, approval before anything is changed.
The numbers and the query are illustrative.
-->
