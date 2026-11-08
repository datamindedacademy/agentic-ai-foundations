---
tag: Intermezzo
outline: 14
timeline: boom
---


# Intermezzo

<img src="/img/vocabulary.png" class="absolute h-16" style="top: -0.2rem; right: 0" alt="Vocabulary icon: a book with an A-Z speech bubble">

<div class="v14b-wrap">
<div class="v14b-venn">
<div v-click="1" class="v14b-c v14b-ai"><span>Artificial intelligence</span></div>
<div v-click="2" class="v14b-c v14b-ml"><span>Machine learning</span></div>
<div v-click="3" class="v14b-c v14b-nn"><span>Neural network</span></div>
</div>
<div class="dm-compare vocab-table v14-tbl">
<table>
<thead><tr><th>Term</th><th>Meaning</th></tr></thead>
<tbody>
<tr v-click="1"><td><span class="dot v14-ai"></span>Artificial intelligence</td><td>Computers doing tasks that need human intelligence, like Deep Blue</td></tr>
<tr v-click="2"><td><span class="dot v14-ml"></span>Machine learning</td><td>AI that learns the rules from examples (Titanic, cat and dog) or from rewards (AlphaGo) instead of being programmed</td></tr>
<tr v-click="3"><td><span class="dot v14-nn"></span>Neural network</td><td>Layers of simple neurons, like the perceptron. Many layers: deep learning</td></tr>
</tbody>
</table>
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
.v14b-gen-unused { left: 6.2rem; top: 12.4rem; width: 5.6rem; height: 5.6rem; background: #fff; color: #080635; border: 2px solid #543EDC; }
.v14b-gen span { margin-top: 1.4rem; font-size: 0.66rem; }
.v14-tbl { align-self: center; }
.v14-tbl td { vertical-align: middle !important; }
.v14-ai { background: #080635; }
.v14-ml { background: #543EDC; border: 1px solid #fff; }
.v14-nn { background: #cacdf9; border: 1px solid #543EDC; }
.v14-gen { background: #fff; border: 2px solid #543EDC; }
</style>

<!--
Words that are used interchangeably in the news, but mean different things. The nested circles show what is part of what: each circle sits inside the previous one. The table on the right explains each term.
Artificial intelligence (AI): the broad field of making computers do tasks that normally need human intelligence. It includes Deep Blue.
Machine learning (ML): AI that learns the rules from examples instead of having them programmed, like the Titanic model and the cat and dog photos, or from rewards, like AlphaGo.
Neural network: layers of simple neurons, like the perceptron. Deep learning means many layers.
VERIFY: the Flaticon licence requires attribution to the author.
References: Icon: Flaticon (https://www.flaticon.com/free-icon/8086346)
-->
