---
tag: History
outline: 11
timeline: boom
source: '<a href="https://www.kaggle.com/c/titanic">Kaggle: Titanic</a>. Diagrams after <a href="https://www.geeksforgeeks.org/machine-learning/traditional-programming-vs-machine-learning/">GeeksforGeeks</a>'
---


# Deterministic logic vs machine learning

<img src="/img/kaggle-titanic.jpg" class="absolute h-14 rounded shadow" style="top: -1.2rem; right: 0" alt="Kaggle Titanic competition banner">

<div class="grid grid-cols-2 gap-8 mt-1">
<Card v-click title="Exact logic: a human writes the rules">

```python
if (sex == "female" or age < 12) and pclass in (1, 2):
    survives = True
```

Every exception needs a new rule.

<div class="flow">
<div class="nd d"><span class="i-ph-tray-arrow-down-bold"></span><span>Input</span><small>Data provided to the program</small></div>
<span class="op">+</span>
<div class="nd d"><span class="i-ph-list-checks-bold"></span><span>Program</span><small>Rules and logic defined by the programmer</small></div>
<span class="op">=</span>
<div class="nd d"><span class="i-ph-tray-arrow-up-bold"></span><span>Output</span><small>Result produced by the program</small></div>
</div>
</Card>
<Card v-click title="Machine learning: the algorithm learns from examples">

<table class="dm-mini-table !my-1">
<tr><th>Class</th><th>Sex</th><th>Age</th><th>Fare</th><th>Survived</th></tr>
<tr><td>3</td><td>male</td><td>22</td><td>7.25</td><td>no</td></tr>
<tr><td>1</td><td>female</td><td>38</td><td>71.28</td><td>yes</td></tr>
<tr><td>3</td><td>female</td><td>26</td><td>7.93</td><td>yes</td></tr>
</table>

<div class="ml">
<svg viewBox="0 0 24 10.4" class="ml-svg"><g style="fill:none;stroke:#080635;stroke-width:0.09">
<line x1="4.8" y1="1.3" x2="6.0" y2="1.3"/><path d="M5.7 1.05 L6.05 1.3 L5.7 1.55"/>
<line x1="10.9" y1="1.3" x2="12.1" y2="1.3"/><path d="M11.8 1.05 L12.15 1.3 L11.8 1.55"/>
<line x1="17.0" y1="1.3" x2="18.2" y2="1.3"/><path d="M17.9 1.05 L18.25 1.3 L17.9 1.55"/>
<line x1="20.7" y1="2.6" x2="20.7" y2="5.1"/><path d="M20.45 4.8 L20.7 5.15 L20.95 4.8"/>
<line x1="18.3" y1="6.5" x2="10.9" y2="6.5"/><path d="M11.2 6.25 L10.85 6.5 L11.2 6.75"/>
<line x1="6.1" y1="6.5" x2="4.8" y2="6.5"/><path d="M5.1 6.25 L4.75 6.5 L5.1 6.75"/>
<path d="M8.5 7.8 L8.5 8.9 Q8.5 9.2 8.8 9.2 L23.0 9.2 Q23.5 9.2 23.5 8.7 L23.5 1.8 Q23.5 1.3 23.1 1.3"/><path d="M8.25 8.1 L8.5 7.75 L8.75 8.1"/>
</g><text x="16" y="10.2" text-anchor="middle" style="font-size:0.5px;fill:#6b6b85;font-weight:600">if accuracy is less: select another algorithm and train again</text></svg>
<div class="nd a" style="left: 0rem; top: 0rem"><span class="i-ph-question-bold"></span><span>Problem<br>statement</span></div>
<div class="nd a" style="left: 6.1rem; top: 0rem"><span class="i-ph-database-bold"></span><span>Data<br>collection</span></div>
<div class="nd a" style="left: 12.2rem; top: 0rem"><span class="i-ph-funnel-bold"></span><span>Data preprocessing</span></div>
<div class="nd a" style="left: 18.3rem; top: 0rem"><span class="i-ph-list-magnifying-glass-bold"></span><span>Select<br>algorithm</span></div>
<div class="nd a" style="left: 18.3rem; top: 5.2rem"><span class="i-ph-brain-bold"></span><span>Training</span></div>
<div class="nd a" style="left: 6.1rem; top: 5.2rem"><span class="i-ph-check-circle-bold"></span><span>Evaluate</span></div>
<div class="nd a" style="left: 0rem; top: 5.2rem"><span class="i-ph-flag-checkered-bold"></span><span>Output</span></div>
</div>
</Card>
</div>

<style>
.dm-mini-table { font-size: 0.68rem; }
.dm-mini-table th, .dm-mini-table td { padding: 0.15rem 0.5rem; }
.flow { display: flex; align-items: center; justify-content: center; gap: 0.5rem; margin-top: 0.8rem; }
.op { font-size: 1.3rem; font-weight: 700; color: var(--dm-navy); }
.nd { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.15rem; border: 2px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.65rem; font-weight: 700; color: var(--dm-navy); text-align: center; line-height: 1.15; }
.nd [class^="i-ph"] { font-size: 1.4rem; color: var(--dm-purple); }
.nd small { font-size: 0.52rem; font-weight: 400; color: var(--dm-muted); padding: 0 0.3rem; }
.nd.d { width: 6.6rem; height: 6.4rem; }
.ml { position: relative; width: 24rem; height: 10.4rem; margin: 0.8rem auto 0; }
.ml-svg { position: absolute; inset: 0; width: 24rem; height: 10.4rem; }
.nd.a { position: absolute; width: 4.8rem; height: 2.6rem; font-size: 0.5rem; gap: 0; border-width: 1.5px; border-radius: 8px; }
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
-->
