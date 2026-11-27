---
tag: History
outline: 13
timeline: boom
source: '<a href="https://www.kaggle.com/c/titanic">Kaggle: Titanic</a>. Photo: F.G.O. Stuart, 1912 (<a href="https://commons.wikimedia.org/wiki/File:RMS_Titanic_3.jpg">Wikimedia Commons</a>, public domain)'
concepts: ['Machine learning']
---


# Deterministic logic vs machine learning

<img src="/img/titanic-1912.jpg" class="absolute rounded shadow" style="top: -1.05rem; right: 7rem; height: 3.3rem" alt="Black and white photo of the RMS Titanic at sea, Southampton, April 1912">

<div class="grid gap-2 -mt-1 d12" style="grid-template-columns: minmax(0, 1fr)">
<Card v-click="1" title="Exact logic: a human writes the rules" class="!h-auto">
<div class="grid items-center" style="grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 1.2rem">
<div>

```python
if (sex == "female" or age < 12) and pclass in (1, 2):
    survives = True
```

Every exception needs a new rule.
</div>
<div v-click="2" class="flow">
<div class="nd b rel"><span class="i-ph-tray-arrow-down-bold"></span><span>Input</span></div>
<svg viewBox="0 0 40 16" style="width: 2rem; height: 0.8rem; flex: none"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg>
<div class="nd b rel"><span class="i-ph-list-checks-bold"></span><span>Program</span></div>
<svg viewBox="0 0 40 16" style="width: 2rem; height: 0.8rem; flex: none"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg>
<div class="nd b rel"><span class="i-ph-tray-arrow-up-bold"></span><span>Output</span></div>
</div>
</div>
</Card>
<Card v-click="3" title="Machine learning: the algorithm learns from examples" class="!h-auto">
<div class="grid items-center" style="grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: 1.2rem">
<div>
<table class="dm-mini-table !my-1">
<tr><th>Class</th><th>Sex</th><th>Age</th><th>Fare</th><th>Survived</th></tr>
<tr><td>3</td><td>male</td><td>22</td><td>7.25</td><td>no</td></tr>
<tr><td>1</td><td>female</td><td>38</td><td>71.28</td><td>yes</td></tr>
</table>
<div v-click="4" class="io11">
<div class="ins11"><span>female<small>(0 or 1)</small></span><span>age</span><span>fare</span></div>
<svg viewBox="0 0 40 16" style="width: 1.1rem; height: 0.6rem; flex: none; margin: 0"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg>
<div class="nd b rel mdl11"><span class="i-ph-brain-bold"></span><span>Model</span></div>
<svg viewBox="0 0 40 16" style="width: 1.1rem; height: 0.6rem; flex: none; margin: 0"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg>
<div class="nd b rel out11"><span>survived</span><small>(0 or 1)</small></div>
</div>
</div>
<div v-click="5" class="mlbox">
<div class="ml">
<svg viewBox="0 0 24 10.4" class="ml-svg"><g style="fill:none;stroke:#080635;stroke-width:0.09">
<line x1="6.2" y1="2.2" x2="8.8" y2="2.2"/><path d="M8.5 1.95 L8.85 2.2 L8.5 2.45"/>
<line x1="15.1" y1="2.2" x2="17.7" y2="2.2"/><path d="M17.4 1.95 L17.75 2.2 L17.4 2.45"/>
<line x1="6.2" y1="8.2" x2="8.8" y2="8.2"/><path d="M8.5 7.95 L8.85 8.2 L8.5 8.45"/>
<line x1="12" y1="6.5" x2="12" y2="3.9"/><path d="M11.75 4.2 L12 3.85 L12.25 4.2"/>
</g><text x="12.4" y="5.4" style="font-size:0.5px;fill:#6b6b85;font-weight:600">trained</text></svg>
<div class="nd b " style="left: 0rem; top: 0.6rem"><span class="i-ph-tray-arrow-down-bold"></span><span>Input</span></div>
<div class="nd b m" style="left: 8.9rem; top: 0.6rem"><span class="i-ph-brain-bold"></span><span>Model</span></div>
<div class="nd b " style="left: 17.8rem; top: 0.6rem"><span class="i-ph-tray-arrow-up-bold"></span><span>Output</span></div>
<div class="nd b " style="left: 0rem; top: 6.6rem"><span class="i-ph-table-bold"></span><span>Data</span></div>
<div class="nd b " style="left: 8.9rem; top: 6.6rem"><span class="i-ph-gear-six-bold"></span><span>Training</span></div>
</div>
</div>
</div>
</Card>
</div>

