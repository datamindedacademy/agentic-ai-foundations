---
tag: Extras
source: 'lab/extras/E02-own-data-tool/'
outline: 96
---

# E02 · Your own tool for your own data

<div class="lab-meta"><span class="lvl medium">Medium</span><code>lab/extras/E02-own-data-tool</code></div>

<div class="ex grid" style="grid-template-columns: minmax(0, 1fr) auto; gap: 1.6rem; align-items: center">
<div>
<p class="what">You give J5 a tool that answers questions from your own database.</p>
<ol class="lab-steps">
<li>Make a small DuckDB file: one table, a few rows</li>
<li>Add a read-only <code>query_sql</code> tool, with the tables in its description</li>
<li>Ask questions and read the SQL it writes</li>
</ol>
<div class="callout mt-3"><div class="lbl">Done when</div>J5 answers from your data.</div>
</div>
<HarnessSchema :hl="['tools']" harness-label="J5" :agent-frame="false" orchestration="A while loop" memory="A list you resend" entry="Terminal" proxy="Proxy" tools="+ query_sql" llm="Any model" />
</div>

<style>
.ex .hs { zoom: 0.78; }
.ex .what { font-size: 1.3rem; font-weight: 700; line-height: 1.3; color: var(--dm-navy); margin: 0 0 0.6rem !important; }
</style>

<!--
Medium. A read-only query_sql tool over a small DuckDB file. read_only=True is the real guard; the SELECT check is just a friendly error. Name the tables in the description, or the model will guess. duckdb is not in J5's environment: uv add --project agent duckdb, and keep that change local.
-->
