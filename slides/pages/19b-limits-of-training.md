---
tag: The LLM
outline: 20
timeline: gpt3
---

# A trained LLM has three limits

<div class="lim20 mt-2">
<div v-click="1" class="lc">
<div class="hd"><span class="i-ph-gauge-bold ic"></span> Limited attention</div>
<div class="vis"><img src="/img/attention-llm.png" alt="LLM context degradation: performance drops as context length grows"></div>
</div>
<div v-click="2" class="lc">
<div class="hd"><span class="i-ph-snowflake-bold ic"></span> Frozen</div>
<div class="vis">
<svg viewBox="0 0 260 130" class="w-full" style="max-height: 9rem">
  <rect x="10" y="50" width="160" height="30" rx="6" style="fill: #543EDC"/>
  <text x="90" y="70" text-anchor="middle" style="fill: #fff; font-size: 12px; font-weight: 700">training data</text>
  <rect x="170" y="50" width="80" height="30" rx="6" style="fill: #fff; stroke: #cacdf9; stroke-width: 1.5; stroke-dasharray: 4 3"/>
  <text x="210" y="70" text-anchor="middle" style="fill: #6b6b85; font-size: 22px; font-weight: 700">?</text>
  <line x1="170" y1="30" x2="170" y2="100" style="stroke: #080635; stroke-width: 2"/>
  <text x="170" y="22" text-anchor="middle" style="fill: #080635; font-size: 12px; font-weight: 700">cut-off</text>
  <text x="170" y="118" text-anchor="middle" style="fill: #6b6b85; font-size: 11px">the model stops learning here</text>
  <text x="246" y="40" text-anchor="end" style="fill: #6b6b85; font-size: 11px">today</text>
</svg>
</div>
</div>
<div v-click="3" class="lc">
<div class="hd"><span class="i-ph-buildings-bold ic"></span> Only generic data</div>
<div class="vis col">
<div class="src ok"><span class="i-ph-globe-bold"></span><span>Public internet, books, code</span><span class="i-ph-check-circle-bold mk"></span></div>
<div class="src no"><span class="i-ph-lock-key-bold"></span><span>Your sales, contracts, tickets</span><span class="i-ph-x-circle-bold mk"></span></div>
</div>
</div>
</div>

<style>
.lim20 { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1rem; }
.lim20 .lc { display: flex; flex-direction: column; padding: 0.7rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; }
.lim20 .hd { display: flex; align-items: center; gap: 0.45rem; font-weight: 700; font-size: 1rem; color: var(--dm-navy); }
.lim20 .ic { font-size: 1.4rem; color: var(--dm-purple); flex: none; }
.lim20 .vis { height: 10rem; margin: 0.5rem 0; display: flex; align-items: center; justify-content: center; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; overflow: hidden; }
.lim20 .vis img { max-height: 100%; max-width: 100%; object-fit: contain; }
.lim20 .vis.col { flex-direction: column; gap: 0.7rem; padding: 0 0.8rem; }
.lim20 .src { display: flex; align-items: center; gap: 0.5rem; width: 100%; padding: 0.5rem 0.7rem; border-radius: 8px; font-size: 0.85rem; font-weight: 700; color: var(--dm-navy); }
.lim20 .src [class^="i-ph"] { font-size: 1.4rem; flex: none; }
.lim20 .src .mk { margin-left: auto; }
.lim20 .src.ok { background: #f4f3ff; border: 1px solid var(--dm-purple); }
.lim20 .src.ok [class^="i-ph"] { color: var(--dm-purple); }
.lim20 .src.ok .mk { color: #157f3c; }
.lim20 .src.no { background: #fff; border: 1.5px dashed #cacdf9; color: var(--dm-muted); }
.lim20 .src.no [class^="i-ph"] { color: var(--dm-muted); }
.lim20 .src.no .mk { color: #b42318; }
.lim20 .tx { font-size: 0.85rem; line-height: 1.4; color: var(--dm-navy); }
</style>

<!--
Training gives us a capable assistant, but the result has three limits that matter as soon as we use it at work.
Limited attention: the model reads its whole input at once, but the longer that input, the worse its answers, even when the right information is in there. In this study performance drops by 13.9% to 85% as the context grows, and the best range sits well below the maximum window (Du et al.). More is not always better.
Frozen: the model only knows its training data, up to a cut-off date. After training the weights no longer change. Anything that happened after the cut-off, or changed since, does not exist for the model.
Only generic data: it learned from the public internet, books and code. It never saw your sales figures, contracts or tickets, so it cannot answer questions about them, and may make up a plausible answer instead.
Why not just retrain? Remember the previous slide: pre-training takes thousands of GPUs, weeks and millions of dollars. You cannot do that for every new fact or every company. The fix has to come from the context: what we send the model with each question. That is the thread through the rest of this session: tools, retrieval and context engineering.
VERIFY: Du et al., arXiv:2510.05381, source of the chart.
-->
