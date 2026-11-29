---
tag: Timeline
outline: 18
timeline: boom
---

# RNNs read word by word, so they forget and train slowly

<div class="lstm-row">
<div class="lc out" style="grid-column:1;grid-row:1"><span>cat</span></div>
<div class="lc arr" style="grid-column:1;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc cell" style="grid-column:1;grid-row:3"><span class="i-ph-brain-bold"></span><span class="mt">RNN</span></div>
<div class="lc arr" style="grid-column:1;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:1;grid-row:5"><span>The</span></div>
<div class="lc mm" style="grid-column:2;grid-row:3"><svg viewBox="0 0 40 16" style="width: 2rem; height: 0.9rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg></div>
<div class="lc out" style="grid-column:3;grid-row:1"><span>sat</span></div>
<div class="lc arr" style="grid-column:3;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc cell" style="grid-column:3;grid-row:3"><span class="i-ph-brain-bold"></span><span class="mt">RNN</span></div>
<div class="lc arr" style="grid-column:3;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:3;grid-row:5"><span>cat</span></div>
<div class="lc mm" style="grid-column:4;grid-row:3"><svg viewBox="0 0 40 16" style="width: 2rem; height: 0.9rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg></div>
<div v-click="1" class="lc bcell" style="grid-column:3;grid-row:6"><div class="bar" style="height: 2.6rem"></div></div>
<div class="lc out" style="grid-column:5;grid-row:1"><span>on</span></div>
<div class="lc arr" style="grid-column:5;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc cell" style="grid-column:5;grid-row:3"><span class="i-ph-brain-bold"></span><span class="mt">RNN</span></div>
<div class="lc arr" style="grid-column:5;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:5;grid-row:5"><span>sat</span></div>
<div class="lc mm" style="grid-column:6;grid-row:3"><svg viewBox="0 0 40 16" style="width: 2rem; height: 0.9rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg></div>
<div v-click="1" class="lc bcell" style="grid-column:5;grid-row:6"><div class="bar" style="height: 2.0rem"></div></div>
<div class="lc out" style="grid-column:7;grid-row:1"><span>the</span></div>
<div class="lc arr" style="grid-column:7;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc cell" style="grid-column:7;grid-row:3"><span class="i-ph-brain-bold"></span><span class="mt">RNN</span></div>
<div class="lc arr" style="grid-column:7;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:7;grid-row:5"><span>on</span></div>
<div class="lc mm" style="grid-column:8;grid-row:3"><svg viewBox="0 0 40 16" style="width: 2rem; height: 0.9rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg></div>
<div v-click="1" class="lc bcell" style="grid-column:7;grid-row:6"><div class="bar" style="height: 1.45rem"></div></div>
<div class="lc out" style="grid-column:9;grid-row:1"><span>sofa</span></div>
<div class="lc arr" style="grid-column:9;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc cell" style="grid-column:9;grid-row:3"><span class="i-ph-brain-bold"></span><span class="mt">RNN</span></div>
<div class="lc arr" style="grid-column:9;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:9;grid-row:5"><span>the</span></div>
<div class="lc mm" style="grid-column:10;grid-row:3"><svg viewBox="0 0 40 16" style="width: 2rem; height: 0.9rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg></div>
<div v-click="1" class="lc bcell" style="grid-column:9;grid-row:6"><div class="bar" style="height: 0.95rem"></div></div>
<div class="lc out" style="grid-column:11;grid-row:1"><span>.</span></div>
<div class="lc arr" style="grid-column:11;grid-row:2"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc cell" style="grid-column:11;grid-row:3"><span class="i-ph-brain-bold"></span><span class="mt">RNN</span></div>
<div class="lc arr" style="grid-column:11;grid-row:4"><svg viewBox="0 0 20 24" style="width: 0.8rem; height: 1rem"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="10" y1="22" x2="10" y2="4"/><path d="M4 10 L10 3 L16 10"/></g></svg></div>
<div class="lc inp" style="grid-column:11;grid-row:5"><span>sofa</span></div>
<div v-click="1" class="lc bcell" style="grid-column:11;grid-row:6"><div class="bar" style="height: 0.55rem"></div></div>
<div v-click="1" class="lc blbl" style="grid-column: 1 / 12; grid-row: 7"><span class="dm-muted">how much of "cat" is still remembered when the network reaches each word</span></div>
</div>

