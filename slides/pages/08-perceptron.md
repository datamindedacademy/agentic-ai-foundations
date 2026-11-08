---
tag: Timeline
outline: 8
timeline: perceptron
source: '<a href="https://en.wikipedia.org/wiki/Perceptron">Perceptron</a> (Wikipedia)'
---

# The perceptron learned from examples back in 1958

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<svg v-click="1" viewBox="0 0 900 190" class="w-full h-44 mt-1">
  <g style="stroke: #543EDC; stroke-width: 2.5">
    <line x1="110" y1="45" x2="520" y2="95"/><line x1="110" y1="95" x2="520" y2="95"/><line x1="110" y1="155" x2="520" y2="95"/>
    <line x1="580" y1="95" x2="750" y2="95"/>
  </g>
  <g style="fill: #f5f4fe; stroke: #543EDC; stroke-width: 2.5">
    <circle cx="90" cy="45" r="20"/><circle cx="90" cy="95" r="20"/><circle cx="90" cy="155" r="20"/>
    <circle cx="550" cy="95" r="38" style="fill: #543EDC"/>
  </g>
  <g style="fill: #080635; font-size: 16px; font-weight: 700" text-anchor="middle">
    <text x="90" y="51">x1</text><text x="90" y="101">x2</text><text x="90" y="161">x3</text>
  </g>
  <g style="fill: #543EDC; font-size: 16px; font-weight: 700" text-anchor="middle">
    <rect x="228" y="52" width="40" height="22" rx="6" style="fill: #fff"/><text x="248" y="69">w1</text>
    <rect x="228" y="84" width="40" height="22" rx="6" style="fill: #fff"/><text x="248" y="101">w2</text>
    <rect x="228" y="126" width="40" height="22" rx="6" style="fill: #fff"/><text x="248" y="143">w3</text>
  </g>
  <g style="fill: #fff; font-weight: 700" text-anchor="middle">
    <text x="550" y="104" style="font-size: 30px">Σ</text>
  </g>
  <text x="550" y="150" text-anchor="middle" style="fill: #080635; font-size: 13px; font-weight: 700">sum passes threshold?</text>
  <rect x="750" y="70" width="130" height="50" rx="12" style="fill: #080635"/>
  <text x="815" y="102" text-anchor="middle" style="fill: #fff; font-size: 18px; font-weight: 700">yes / no</text>
  <text x="90" y="10" text-anchor="middle" style="fill: #4a4868; font-size: 12px">inputs</text>
  <text x="248" y="10" text-anchor="middle" style="fill: #4a4868; font-size: 12px">weights</text>
  <text x="815" y="58" text-anchor="middle" style="fill: #4a4868; font-size: 12px">output</text>
</svg>

<div v-click="2" class="mt-1 p-3 rounded-xl text-sm" style="background: var(--dm-card); border: 1px solid var(--dm-card-border)"><strong class="dm-accent">Learning:</strong> wrong answer? Nudge the weights. Repeat for every example.</div>

<div v-click="3" class="mt-3 p-3 rounded-xl text-center text-base font-bold" style="background: var(--dm-navy); color: #fff">1958 idea, 2012 AlexNet: it waited for compute and data.</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
1958: Frank Rosenblatt at Cornell presents the perceptron. The first version was a machine, the Mark I Perceptron, with 400 photocells that learned to recognise simple shapes.
The idea is one artificial neuron. Every input is multiplied by a weight, the results are added, and if the sum passes a threshold the output is yes, otherwise no.
The learning rule is the new part. Show an example. If the answer is wrong, nudge the weights towards the right answer. Repeat for every example. Nobody writes a rule: the weights are the rule.
The press promised a machine that would walk, talk and reproduce itself. In 1969 Minsky and Papert showed that a single perceptron cannot learn something as simple as XOR, and neural networks fell out of fashion.
Networks with several layers fix that limit, but they need far more compute and data than existed. The idea waited until 2012 for both: AlexNet, a deep network trained on gaming GPUs, won the ImageNet image competition. 54 years between idea and impact is a pattern we will see again on this timeline.
VERIFY: the 400 photocells and the 54 years (1958 to 2012).
References: Rosenblatt, The perceptron (https://psycnet.apa.org/record/1959-09865-001) (1958); Perceptron (https://en.wikipedia.org/wiki/Perceptron) (Wikipedia)
-->
