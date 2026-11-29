---
tag: Talk to your data
outline: 49
---


# Data platforms ship talk to your data out of the box

<div class="grid grid-cols-3 gap-5 mt-2">
<div v-click="1" class="pt">
<div class="ph"><img src="/img/logo-databricks.svg" class="h-6" alt="Databricks logo"><strong>Databricks</strong></div>
<img src="/img/databricks-one-genie.gif" class="shot object-top" alt="Genie in Databricks One">
<div class="tx">Metric Views and Genie spaces, in Databricks One</div>
</div>
<div v-click="2" class="pt">
<div class="ph"><img src="/img/logo-snowflake.svg" class="h-6" alt="Snowflake logo"><strong>Snowflake</strong></div>
<img src="/img/snowflake-cowork.png" class="shot object-left-top" alt="Snowflake CoWork">
<div class="tx">Semantic Views and Cortex Agents, in Snowflake Intelligence</div>
</div>
<div v-click="3" class="pt">
<div class="ph"><img src="/img/logo-microsoft.svg" class="h-6" alt="Microsoft Fabric logo"><strong>Microsoft Fabric</strong></div>
<img src="/img/fabric-data-agent.png" class="shot object-left-top" alt="Fabric data agent">
<div class="tx">Power BI semantic models and Fabric data agents</div>
</div>
</div>

<style>
.pt { display: flex; flex-direction: column; padding: 0.7rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; }
.pt .ph { display: flex; align-items: center; gap: 0.5rem; margin-bottom: 0.5rem; }
.pt .ph strong { color: var(--dm-navy); font-size: 1rem; }
.pt .shot { width: 100%; height: 12rem; object-fit: cover; border-radius: 8px; border: 1px solid var(--dm-card-border); background: #fff; }
.pt .tx { margin-top: 0.5rem; font-size: 0.85rem; line-height: 1.4; color: var(--dm-navy); }
</style>

<!--
You do not have to build talk to your data yourself: the big data platforms ship it ready-made. Under the hood it is text-to-SQL: the LLM gets tools, writes SQL, the platform runs it and the rows come back. There is one right answer, so the quality of the context matters: the schema, a semantic layer with metrics defined once, and verified queries.
Databricks has Metric Views and Genie spaces, packaged for business users in Databricks One. Snowflake has Semantic Views and Cortex Agents, packaged as Snowflake Intelligence. Fabric has Power BI semantic models and Fabric data agents.
All three follow the same pattern: a semantic model as the source of truth, an agent on top, and the platform's own access control, so users only see the data they are allowed to see. The Talk to your data module goes deep into this.
VERIFY: the Snowflake Intelligence product page now redirects to "Snowflake CoWork", the screenshot shows that name. VERIFY: the Microsoft Fabric tile.
-->
