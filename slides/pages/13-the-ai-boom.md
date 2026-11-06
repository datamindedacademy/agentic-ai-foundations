---
tag: History
outline: 13
timeline: boom
---


# The AI boom

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid grid-cols-5 gap-6 mt-1 items-center">
<div class="col-span-3 flex flex-col gap-2">
<Card title="Compute" class="!h-auto">Gaming made GPUs cheap. GPU compute per dollar doubled every ~2.5 years (2006-2021). AlexNet (2012) trained on two gaming GPUs.</Card>
<Card title="Data" class="!h-auto">Digitisation: ~2 ZB of data created in 2010, ~64 ZB in 2020. On Mechanical Turk, 49,000 people labelled ImageNet's 14 million images.</Card>
<Card title="Algorithms and tooling" class="!h-auto">Better initial weights (Glorot 2010, Sutskever 2013) made deep networks trainable. Open-source TensorFlow (2015) and PyTorch (2016) let everyone build on top.</Card>
</div>
<div class="col-span-2">
<svg viewBox="0 0 400 270" class="w-full h-74">
  <g style="stroke: #080635; stroke-width: 2"><line x1="40" y1="230" x2="390" y2="230"/><line x1="40" y1="230" x2="40" y2="10"/></g>
  <path d="M 40 225 C 120 160, 160 150, 380 148" style="fill: none; stroke: #b9bad6; stroke-width: 3"/>
  <path d="M 40 225 C 130 150, 180 125, 380 120" style="fill: none; stroke: #cacdf9; stroke-width: 3"/>
  <path d="M 40 225 C 150 140, 220 95, 380 85" style="fill: none; stroke: #8a7ae8; stroke-width: 3"/>
  <path d="M 40 225 C 170 130, 260 60, 380 35" style="fill: none; stroke: #543EDC; stroke-width: 4"/>
  <g style="font-size: 12px; font-weight: 700">
    <line x1="55" y1="21" x2="75" y2="21" style="stroke: #543EDC; stroke-width: 4"/><text x="82" y="25" style="fill: #543EDC">Large neural network</text>
    <line x1="55" y1="41" x2="75" y2="41" style="stroke: #8a7ae8; stroke-width: 3"/><text x="82" y="45" style="fill: #6f5ee0">Medium neural network</text>
    <line x1="55" y1="61" x2="75" y2="61" style="stroke: #cacdf9; stroke-width: 3"/><text x="82" y="65" style="fill: #8a7ae8">Small neural network</text>
    <line x1="55" y1="81" x2="75" y2="81" style="stroke: #b9bad6; stroke-width: 3"/><text x="82" y="85" style="fill: #8b8ca8">Traditional ML</text>
  </g>
  <g style="fill: #080635; font-size: 13px; font-weight: 700">
    <text x="215" y="255" text-anchor="middle">Amount of data</text>
    <text x="22" y="120" text-anchor="middle" transform="rotate(-90 22 120)">Performance</text>
  </g>
</svg>
</div>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
Most ideas behind neural networks are decades old. They only became practical when three things came together.
Compute: GPUs were built for video games, a huge consumer market that kept them cheap. They turned out to be ideal for the parallel maths in neural networks, and Nvidia's CUDA (2007) made them programmable for general computing. GPU compute per dollar doubled roughly every 2.5 years between 2006 and 2021 (Epoch AI). In 2012 AlexNet was trained in five to six days on two Nvidia GTX 580 gaming GPUs.
Data: digitisation produced data at a scale never seen before. IDC estimates about 2 zettabytes of data were created worldwide in 2010 and about 64 zettabytes in 2020. Crowdsourcing made labelling affordable: on Amazon Mechanical Turk (launched 2005), about 49,000 workers in 167 countries labelled the 14 million images of ImageNet between 2008 and 2010.
Algorithms and tooling: deep networks were hard to train because the signal faded on its way through many layers. Better starting weights (Glorot and Bengio, 2010) and the combination of careful initialisation and momentum (Sutskever, Martens, Dahl and Hinton, ICML 2013) made deep networks trainable, together with ReLU activations and dropout. AlexNet won the 2012 ImageNet competition with a top-5 error of 15.3%, against 26.2% for the runner-up. Google open-sourced TensorFlow in 2015 and Meta released PyTorch in 2016: everyone could build on top of the same tools and published models.
The graph (after Andrew Ng): traditional algorithms (logistic regression, SVMs) improve with more data and then level off. Neural networks keep improving, and the bigger the network, the more data it can use. That is why the three ingredients together mattered: big networks need big compute and big data. The graph is a conceptual sketch, not measured data.
TODO: VERIFY the IDC figures: some IDC editions give 1.2 ZB for 2010 and 59 ZB for 2020.
-->
