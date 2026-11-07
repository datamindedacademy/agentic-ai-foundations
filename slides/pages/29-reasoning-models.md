---
tag: Timeline
outline: 29
timeline: reasoning
---

# Reasoning models think before they answer

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="rsn mt-1">
<div class="q">“A bat and a ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?”</div>
<div v-click class="row"><span class="lbl">Direct answer</span><span class="arrow">→</span><span class="ans bad"><span class="i-ph-x-circle-bold"></span> $0.10</span></div>
<div v-click class="row"><span class="lbl">Chain of thought (2022)<span class="sub">The prompt asks for the steps</span></span><span class="arrow">→</span><span class="steps"><b>Think step by step.</b> ball = x, bat = x + 1, 2x + 1 = 1.10, x = 0.05</span><span class="arrow">→</span><span class="ans good"><span class="i-ph-check-circle-bold"></span> $0.05</span></div>
<div v-click class="row"><span class="lbl">Reasoning model (2024)<span class="sub">Trained with reinforcement learning to think by itself</span></span><span class="arrow">→</span><span class="think">ball = x, bat = x + 1 · 2x + 1 = 1.10 · x = 0.05 · check: 0.05 + 1.05 = 1.10 ✓</span><span class="arrow">→</span><span class="ans good"><span class="i-ph-check-circle-bold"></span> $0.05</span></div>
<div v-click class="stmt">More thinking at answer time gives better answers, and costs time and output tokens.</div>
</div>

<style>
.tbc { position: absolute; top: -0.85rem; right: 0; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
.rsn { font-size: 0.78rem; }
.rsn .q { font-weight: 700; margin-bottom: 0.9rem; font-size: 0.9rem; }
.rsn .row { display: flex; align-items: center; gap: 0.6rem; margin-bottom: 0.9rem; }
.rsn .lbl { width: 10rem; font-weight: 700; flex-shrink: 0; }
.rsn .sub { display: block; font-weight: 400; font-size: 0.64rem; color: var(--dm-muted); margin-top: 0.1rem; }
.rsn .arrow { color: var(--dm-muted); }
.rsn .steps { font-size: 0.7rem; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.6rem; }
.rsn .think { font-family: monospace; font-size: 0.66rem; color: var(--dm-muted); background: var(--dm-card); border: 1px dashed var(--dm-card-border); border-radius: 8px; padding: 0.35rem 0.6rem; }
.rsn .ans { display: inline-flex; align-items: center; gap: 0.3rem; font-weight: 700; padding: 0.2rem 0.6rem; border-radius: 8px; white-space: nowrap; }
.rsn .bad { background: #fde8e8; color: #b42318; }
.rsn .good { background: #e3f6ea; color: #157f3c; }
.rsn .stmt { margin-top: 1.4rem; padding: 0.8rem 1.1rem; background: var(--dm-navy); color: #fff; border-radius: 12px; font-size: 0.95rem; font-weight: 700; }
</style>

<!--
A classic test: a bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. How much is the ball? The intuitive answer, 10 cents, is wrong: then the total would be $1.20. The right answer is 5 cents. A model that answers straight away makes the same mistake as many people.
Step 1, chain of thought (2022). Researchers at Google found that a model answers harder questions better if the prompt asks it to write out the steps first ("let's think step by step") or shows an example with steps. The model writes its steps in the answer, one token at a time, and every step becomes input for the next. The model is the same, the prompt does the work. This is also called chaining the thoughts.
Step 2, reasoning models (2024). OpenAI's o1 (September 2024) and DeepSeek's R1 (January 2025) are trained to do this by themselves. After pre-training, the model gets reinforcement learning on problems with a checkable answer, such as maths and code (the same idea as AlphaGo, earlier on the timeline). When the final answer is right, the way of thinking that led to it is rewarded. The model learns to break problems down, check its work and backtrack. It writes a long chain of hidden thinking tokens before the answer. The user sees a summary or nothing.
The difference in one line: with chain of thought the user asks for the steps, a reasoning model has learned to take them.
More thinking gives better answers on hard problems: performance grows with the compute spent at answer time, not only during training. The reasoning_effort parameter of the API sets how much (none, minimal, low, medium, high, xhigh or max; Anthropic and Google offer the same under other names). Not every model supports every value.
VERIFY: that Anthropic and Google offer the same under other names.
The price: thinking tokens are billed as output and take time. A reasoning answer can take seconds to minutes and cost many times more than a direct answer.
Use it for maths and logic, code and debugging, planning, long or conflicting documents and agents choosing their next step. Skip it for lookups, classification, extraction, translation and fast high-volume tasks, where it does not help and models can overthink.
TODO: The group will share resources on reasoning models. VERIFY that "chaining" in the review notes means chain of thought; if prompt chaining (several calls in a row) was meant, add it as a row.
-->
