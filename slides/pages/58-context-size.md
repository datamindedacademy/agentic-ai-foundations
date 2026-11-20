---
tag: Context
source: 'Context sizes: <a href="https://whatllm.org">whatllm.org</a> (July 2026) · token rule of thumb: OpenAI · from the PGAI Technology Architect deck'
outline: 58
---

# Context window ≈ five Harry Potter books

<div class="hp mt-6">
<div class="lbl-hi">our "hi!": 16k tokens</div>
<div class="lbl-cut">cut-off: 1 million tokens</div>
<div class="bar">
<div class="bk" style="width: 6.81%">1</div>
<div class="bk" style="width: 7.5%">2</div>
<div class="bk" style="width: 9.5%">3</div>
<div class="bk" style="width: 16.88%">4</div>
<div class="bk" style="width: 22.75%">5</div>
<div class="bk out" style="width: 14.94%">6</div>
<div class="bk out" style="width: 17.56%">7</div>
</div>
<div class="hi"></div>
<div class="hi-line"></div>
<div class="cut"></div>
<div class="cap">Harry Potter books 1 → 7, width = number of tokens</div>
</div>

<div class="grid grid-cols-3 gap-4 mt-5">
<div class="mini"><span>1 token</span><b>≈ 4 characters ≈ ¾ word</b></div>
<div class="mini"><span>Frontier models, 2026</span><b>≈ 1M tokens ≈ 4 MB</b></div>
<div class="mini navy"><span>Claude Code's "hi!"</span><b>≈ 16k tokens, ⅙ of book 1</b></div>
</div>

<p class="mt-4">Books 1 to 5 fit, 6 and 7 don't. Smaller models often stop at 32k–128k: one book at most.</p>

<style>
.hp { position: relative; height: 7.2rem; }
.hp .bar { position: absolute; left: 0; right: 0; top: 1.6rem; height: 3.6rem; display: flex; }
.hp .bk { display: flex; align-items: center; justify-content: center; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 1.15rem; border-right: 2px solid #fff; }
.hp .bk.out { background: var(--dm-lavender); color: var(--dm-navy); }
.hp .hi { position: absolute; left: 0; top: 1.6rem; width: 1.06%; height: 3.6rem; background: #8fdb3d; }
.hp .hi-line { position: absolute; left: 0.6%; top: 0.5rem; width: 2px; height: 4.7rem; background: var(--dm-navy); }
.hp .lbl-hi { position: absolute; left: 1.6%; top: -0.3rem; font-size: 0.95rem; font-weight: 700; color: var(--dm-navy); }
.hp .cut { position: absolute; left: 66.4%; top: 0.5rem; width: 4px; height: 5.4rem; background: #fc6b51; }
.hp .lbl-cut { position: absolute; left: 67.6%; top: -0.3rem; font-size: 0.95rem; font-weight: 700; color: #fc6b51; }
.hp .cap { position: absolute; left: 0; top: 5.5rem; font-size: 0.9rem; color: var(--dm-muted); }
.mini { padding: 0.5rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; }
.mini span { display: block; font-size: 0.85rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--dm-purple); }
.mini b { font-size: 1.05rem; }
.mini.navy { background: var(--dm-navy); border-color: var(--dm-navy); }
.mini.navy span { color: var(--dm-lavender); }
.mini.navy b { color: #fff; }
</style>

<!--
Segment widths are proportional to tokens (words × 1.33): book 1 ≈ 102k, 2 ≈ 113k, 3 ≈ 143k, 4 ≈ 254k, 5 ≈ 342k → books 1–5 ≈ 954k tokens, just under 1M; book 6 crosses the line. The green sliver at the far left of book 1 is our captured "hi!" request, drawn to the same scale. Claude Code's "hi!" is ≈ 16k tokens, a sixth of book 1, before you've said anything. On a small model with a 32k–128k window, that's a big part of the space. 1M tokens ≈ 4 MB of plain text. Frontier models (Anthropic, Google, OpenAI) are around 1M tokens; smaller models usually 32k–200k.
-->
