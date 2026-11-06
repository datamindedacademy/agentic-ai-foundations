---
tag: The LLM
outline: 24
---


# Reasoning

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div v-click="1" class="rsn mt-1">
<div class="q">“A bat and a ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?”</div>
<div class="row"><span class="lbl">Direct answer</span><span class="arrow">→</span><span class="ans bad"><span class="i-ph-x-circle-bold"></span> $0.10</span></div>
<div class="row"><span class="lbl">Reasoning model</span><span class="arrow">→</span><span class="think">ball = x, bat = x + 1 · 2x + 1 = 1.10 · x = 0.05 · check: 0.05 + 1.05 = 1.10 ✓</span><span class="arrow">→</span><span class="ans good"><span class="i-ph-check-circle-bold"></span> $0.05</span></div>
<div class="text-xs dm-muted" style="margin-left: 9.4rem">hidden thinking tokens, billed as output</div>
</div>

<div v-click="2" class="grid grid-cols-3 gap-4 mt-3">
<Card icon="i-ph-graduation-cap-bold" title="How it learned">Reinforcement learning on maths and code with checkable answers rewards the thinking that leads to the right answer.</Card>
<Card icon="i-ph-check-bold" title="Use for">Maths and logic, code and debugging, planning, long documents, agents choosing the next step.</Card>
<Card icon="i-ph-prohibit-bold" title="Skip for">Lookups, classification, extraction, translation, fast high-volume tasks.</Card>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<style>
.rsn { font-size: 0.78rem; }
.rsn .q { font-weight: 700; margin-bottom: 0.5rem; }
.rsn .row { display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.4rem; }
.rsn .lbl { width: 8rem; font-weight: 700; flex-shrink: 0; }
.rsn .arrow { color: var(--dm-muted); }
.rsn .think { font-family: monospace; font-size: 0.66rem; color: var(--dm-muted); background: var(--dm-card); border: 1px dashed var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.6rem; }
.rsn .ans { display: inline-flex; align-items: center; gap: 0.3rem; font-weight: 700; padding: 0.2rem 0.6rem; border-radius: 8px; white-space: nowrap; }
.rsn .bad { background: #fde8e8; color: #b42318; }
.rsn .good { background: #e3f6ea; color: #157f3c; }
</style>

<!--
A classic test: a bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. How much is the ball? The intuitive answer is 10 cents, and it is wrong: then the bat would cost $1.10 and the total $1.20. The right answer is 5 cents. Many people, and a model that answers straight away, give the fast wrong answer.
Under the hood a reasoning model is still the same token generator. The difference: before the answer, it generates a long chain of thought. It writes out the steps, tries an approach, checks it, notices a mistake and corrects itself. Only then does it write the answer. These thinking tokens are usually hidden from the user or shown as a summary.
How it learned this: after pre-training, the model is trained with reinforcement learning on problems with a checkable answer, such as maths and code. Every time the final answer is right, the way of thinking that led to it is rewarded. The model learns by itself to break problems down, to check and to backtrack. OpenAI showed this with o1 (September 2024); DeepSeek published the method openly with R1 (January 2025).
More thinking gives better answers on hard problems: performance grows with the amount of compute spent at answer time, not only during training. That is what reasoning_effort controls (slide 22).
The price: thinking tokens are billed as output tokens and take time. A reasoning answer can take seconds to minutes and cost many times more than a direct answer.
Use it for: maths and logic, code and debugging, planning, analysing long or conflicting documents, and agents that have to decide the next step. Skip it for: lookups, classification, extraction, translation, small talk and anything that has to be fast and cheap at high volume. On simple tasks more thinking does not help, and models can even overthink.
-->
