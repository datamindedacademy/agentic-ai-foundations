---
tag: Intermezzo
outline: 14
timeline: boom
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---


# Intermezzo: what is part of what

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -0.2rem; right: 0" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="v14b-wrap">
<div class="v14b-venn">
<div v-click="1" class="v14b-c v14b-ai"><span>Artificial intelligence</span></div>
<div v-click="2" class="v14b-c v14b-ml"><span>Machine learning</span></div>
<div v-click="3" class="v14b-c v14b-nn"><span>Neural network</span></div>
<div v-click="4" class="v14b-c v14b-gen"><span>Generative<br>AI</span></div>
</div>
<div class="v14b-tbl">
<div class="v14b-th"><span></span><b>Term</b><span>Meaning</span></div>
<div v-click="1" class="v14b-tr"><span class="v14b-dot v14b-ai"></span><b>Artificial intelligence</b><span>Computers doing tasks that need human intelligence, including rule-based systems like Deep Blue</span></div>
<div v-click="2" class="v14b-tr"><span class="v14b-dot v14b-ml"></span><b>Machine learning</b><span>AI that learns the rules from examples instead of being programmed</span></div>
<div v-click="2" class="v14b-tr v14b-sub"><span class="v14b-dot v14b-none"></span><b>Supervised</b><span>Examples come with the answer (Titanic, cat and dog)</span></div>
<div v-click="2" class="v14b-tr v14b-sub"><span class="v14b-dot v14b-none"></span><b>Unsupervised</b><span>No answers, finds patterns itself (customer groups, word2vec)</span></div>
<div v-click="2" class="v14b-tr v14b-sub"><span class="v14b-dot v14b-none"></span><b>Reinforcement</b><span>Learns from rewards (AlphaGo)</span></div>
<div v-click="3" class="v14b-tr"><span class="v14b-dot v14b-nn"></span><b>Neural network</b><span>Layers of neurons, trained in any of these ways. Many layers: deep learning</span></div>
<div v-click="4" class="v14b-tr"><span class="v14b-dot v14b-gen"></span><b>Generative AI</b><span>Neural networks that create new text, images or code (GPT, Claude, Gemini)</span></div>
</div>
</div>

<style>
.v14b-wrap { display: grid; grid-template-columns: 18rem 1fr; gap: 2.2rem; align-items: center; margin-top: 0.6rem; }
.v14b-venn { position: relative; width: 18rem; height: 18rem; }
.v14b-c { position: absolute; border-radius: 50%; display: flex; justify-content: center; text-align: center; font-weight: 700; line-height: 1.15; }
.v14b-c span { margin-top: 0.9rem; font-size: 0.8rem; }
.v14b-ai { left: 0; top: 0; width: 18rem; height: 18rem; background: #080635; color: #fff; }
.v14b-ml { left: 2.4rem; top: 4.8rem; width: 13.2rem; height: 13.2rem; background: #543EDC; color: #fff; }
.v14b-nn { left: 4.7rem; top: 9.4rem; width: 8.6rem; height: 8.6rem; background: #cacdf9; color: #080635; }
.v14b-gen { left: 6.2rem; top: 12.4rem; width: 5.6rem; height: 5.6rem; background: #fff; color: #080635; border: 2px solid #543EDC; }
.v14b-gen span { margin-top: 1.4rem; font-size: 0.66rem; }
.v14b-tbl { display: flex; flex-direction: column; font-size: 0.68rem; color: var(--dm-navy); }
.v14b-th, .v14b-tr { display: grid; grid-template-columns: 1rem 7.4rem 1fr; gap: 0.5rem; align-items: center; padding: 0.4rem 0.2rem; border-bottom: 1px solid var(--dm-card-border); }
.v14b-th { font-size: 0.6rem; text-transform: uppercase; letter-spacing: 0.05em; color: var(--dm-muted); border-bottom: 2px solid var(--dm-navy); }
.v14b-tr b { font-size: 0.74rem; }
.v14b-sub b { font-weight: 600; padding-left: 0.8rem; }
.v14b-sub { padding-top: 0.25rem; padding-bottom: 0.25rem; }
.v14b-dot { width: 0.8rem; height: 0.8rem; border-radius: 50%; }
.v14b-dot.v14b-ai { background: #080635; }
.v14b-dot.v14b-ml { background: #543EDC; }
.v14b-dot.v14b-nn { background: #cacdf9; border: 1px solid #543EDC; }
.v14b-dot.v14b-gen { background: #fff; border: 2px solid #543EDC; }
.v14b-dot.v14b-none { visibility: hidden; }
</style>

<!--
Three words that are used interchangeably in the news, but mean different things. The nested circles show what is part of what: each circle sits inside the previous one. The table on the right explains each term.
Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes the rule-based systems from the 1950s to the 1990s, such as expert systems and Deep Blue.
Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model. It comes in three flavours. Supervised learning: the examples come with the answer (Titanic survivors, labelled cat and dog photos). Unsupervised learning: no answers, the algorithm finds patterns itself (customer groups, the word2vec embeddings we see soon). Reinforcement learning: learning from rewards (AlphaGo). Neural network: layers of simple neurons, like the perceptron; it can be trained in any of the three ways, which is why it overlaps all three. Deep learning means many layers.
Generative AI sits inside neural networks: networks that create new content, such as text, images or code. Large language models are its text branch.
Large language model (LLM): a deep learning model with billions of parameters, trained on huge amounts of text to predict the next word. GPT, Claude and Gemini are LLMs. ChatGPT is an application built on top of one.
From here on, the session is about LLMs and the systems built around them.
VERIFY: the Flaticon licence requires attribution to the author.
-->
