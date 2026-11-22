---
tag: Extras
source: 'lab/extras/E02-own-data-tool/'
outline: 90
review: keep
---

# E02 · Your own tool for your own data

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/extras/E02-own-data-tool</code></div>

<div class="lab-grid">
<div>
<div class="lab-goal"><span>Goal</span>Let J5 answer questions over your own data.</div>
<ol class="lab-steps">
<li>Make a small DuckDB file: one table, a few rows.</li>
<li>Add a read-only <code>query_sql(sql)</code> tool: SELECT only, at most 50 rows.</li>
<li>Name the tables in its description.</li>
<li>Ask questions and read the SQL the model writes.</li>
</ol>
</div>
<div class="lab-side">
<div class="callout"><div class="lbl">Done when</div>J5 answers from your data.</div>
<div class="lab-proxy"><div class="lbl"><span class="i-ph-eye-bold"></span> In the proxy</div>The SQL in the <code>tool_use</code> input.</div>
</div>
</div>

<!--
Medium. A read-only query_sql tool over a small DuckDB file. read_only=True is the real guard; the SELECT check is just a friendly error. Name the tables in the description, or the model will guess. duckdb is not in J5's environment: uv add --project agent duckdb, and keep that change local.
-->
