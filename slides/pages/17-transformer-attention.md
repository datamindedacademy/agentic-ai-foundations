---
tag: Timeline
outline: 17
timeline: transformer
source: '<a href="https://en.wikipedia.org/wiki/Attention_Is_All_You_Need">Attention Is All You Need</a> (Wikipedia). <a href="https://arxiv.org/abs/1706.03762">Vaswani et al. (2017)</a>'
---

# The transformer lets every word look at every other word

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="lstm-row">
<div class="lc out" style="grid-column:1;grid-row:1"><span>cat</span></div>
<div class="lc arr" style="grid-column:1;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc arr" style="grid-column:1;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:1;grid-row:5"><span>The</span></div>
<div class="lc out" style="grid-column:3;grid-row:1"><span>sat</span></div>
<div class="lc arr" style="grid-column:3;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc arr" style="grid-column:3;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:3;grid-row:5"><span>cat</span></div>
<div class="lc out" style="grid-column:5;grid-row:1"><span>on</span></div>
<div class="lc arr" style="grid-column:5;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc arr" style="grid-column:5;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:5;grid-row:5"><span>sat</span></div>
<div class="lc out" style="grid-column:7;grid-row:1"><span>the</span></div>
<div class="lc arr" style="grid-column:7;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc arr" style="grid-column:7;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:7;grid-row:5"><span>on</span></div>
<div class="lc out" style="grid-column:9;grid-row:1"><span>sofa</span></div>
<div class="lc arr" style="grid-column:9;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc arr" style="grid-column:9;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:9;grid-row:5"><span>the</span></div>
<div class="lc out" style="grid-column:11;grid-row:1"><span>.</span></div>
<div class="lc arr" style="grid-column:11;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc arr" style="grid-column:11;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:11;grid-row:5"><span>sofa</span></div>
<div class="lc tblock" style="grid-column: 1 / 12; grid-row: 3"><span class="i-ph-brain-bold"></span></div>
<svg v-click="1" viewBox="0 0 43 4" class="arcs17" style="grid-column: 1 / 12; grid-row: 6"><path d="M40.5 0 Q25.3 5.56 10.1 0" style="fill:none;stroke:#543EDC;stroke-width:0.3;opacity:1.0;stroke-linecap:round"/><path d="M40.5 0 Q29.1 4.42 17.7 0" style="fill:none;stroke:#543EDC;stroke-width:0.12;opacity:0.5;stroke-linecap:round"/><path d="M40.5 0 Q21.5 6.70 2.5 0" style="fill:none;stroke:#543EDC;stroke-width:0.07;opacity:0.35;stroke-linecap:round"/><path d="M40.5 0 Q32.9 3.28 25.299999999999997 0" style="fill:none;stroke:#543EDC;stroke-width:0.07;opacity:0.35;stroke-linecap:round"/><path d="M40.5 0 Q36.7 2.14 32.9 0" style="fill:none;stroke:#543EDC;stroke-width:0.07;opacity:0.35;stroke-linecap:round"/></svg>
<div v-click="1" class="lc blbl" style="grid-column: 1 / 12; grid-row: 7"><span class="dm-purple-t">Every word looks at every other word directly: "sofa" pays most attention to "cat"</span></div>
</div>

<div v-click="2" class="grid gap-3 mt-5" style="grid-template-columns: 1fr 1fr">
<div class="prob"><span class="n i-ph-brain-bold"></span><span><b>It remembers.</b> "sofa" connects straight to "cat", however far apart they are.</span></div>
<div class="prob"><span class="n i-ph-lightning-bold"></span><span><b>It is fast.</b> All words at once, trained in parallel on GPUs (3.5 days on 8 GPUs).</span></div>
</div>


<style>
.prob { display: flex; gap: 0.6rem; align-items: center; padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.68rem; color: var(--dm-navy); }
.prob .n { flex: none; display: inline-flex; width: 1.4rem; height: 1.4rem; align-items: center; justify-content: center; border-radius: 999px; background: var(--dm-purple); color: #fff; font-size: 0.8rem; }
.lc.tblock { height: 2.8rem; border: 2px solid var(--dm-purple); border-radius: 12px; background: #f4f3ff; }
.lc.tblock [class^="i-ph"] { font-size: 1.7rem; color: var(--dm-purple); }
.arcs17 { width: 43rem; height: 4rem; margin-top: 0.1rem; overflow: visible; }
.dm-purple-t { color: var(--dm-purple); font-weight: 700; font-size: 0.75rem; }
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<style>
.lstm-row { display: grid; grid-template-columns: 5rem 2.6rem 5rem 2.6rem 5rem 2.6rem 5rem 2.6rem 5rem 2.6rem 5rem; justify-content: center; margin-top: 1.6rem; }
.lc { display: flex; align-items: center; justify-content: center; }
.lc.arr { height: 1.1rem; }
.lc.inp span, .lc.out span { padding: 0.2rem 0; width: 3.4rem; text-align: center; border-radius: 8px; font-size: 0.72rem; font-weight: 600; }
.lc.inp span { background: #fff; border: 1px solid var(--dm-card-border); color: var(--dm-navy); }
.lc.out span { background: var(--dm-purple); border: 1px solid var(--dm-purple); color: #fff; }
.lc.blbl { margin-top: 0.4rem; }
</style>

<!--
2017: eight researchers at Google publish "Attention Is All You Need" (12 June 2017). The transformer drops the recurrence completely.
Self-attention answers problem 1: every word looks at every other word directly, so "sofa" connects straight to "cat", however far apart they are. In the diagram the arcs show the attention of the last word: "sofa" pays most attention to "cat", a little to "sat" and hardly any to the rest. Positional encodings keep track of word order.
It also answers problem 2: all words are processed at the same time, so training runs in parallel on GPUs. The big model trained in about 3.5 days on 8 Nvidia P100 GPUs and beat the state of the art in English-German and English-French translation.
More GPUs and more data now simply give a better model. That is the door to scaling.
The "T" in GPT stands for transformer. Every major LLM today is built on it, and the paper has over 250,000 citations. The next slide opens the box of such an LLM.
Full architecture diagram: https://commons.wikimedia.org/wiki/File:The-Transformer-model-architecture.png (Yuening Jia, CC BY-SA 3.0), file kept as img/transformer-architecture.png.
-->
