---
tag: Intermezzo
outline: 14
timeline: boom
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---


# Intermezzo: vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: 1.4rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="v14-ven">
<div v-click="1" class="v14-ab v14-ai"><span class="v14-lb">Artificial intelligence</span></div>
<div v-click="2" class="v14-ab v14-ml"><span class="v14-lb">Machine learning</span></div>
<div v-click="3" class="v14-ab v14-cir" style="left: 6.5rem"><b>Supervised</b><i>Titanic</i></div>
<div v-click="3" class="v14-ab v14-cir" style="left: 16.5rem"><b>Unsupervised</b><i>word2vec</i></div>
<div v-click="3" class="v14-ab v14-cir" style="left: 26.5rem"><b>Reinforcement</b><i>AlphaGo</i></div>
<div v-click="4" class="v14-ab v14-nn"><span class="v14-lb2">Neural network (deep learning)</span></div>
<div v-click="5" class="v14-ab v14-gen"><b>Generative AI</b><i>GPT, Claude, Gemini</i></div>
</div>

<style>
.v14-ven { position: relative; width: 40rem; height: 15.6rem; margin: 2.6rem auto 0; transform: scale(1.12); transform-origin: top center; color: var(--dm-navy); }
.v14-ab { position: absolute; display: flex; flex-direction: column; align-items: center; text-align: center; font-size: 0.7rem; }
.v14-ab b { font-size: 0.8rem; }
.v14-ab i { font-size: 0.6rem; font-style: normal; font-weight: 600; color: var(--dm-purple); }
.v14-ai { left: 0; top: 0; width: 40rem; height: 15.6rem; border: 2.5px solid var(--dm-navy); border-radius: 22px; background: #f7f7fb; }
.v14-ml { left: 1rem; top: 2.1rem; width: 38rem; height: 13.1rem; border: 2.5px solid var(--dm-purple); border-radius: 18px; background: #eceafd; }
.v14-lb { position: absolute; top: 0.45rem; left: 0.9rem; font-size: 0.85rem; font-weight: 700; }
.v14-ml .v14-lb { color: var(--dm-purple); }
.v14-cir { top: 4.5rem; width: 7rem; height: 7rem; border: 2.5px solid var(--dm-purple); border-radius: 50%; background: rgba(255,255,255,0.8); justify-content: flex-start; padding-top: 1.7rem; }
.v14-nn { left: 4rem; top: 9rem; width: 32rem; height: 5.6rem; border: 2.5px solid var(--dm-navy); border-radius: 50%; background: rgba(84,62,220,0.13); }
.v14-lb2 { position: absolute; bottom: 0.9rem; left: 4rem; font-size: 0.8rem; font-weight: 700; }
.v14-gen { left: 22.5rem; top: 11.1rem; width: 12rem; height: 3.1rem; border-radius: 50%; background: var(--dm-purple); border: 2.5px solid var(--dm-deep-purple); color: #fff; justify-content: center; }
.v14-gen i { color: #fff; }
</style>

<!--
Three words that are used interchangeably in the news, but mean different things. The diagram shows what is part of what: each circle or box sits inside the previous one.
Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes the rule-based systems from the 1950s to the 1990s, such as expert systems and Deep Blue.
Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model. It comes in three flavours. Supervised learning: the examples come with the answer (Titanic survivors, labelled cat and dog photos). Unsupervised learning: no answers, the algorithm finds patterns itself (customer groups, the word2vec embeddings we see soon). Reinforcement learning: learning from rewards (AlphaGo). Neural network: layers of simple neurons, like the perceptron; it can be trained in any of the three ways, which is why it overlaps all three. Deep learning means many layers.
Generative AI sits inside neural networks: networks that create new content, such as text, images or code. Large language models are its text branch.
Large language model (LLM): a deep learning model with billions of parameters, trained on huge amounts of text to predict the next word. GPT, Claude and Gemini are LLMs. ChatGPT is an application built on top of one.
From here on, the session is about LLMs and the systems built around them.
VERIFY: the Flaticon licence requires attribution to the author.
-->
