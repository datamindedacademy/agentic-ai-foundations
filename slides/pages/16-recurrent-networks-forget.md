---
tag: Timeline
outline: 16
timeline: boom
source: '<a href="https://aclanthology.org/N13-1090.pdf">Mikolov et al. (2013)</a>. <a href="https://arxiv.org/abs/1409.0473">Bahdanau, Cho, Bengio (2014)</a>. RNN schema after <a href="https://www.researchgate.net/figure/Architecture-of-the-RNN-based-text-classification-models_fig1_359067185">ResearchGate</a>'
---

# RNNs read word by word, so they forget and train slowly

<div class="chips mt-3">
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

<div v-click="1">
<div class="walk"><div class="line"></div><span class="tip i-ph-caret-right-bold"></span><span class="lbl">reads one word at a time</span></div>
<div class="mem">
<div class="cell"><div class="bar" style="height: 1.43rem"></div></div>
<div class="cell"><div class="bar" style="height: 2.60rem"></div></div>
<div class="cell"><div class="bar" style="height: 2.29rem"></div></div>
<div class="cell"><div class="bar" style="height: 1.98rem"></div></div>
<div class="cell"><div class="bar" style="height: 1.72rem"></div></div>
<div class="cell"><div class="bar" style="height: 1.48rem"></div></div>
<div class="cell"><div class="bar" style="height: 1.25rem"></div></div>
<div class="cell"><div class="bar" style="height: 1.04rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.86rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.70rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.55rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.42rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.31rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.23rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.16rem"></div></div>
<div class="cell"><div class="bar" style="height: 0.13rem"></div></div>
</div>
<div class="memrow"><span class="dm-muted">memory of each word</span><span class="q">is or are?</span></div>
</div>

<div v-click="2" class="grid gap-4 mt-3 items-stretch" style="grid-template-columns: 1fr 1fr 0.7fr">
<Card number="1" title="It forgets" class="!h-auto">

One memory, overwritten at every step. By the end, the keys are gone.
</Card>
<Card number="2" title="It is slow" class="!h-auto">

16 words, 16 steps one after the other. GPUs sit idle.
</Card>
<img src="/img/rnn.png" class="w-full h-full object-contain rounded-lg bg-white" alt="Each word feeds an RNN cell, the cells pass memory to the right, the last cell feeds the output">
</div>

<style>
.chips { display: grid; grid-template-columns: repeat(16, 1fr); }
.chips .chip { margin: 0 2px; padding: 0.3rem 0; text-align: center; border-radius: 8px; background: #fff; border: 1px solid var(--dm-card-border); color: var(--dm-navy); font-size: 0.66rem; font-weight: 600; box-shadow: 0 2px 6px rgba(8, 6, 53, 0.05); }
.chips .chip.k, .chips .chip.a { background: var(--dm-purple); border-color: var(--dm-purple); color: #fff; }
.walk { position: relative; height: 1.5rem; margin-top: 0.5rem; }
.walk .line { position: absolute; left: 3%; right: 3%; top: 0.7rem; height: 3px; background: var(--dm-purple); border-radius: 2px; }
.walk .tip { position: absolute; right: 1.5%; top: 0.1rem; font-size: 1.3rem; color: var(--dm-purple); }
.walk .lbl { position: absolute; left: 3%; top: -0.35rem; font-size: 0.62rem; color: var(--dm-purple); font-weight: 700; background: #fff; padding-right: 0.4rem; }
.mem { display: grid; grid-template-columns: repeat(16, 1fr); align-items: end; height: 2.7rem; margin-top: 0.2rem; }
.mem .cell { display: flex; justify-content: center; align-items: end; height: 100%; }
.mem .bar { width: 55%; border-radius: 4px 4px 0 0; background: var(--dm-purple); }
.memrow { position: relative; display: flex; justify-content: space-between; align-items: center; margin-top: 0.25rem; font-size: 0.62rem; }
.memrow .q { position: absolute; right: 0; padding: 0.1rem 0.6rem; border-radius: 999px; background: var(--dm-navy); color: #fff; font-weight: 700; }
</style>

<!--
Text is a sequence: the meaning of a word depends on words around it, sometimes far away. Take "The keys that the man who visited us last week left on the kitchen table are gone." To pick "are" over "is", the model must still know "keys", ten words earlier.
The previous slide showed how text becomes numbers: every word, or piece of a word, is an embedding vector. The question now is how a network reads a whole sequence of them.
Before 2017 the standard tool is the recurrent neural network (RNN). It reads like we read aloud: one word at a time. At each step it takes the next word plus a memory of everything so far, updates the memory and passes it on.
Problem 1, it forgets. The memory is one fixed-size list of numbers that is overwritten at every step. Every new word pushes out a bit of the old ones, so by the time the network reaches "are", "keys" is faint. The longer the sentence, the worse it gets.
Problem 2, it is slow. Step 5 needs the memory of step 4, so the steps cannot run at the same time. A 16-word sentence is 16 steps one after the other, and GPUs, built to do thousands of things at once, sit idle.
2014: Bahdanau and colleagues add attention: when producing a word, the model looks back at all input words and weighs them. It helps with forgetting, but the network still reads word by word.
-->
