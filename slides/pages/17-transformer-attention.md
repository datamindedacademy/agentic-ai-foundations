---
tag: Timeline
outline: 17
timeline: transformer
source: '<a href="https://en.wikipedia.org/wiki/Attention_Is_All_You_Need">Attention Is All You Need</a> (Wikipedia). <a href="https://arxiv.org/abs/1706.03762">Vaswani et al. (2017)</a>'
---

# The transformer lets every word look at every other word

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div v-click="1">
<svg viewBox="0 0 1600 220" preserveAspectRatio="none" class="arcs">
<path d="M1450.0 220 Q800.0 -190 150.0 220" style="fill: none; stroke: var(--dm-purple); stroke-width: 6; opacity: 1; stroke-linecap: round"/>
<path d="M1450.0 220 Q950.0 -100.0 450.0 220" style="fill: none; stroke: var(--dm-purple); stroke-width: 2.5; opacity: 0.45; stroke-linecap: round"/>
<path d="M1450.0 220 Q1050.0 -36.0 650.0 220" style="fill: none; stroke: var(--dm-purple); stroke-width: 2.5; opacity: 0.45; stroke-linecap: round"/>
<path d="M1450.0 220 Q1300.0 124.0 1150.0 220" style="fill: none; stroke: var(--dm-purple); stroke-width: 2.5; opacity: 0.45; stroke-linecap: round"/>
<path d="M1450.0 220 Q1400.0 188.0 1350.0 220" style="fill: none; stroke: var(--dm-purple); stroke-width: 2.5; opacity: 0.45; stroke-linecap: round"/>
<path d="M1450.0 220 Q1500.0 188.0 1550.0 220" style="fill: none; stroke: var(--dm-purple); stroke-width: 2.5; opacity: 0.45; stroke-linecap: round"/>
</svg>
</div>
<div class="chips" style="margin-top: -0.1rem">
<span class="chip">The</span>
<span class="chip k">keys</span>
<span class="chip">that</span>
<span class="chip">the</span>
<span class="chip">man</span>
<span class="chip">who</span>
<span class="chip">visited</span>
<span class="chip">us</span>
<span class="chip">last</span>
<span class="chip">week</span>
<span class="chip">left</span>
<span class="chip">on</span>
<span class="chip">the</span>
<span class="chip">table</span>
<span class="chip a">are</span>
<span class="chip">gone</span>
</div>
<div v-click="1" class="cap">Every word looks at every other word directly</div>

<div v-click="2" class="grid gap-4 mt-3 items-stretch" style="grid-template-columns: 1fr 1fr 0.7fr">
<Card title="Remembers" icon="i-ph-brain-bold" class="!h-auto">

"are" connects straight to "keys", however far apart they are.
</Card>
<Card title="Fast" icon="i-ph-lightning-bold" class="!h-auto">

All words at once, trained in parallel on GPUs (3.5 days on 8 GPUs).
</Card>
<img src="/img/attention.png" class="w-full h-full object-contain rounded-lg bg-white" alt="All words feed one attention block where every word connects to every other word">
</div>

<style>
.chips { display: grid; grid-template-columns: repeat(16, 1fr); }
.chips .chip { margin: 0 2px; padding: 0.3rem 0; text-align: center; border-radius: 8px; background: #fff; border: 1px solid var(--dm-card-border); color: var(--dm-navy); font-size: 0.66rem; font-weight: 600; box-shadow: 0 2px 6px rgba(8, 6, 53, 0.05); }
.chips .chip.k, .chips .chip.a { background: var(--dm-purple); border-color: var(--dm-purple); color: #fff; }
.arcs path { vector-effect: non-scaling-stroke; }
.arcs { display: block; width: 100%; height: 6.4rem; margin-top: 0.3rem; overflow: visible; }
.cap { margin-top: 0.4rem; text-align: center; font-size: 0.75rem; font-weight: 700; color: var(--dm-purple); }
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
2017: eight researchers at Google publish "Attention Is All You Need" (12 June 2017). The transformer drops the recurrence completely.
Self-attention answers problem 1: every word looks at every other word directly, so "are" connects straight to "keys", however far apart they are. Positional encodings keep track of word order.
It also answers problem 2: all words are processed at the same time, so training runs in parallel on GPUs. The big model trained in about 3.5 days on 8 Nvidia P100 GPUs and beat the state of the art in English-German and English-French translation.
More GPUs and more data now simply give a better model. That is the door to scaling.
The "T" in GPT stands for transformer. Every major LLM today is built on it, and the paper has over 250,000 citations. The next slide opens the box of such an LLM.
Full architecture diagram: https://commons.wikimedia.org/wiki/File:The-Transformer-model-architecture.png (Yuening Jia, CC BY-SA 3.0), file kept as img/transformer-architecture.png.
-->
