---
tag: History
outline: 11
timeline: boom
source: '<a href="https://www.kaggle.com/c/titanic">Kaggle: Titanic</a>. Diagrams after Aurélien Géron, Hands-On Machine Learning, figures 1-1 and 1-2'
---


# Deterministic logic vs machine learning

<img src="/img/kaggle-titanic.jpg" class="absolute h-8 rounded shadow" style="top: 0.1rem; right: 0" alt="Kaggle Titanic competition banner">

<div class="grid grid-cols-2 gap-8 mt-1">
<Card v-click title="Exact logic: a human writes the rules">

```python
if (sex == "female" or age < 12) and pclass in (1, 2):
    survives = True
```

Every exception needs a new rule.

<img src="/img/ml-traditional-approach.png" class="w-full h-44 object-contain mt-2 rounded-lg bg-white" alt="Traditional approach: study the problem, write rules, evaluate, launch, with analyze errors looping back">
</Card>
<Card v-click title="Machine learning: the algorithm learns from examples">

<table class="dm-mini-table !my-1">
<tr><th>Class</th><th>Sex</th><th>Age</th><th>Fare</th><th>Survived</th></tr>
<tr><td>3</td><td>male</td><td>22</td><td>7.25</td><td>no</td></tr>
<tr><td>1</td><td>female</td><td>38</td><td>71.28</td><td>yes</td></tr>
<tr><td>3</td><td>female</td><td>26</td><td>7.93</td><td>yes</td></tr>
</table>

<img src="/img/ml-machine-learning-approach.png" class="w-full h-44 object-contain mt-2 rounded-lg bg-white" alt="Machine learning approach: data feeds train ML algorithm, evaluate solution, launch, with analyze errors looping back">
</Card>
</div>

<style>
.dm-mini-table { font-size: 0.68rem; }
.dm-mini-table th, .dm-mini-table td { padding: 0.15rem 0.5rem; }
</style>

<!--
Example: predict who survived the Titanic. The classic Kaggle dataset has 891 passengers with class, sex, age, fare and whether they survived. 38% survived.
Exact logic: a developer studies the problem and writes the rules. "Women and children first, and the higher classes got to the lifeboats first." Evaluate, analyse the errors, write more rules. The program becomes a long list of rules that is hard to maintain, and it only answers yes or no.
The data shows why rules are hard: 74% of women survived and 19% of men; 63% in first class, 47% in second, 24% in third. Many third-class women died, some first-class men survived. Every exception needs a new rule.
Machine learning flips this: give the algorithm the data and the answers (who survived), and it learns the rules itself. The result is a model that gives a probability: a 17-year-old woman in first class gets a high chance of survival, a 20-year-old man in third class a low one.
When the data changes, retrain the model instead of rewriting the rules.
The trade-off: a model is probabilistic. It is right most of the time, never all of the time, and it is harder to explain why it made a decision.
The schematics are redrawn after Géron, Hands-On Machine Learning, figures 1-1 and 1-2.
-->
