---
tag: Talk to your data
outline: 42
---


# Tables need text-to-SQL, documents need RAG

<div class="grid grid-cols-2 gap-4 mt-1">
<div v-click class="pn2">
<div class="hd"><span class="i-ph-table-bold ico"></span> Structured data: text-to-SQL</div>
<svg viewBox="0 0 440 182" class="w-full" style="max-height:8.6rem"><defs><marker id="m080635" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#080635"/></marker></defs><rect x="4" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="38.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Question</text><path d="M72,78 L184,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="186" y="62" width="68" height="32" rx="7" style="fill:#080635;stroke:#080635;stroke-width:1.6"/><text x="220.0" y="76.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">LLM</text><text x="220.0" y="86.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">writes SQL</text><path d="M254,78 L365,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="367" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="401.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Answer</text><path d="M220,94 L220,126" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)" marker-start="url(#m080635)"/><text x="228" y="114" text-anchor="start" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">tool calls: SQL and rows</text><rect x="170" y="126" width="100" height="28" rx="7" style="fill:#fff;stroke:#080635;stroke-width:1.6"/><text x="220.0" y="143.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Data warehouse</text></svg>
</div>
<div v-click class="pn2">
<div class="hd"><span class="i-ph-files-bold ico"></span> Unstructured data: RAG</div>
<svg viewBox="0 0 440 182" class="w-full" style="max-height:8.6rem"><defs><marker id="m080635" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#080635"/></marker></defs><path d="M38,60 L38,40 L280,40 L280,60" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="159" y="37" text-anchor="middle" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">question</text><rect x="4" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="38.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Question</text><path d="M72,78 L123,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="125" y="62" width="68" height="32" rx="7" style="fill:#efeaff;stroke:#543EDC;stroke-width:1.6"/><text x="159.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Retriever</text><path d="M193,78 L244,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="218" y="72" text-anchor="middle" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">passages</text><rect x="246" y="62" width="68" height="32" rx="7" style="fill:#080635;stroke:#080635;stroke-width:1.6"/><text x="280.0" y="76.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">LLM</text><text x="280.0" y="86.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#fff;font-family:DM Sans,sans-serif">answers</text><path d="M314,78 L365,78" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><rect x="367" y="62" width="68" height="32" rx="7" style="fill:#e5e6ff;stroke:#543EDC;stroke-width:1.6"/><text x="401.0" y="81.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Answer</text><path d="M159,126 L159,96" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="165" y="114" text-anchor="start" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">vectors</text><rect x="125" y="126" width="68" height="28" rx="7" style="fill:#efeaff;stroke:#543EDC;stroke-width:1.6"/><text x="159.0" y="138.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Embedding</text><text x="159.0" y="148.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">model</text><rect x="4" y="126" width="68" height="28" rx="7" style="fill:#efeaff;stroke:#543EDC;stroke-width:1.6"/><text x="38.0" y="143.2" text-anchor="middle" style="font-size:9px;font-weight:700;fill:#080635;font-family:DM Sans,sans-serif">Documents</text><path d="M72,140 L123,140" style="fill:none;stroke:#080635;stroke-width:1.5" marker-end="url(#m080635)"/><text x="205" y="143" text-anchor="start" style="font-size:7.5px;fill:#4b4b6b;font-family:DM Sans,sans-serif">indexing, in advance</text></svg>
</div>
</div>

<div v-click class="cap3">Data platforms ship this out of the box</div>
<div v-click class="grid grid-cols-3 gap-4">
<div class="pt">
<div class="flex items-center gap-2 mb-1"><img src="/img/logo-databricks.svg" class="h-5" alt="Databricks logo"><strong>Databricks</strong></div>
<img src="/img/databricks-one-genie.gif" class="w-full h-[5.5rem] object-cover object-top rounded-lg border" style="border-color: var(--dm-card-border)" alt="Genie in Databricks One">
<div class="mt-1">Metric Views and Genie spaces, in Databricks One</div>
</div>
<div class="pt">
<div class="flex items-center gap-2 mb-1"><img src="/img/logo-snowflake.svg" class="h-5" alt="Snowflake logo"><strong>Snowflake</strong></div>
<img src="/img/snowflake-cowork.png" class="w-full h-[5.5rem] object-cover object-left-top rounded-lg border" style="border-color: var(--dm-card-border)" alt="Snowflake CoWork">
<div class="mt-1">Semantic Views and Cortex Agents, in Snowflake Intelligence</div>
</div>
<div class="pt">
<div class="flex items-center gap-2 mb-1"><img src="/img/logo-microsoft.svg" class="h-5" alt="Microsoft Fabric logo"><strong>Microsoft Fabric</strong></div>
<img src="/img/fabric-data-agent.png" class="w-full h-[5.5rem] object-cover object-left-top rounded-lg border" style="border-color: var(--dm-card-border)" alt="Fabric data agent">
<div class="mt-1">Power BI semantic models and Fabric data agents</div>
</div>
</div>

<style>
.pn2 { padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; }
.pn2 .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.2rem; font-size: 0.72rem; }
.pn2 .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.pn2 .cp { font-size: 0.6rem; line-height: 1.35; color: var(--dm-muted); margin-top: 0.15rem; }
.cap3 { font-size: 0.62rem; font-weight: 700; color: var(--dm-muted); margin: 0.5rem 0 0.25rem; text-transform: uppercase; letter-spacing: 0.05em; }
.pt { font-size: 0.58rem; line-height: 1.35; color: var(--dm-muted); }
.pt strong { color: var(--dm-navy); font-size: 0.7rem; }
</style>

<!--
Two kinds of data need two different approaches. Tables are structured: the LLM does not get the data, it gets tools. It writes SQL, the data warehouse runs it, and the rows come back, in as many rounds of tool calls as it needs. Then the LLM gives the answer. There is one right answer, so the quality of the context matters: the schema, a semantic layer with metrics defined once, and verified queries. The Talk to your data module goes deep into this.
Documents are unstructured: PDFs, wiki pages, tickets, emails. Here we use retrieval augmented generation. A retriever finds the passages that match the question, and the LLM answers from those passages. In parallel, and in advance, an embedding model turns the documents into vectors that the retriever searches. The core idea is easy, but making a useful implementation is hard: how we split documents into chunks, which embeddings we use, how we rank and how we check the answer. The RAG diagram follows the one in the PXL deck, slide 17.
The big data platforms ship the text-to-SQL part ready-made: a semantic model plus a chat agent plus the platform's access control. Databricks has Metric Views and Genie spaces, packaged for business users in Databricks One. Snowflake has Semantic Views and Cortex Agents, packaged as Snowflake Intelligence. Fabric has Power BI semantic models and Fabric data agents. All three follow the same pattern: a semantic model as the source of truth, an agent on top.
VERIFY: the Snowflake Intelligence product page now redirects to "Snowflake CoWork", the screenshot shows that name. VERIFY: the Microsoft Fabric tile.
-->