<style>
.dm-mini-table { font-size: 0.7rem; }
.dm-mini-table th, .dm-mini-table td { padding: 0.15rem 0.5rem; }
.flow { display: flex; align-items: center; justify-content: space-between; width: 20.4rem; margin: 0 auto; }
.flow svg { width: 2.25rem !important; }
.slidev-layout .d12 .slidev-code, .slidev-layout .d12 .slidev-code *, .slidev-layout .d12 pre code { font-size: 0.7rem !important; line-height: 1.4 !important; }
.op { font-size: 1.3rem; font-weight: 700; color: var(--dm-navy); }
.nd { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.15rem; border: 2px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.7rem; font-weight: 700; color: var(--dm-navy); text-align: center; line-height: 1.15; }
.nd [class^="i-ph"] { font-size: 1.4rem; color: var(--dm-purple); }
.nd small { font-size: 0.7rem; font-weight: 400; color: var(--dm-muted); padding: 0 0.3rem; }
.nd.b.rel { position: static; flex: none; width: 5.27rem; }
.io11 { display: flex; align-items: center; justify-content: flex-start; gap: 0.2rem; margin-top: 0.6rem; height: 4.6rem; }
.ins11 { display: flex; flex-direction: column; gap: 0.3rem; }
.ins11 span { padding: 0.15rem 0.6rem; border: 2px solid var(--dm-navy); border-radius: 8px; background: #fff; font-size: 0.7rem; font-weight: 700; color: var(--dm-navy); text-align: center; white-space: nowrap; }
.ins11 small { display: block; font-size: 0.7rem; font-weight: 400; color: var(--dm-muted); line-height: 1.1; }
.nd.b.mdl11 { border-color: var(--dm-purple); }
.nd.b.out11 small { font-size: 0.7rem; font-weight: 400; color: var(--dm-muted); }
.mlbox { width: 20.4rem; height: 8.9rem; margin: 0 auto; }
.mlbox .ml { transform: scale(0.85); transform-origin: top left; margin: 0; }
.ml { position: relative; width: 24rem; height: 10.4rem; margin: 0.8rem auto 0; }
.ml-svg { position: absolute; inset: 0; width: 24rem; height: 10.4rem; }
.nd.a { position: absolute; width: 4.8rem; height: 2.6rem; font-size: 0.7rem; gap: 0; border-width: 1.5px; border-radius: 8px; }
.nd.b { position: absolute; width: 6.2rem; height: 3.2rem; font-size: 0.7rem; }
.nd.b.m { border-color: var(--dm-purple); }
.nd.b [class^="i-ph"] { font-size: 1.3rem; }
.nd.a [class^="i-ph"] { font-size: 1rem; }
</style>

<!--
Example: predict who survived the Titanic. The classic Kaggle dataset has 891 passengers with class, sex, age, fare and whether they survived. 38% survived.
Exact logic: a developer studies the problem and writes the rules. "Women and children first, and the higher classes got to the lifeboats first." Evaluate, analyse the errors, write more rules. The program becomes a long list of rules that is hard to maintain, and it only answers yes or no.
The data shows why rules are hard: 74% of women survived and 19% of men; 63% in first class, 47% in second, 24% in third. Many third-class women died, some first-class men survived. Every exception needs a new rule.
Machine learning flips this: give the algorithm the data and the answers (who survived), and it learns the rules itself. The result is a model that gives a probability: a 17-year-old woman in first class gets a high chance of survival, a 20-year-old man in third class a low one.
When the data changes, retrain the model instead of rewriting the rules.
The trade-off: a model is probabilistic. It is right most of the time, never all of the time, and it is harder to explain why it made a decision.
The schematics are redrawn in the deck's own style after GeeksforGeeks (Traditional Programming vs Machine Learning).
References: Kaggle: Titanic (https://www.kaggle.com/c/titanic). Photo of the Titanic leaving Southampton, F.G.O. Stuart, 1912, public domain (https://commons.wikimedia.org/wiki/File:RMS_Titanic_3.jpg). Diagrams after GeeksforGeeks (https://www.geeksforgeeks.org/machine-learning/traditional-programming-vs-machine-learning/)
-->