<div v-click="2" class="grid gap-3 mt-7" style="grid-template-columns: 1fr 1fr">
<div class="prob"><span class="n">1</span><span><b>It forgets.</b> The memory fades with every step, so "cat" is almost gone at the end.</span></div>
<div class="prob"><span class="n">2</span><span><b>It is slow.</b> 6 words, 6 steps one after the other. GPUs sit idle.</span></div>
</div>


<style>
.lstm-row { display: grid; grid-template-columns: 5rem 2.6rem 5rem 2.6rem 5rem 2.6rem 5rem 2.6rem 5rem 2.6rem 5rem; justify-content: center; margin-top: 1.6rem; }
.lc { display: flex; align-items: center; justify-content: center; }
.lc.arr { height: 1.1rem; }
.lc.cell { height: 2.8rem; border: 2px solid var(--dm-purple); border-radius: 12px; background: #f4f3ff; }
.lc.cell [class^="i-ph"] { font-size: 1.5rem; color: var(--dm-purple); }
.lc.cell { gap: 0.3rem; }
.lc.cell .mt { line-height: 1; position: relative; top: -0.45rem; font-size: 0.85rem; font-weight: 700; color: var(--dm-purple); }
.lc.inp span, .lc.out span { padding: 0.2rem 0; width: 3.4rem; text-align: center; border-radius: 8px; font-size: 0.72rem; font-weight: 600; }
.lc.inp span { background: #fff; border: 1px solid var(--dm-card-border); color: var(--dm-navy); }
.lc.out span { background: var(--dm-purple); border: 1px solid var(--dm-purple); color: #fff; }
.lc.bcell { height: 2.8rem; align-items: end; margin-top: 1.6rem; }
.lc.bcell .bar { width: 2.4rem; border-radius: 4px 4px 0 0; background: var(--dm-purple); }
.lc.blbl { margin-top: 0.5rem; font-size: 0.7rem; }
.prob { display: flex; gap: 0.6rem; align-items: center; padding: 0.5rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; color: var(--dm-navy); }
.prob .n { flex: none; display: inline-flex; width: 1.4rem; height: 1.4rem; align-items: center; justify-content: center; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 0.75rem; }
</style>

<!--
Text is a sequence: the meaning of a word depends on words around it, sometimes far away. Take "The cat sat on the sofa". To know who sat on the sofa, the model must still know "cat", four words earlier. In real texts the distance is often much larger.
The previous slide showed how text becomes numbers: every word, or piece of a word, is an embedding vector. The question now is how a network reads a whole sequence of them.
Before 2017 the standard tool is the recurrent neural network (RNN), usually in its improved form, the LSTM (long short-term memory, 1997). The LSTM is an RNN cell with gates: the forget gate decides what to drop from the memory, the input gate what new information to store, and the output gate what to pass on (see Christopher Olah, Understanding LSTMs, colah.github.io). The diagram at the top is the high-level view: LSTM cells in a row, each reading one word, passing its memory to the next cell and predicting the next word (The, then cat, then sat, then on, then the, then sofa). The gates make the memory last longer, but the network still reads one word at a time. It reads like we read aloud: one word at a time. At each step it takes the next word plus a memory of everything so far, updates the memory and passes it on.
Problem 1, it forgets. The bars show how much of the word "cat" is still in the memory at each later word: full when the network reads "cat", a bit less after every word, almost nothing at "sofa". The memory is one fixed-size list of numbers that is overwritten at every step, and even the gates of an LSTM only slow that down. The longer the sentence, the worse it gets.
Problem 2, it is slow. Step 5 needs the memory of step 4, so the steps cannot run at the same time. This sentence is 6 steps one after the other, a real text thousands, and GPUs, built to do thousands of things at once, sit idle.
2014: Bahdanau and colleagues add attention: when producing a word, the model looks back at all input words and weighs them. It helps with forgetting, but the network still reads word by word.
References: Mikolov et al. (2013) (https://aclanthology.org/N13-1090.pdf). Bahdanau, Cho, Bengio (2014) (https://arxiv.org/abs/1409.0473). LSTM idea after Christopher Olah (http://colah.github.io/posts/2015-08-Understanding-LSTMs/)
-->
