---
tag: History
outline: 12
source: '<a href="https://en.wikipedia.org/wiki/Attention_Is_All_You_Need">Attention Is All You Need</a> (Wikipedia). <a href="https://arxiv.org/abs/1706.03762">Vaswani et al. (2017)</a>. RNN schema after <a href="https://www.researchgate.net/figure/Architecture-of-the-RNN-based-text-classification-models_fig1_359067185">ResearchGate</a>'
---


# The problem with text

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid grid-cols-2 gap-8 mt-2">
<Card v-click title="Recurrent network: one word at a time">
<img src="/img/rnn.png" class="w-full h-44 object-contain rounded-lg bg-white my-2" alt="Each word feeds an RNN cell, the cells pass memory to the right, the last cell feeds the output">

Each step reads one word and passes a memory to the next. Slow, and early words fade.
</Card>
<Card v-click title="Transformer (2017): all words at once">
<img src="/img/attention.png" class="w-full h-44 object-contain rounded-lg bg-white my-2" alt="All words feed one attention block where every word connects to every other word">

Attention links every word to every other word directly. All words train in parallel on GPUs.
</Card>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
Text is a sequence: the meaning of a word depends on the words around it, sometimes far away. Example: "The keys that the man who visited us last week left on the kitchen table ARE gone." To pick "are" over "is", the model must remember "keys".
A recurrent neural network (RNN) reads text the way we read a sentence aloud: one word at a time. At each step it takes the next word and a memory of everything so far (the hidden state), updates that memory and passes it on. After the last word, the memory is turned into an output: a class (is this review positive?), a translation or the next word.
Two problems: slow, because each step waits for the previous one, so training can't run in parallel on GPUs. And forgetful, because the whole sentence has to fit into one memory that gets overwritten step by step, so early words fade.
2014: Bahdanau and colleagues add attention to RNNs: when generating each word, the model looks back at all input words and weighs how relevant each one is. Better, but still word by word.
2017: eight researchers at Google publish "Attention Is All You Need" (12 June 2017). The transformer drops the recurrence completely: self-attention lets every word look at every other word directly, so "are" connects straight to "keys". Positional encodings keep track of word order.
Because all words are processed at the same time, training runs in parallel on GPUs. The big model trained in about 3.5 days on 8 Nvidia P100 GPUs and beat the state of the art in English-German and English-French translation.
The "T" in GPT stands for transformer. Every major LLM today is built on it, and the paper has over 250,000 citations.
Full architecture diagram: https://commons.wikimedia.org/wiki/File:The-Transformer-model-architecture.png (Yuening Jia, CC BY-SA 3.0)
-->
