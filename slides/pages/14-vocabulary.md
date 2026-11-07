---
tag: Intermezzo
outline: 14
timeline: boom
source: 'Icon: <a href="https://www.flaticon.com/free-icon/8086346">Flaticon</a>'
---


# Intermezzo: vocabulary

<img src="/img/vocabulary.png" class="absolute h-16" style="top: 1.4rem; right: 3.5rem" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="tree">
<div v-click="1" class="bx top"><b>Artificial intelligence</b><span>Computers doing tasks that need human intelligence</span></div>
<div class="dn"></div>
<div v-click="2" class="bx mid"><b>Machine learning</b><span>Learns the rules from examples</span></div>
<div v-click="3" class="fan">
<div class="leaf"><div class="bx"><b>Supervised learning</b><span>Examples come with the answer</span><i>Titanic, cat and dog</i></div></div>
<div class="leaf"><div class="bx"><b>Unsupervised learning</b><span>No answers, finds patterns itself</span><i>Customer groups, word2vec</i></div></div>
<div class="leaf"><div class="bx"><b>Reinforcement learning</b><span>Learns from rewards</span><i>AlphaGo</i></div></div>
</div>
<div v-click="4" class="join"><div class="bx mid"><b>Neural network</b><span>Layers of neurons, trained in any of these ways. Many layers: deep learning</span></div></div>
<div v-click="5" class="dn2"></div>
<div v-click="5" class="bx gen"><b>Generative AI</b><span>Neural networks that create new text, images or code</span><i>GPT, Claude, Gemini</i></div>
</div>

<style>
.tree { display: flex; flex-direction: column; align-items: center; margin-top: 0.4rem; }
.bx { display: flex; flex-direction: column; align-items: center; text-align: center; gap: 0.1rem; padding: 0.4rem 0.9rem; border: 2px solid var(--dm-purple); border-radius: 12px; background: var(--dm-card); font-size: 0.62rem; color: var(--dm-navy); }
.bx b { font-size: 0.78rem; }
.bx span { color: var(--dm-navy); }
.bx i { color: var(--dm-purple); font-weight: 600; }
.bx.top { width: 24rem; }
.bx.mid { width: 20rem; }
.bx.gen { width: 20rem; background: var(--dm-purple); border-color: var(--dm-deep-purple); color: #fff; }
.bx.gen span, .bx.gen i { color: #fff; }
.dn, .dn2 { width: 2px; height: 0.9rem; background: var(--dm-navy); position: relative; }
.dn::after, .dn2::after { content: ''; position: absolute; bottom: -2px; left: -4px; border: 5px solid transparent; border-top: 7px solid var(--dm-navy); border-bottom: 0; }
.fan { display: grid; grid-template-columns: repeat(3, 14rem); gap: 0.8rem; margin-top: 0.9rem; position: relative; }
.fan::before { content: ''; position: absolute; top: -0.9rem; left: calc(100% / 6); right: calc(100% / 6); height: 0.45rem; border: 2px solid var(--dm-navy); border-bottom: 0; }
.fan::after { content: ''; position: absolute; top: -0.9rem; left: 50%; height: 0.45rem; border-left: 2px solid var(--dm-navy); transform: translateY(-100%); }
.leaf { position: relative; display: flex; }
.leaf::before { content: ''; position: absolute; top: -0.45rem; left: 50%; height: 0.45rem; border-left: 2px solid var(--dm-navy); }
.leaf .bx { width: 100%; }
.join { position: relative; margin-top: 0.9rem; }
.join::before { content: ''; position: absolute; top: -0.9rem; left: 50%; height: 0.9rem; border-left: 2px solid var(--dm-navy); }
.dn2 { margin-top: 0; }
</style>

<!--
Three words that are used interchangeably in the news, but mean different things. Each one sits inside the previous one.
Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes the rule-based systems from the 1950s to the 1990s, such as expert systems and Deep Blue.
Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model. Deep learning, the neural networks behind the cat and dog example, is part of machine learning.
Generative AI creates new content, such as text, images or code. Large language models are its text branch.
Large language model (LLM): a deep learning model with billions of parameters, trained on huge amounts of text to predict the next word. GPT, Claude and Gemini are LLMs. ChatGPT is an application built on top of one.
From here on, the session is about LLMs and the systems built around them.
VERIFY: the Flaticon licence requires attribution to the author.
-->
