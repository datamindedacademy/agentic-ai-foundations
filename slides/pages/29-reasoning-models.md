---
tag: Timeline
outline: 30
timeline: reasoning
concepts: ['Reasoning']
---

# Reasoning models predict the next thinking step

<div v-click="1" class="shift">
<div class="sb"><span class="i-ph-text-aa-bold"></span><span><b>LLM</b> predicts the next word</span></div>
<svg viewBox="0 0 40 16" style="width: 2rem; height: 0.9rem; flex: none"><g style="fill:none;stroke:#080635;stroke-width:2"><line x1="2" y1="8" x2="36" y2="8"/><path d="M29 3 L37 8 L29 13"/></g></svg>
<div class="sb on"><span class="i-ph-brain-bold"></span><span><b>Reasoning model</b> predicts the next thinking step</span></div>
</div>

<div class="grid gap-6 mt-4 items-start" style="grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr)">
<div v-click="2">
<Chat>
<ChatMsg from="user" avatar="/avatars/person-6.png" name="Sofie">A bat and a ball cost $1.10. The bat costs $1 more than the ball. How much is the ball?</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" name="Thinking" thinking>The ball costs $0.10?</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" thinking>Check: $1.10 + $0.10 = $1.20. Too much ✗</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" thinking>Try again: ball = x, bat = x + 1, so x = 0.05</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" thinking>Check: $0.05 + $1.05 = $1.10 ✓</ChatMsg>
<ChatMsg from="bot" avatar="/avatars/bot.png" name="Assistant">The ball costs <b>$0.05</b>.</ChatMsg>
</Chat>
</div>
<div class="flex flex-col gap-3">
<div v-click="3" class="why"><span class="n">1</span><span><b>People asked for steps.</b> Many users prompted the model to "think step by step", because that gave better answers.</span></div>
<div v-click="4" class="why"><span class="n">2</span><span><b>Providers built it in with reinforcement learning</b>, like AlphaGo: thinking that leads to a right answer is rewarded.</span></div>
</div>
</div>

<style>
.shift { display: flex; align-items: center; gap: 0.6rem; }
.shift .sb { flex: 1; display: flex; align-items: center; gap: 0.5rem; padding: 0.45rem 0.8rem; border: 1.5px solid var(--dm-navy); border-radius: 10px; background: #fff; font-size: 0.9rem; color: var(--dm-navy); }
.shift .sb [class^="i-ph"] { font-size: 1.4rem; color: var(--dm-purple); flex: none; }
.shift .sb.on { border-color: var(--dm-purple); background: #f4f3ff; }
.why { display: flex; gap: 0.7rem; align-items: flex-start; padding: 0.7rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 0.9rem; line-height: 1.4; color: var(--dm-navy); }
.why .n { flex: none; display: inline-flex; width: 1.6rem; height: 1.6rem; align-items: center; justify-content: center; border-radius: 999px; background: var(--dm-purple); color: #fff; font-weight: 700; font-size: 0.85rem; }
</style>

<!--
An LLM predicts the next word. A reasoning model does the same thing one level up: it first predicts the next thinking step, writes out a chain of steps, and only then gives its answer.
Where did this come from? LLM providers saw that many people asked the model to work in steps: "think step by step", "first make a plan, then check your answer". That prompt trick (chain of thought) gave better answers on hard questions. So the providers built the thinking into the model itself.
The classic test: a bat and a ball cost $1.10 together, and the bat costs $1 more than the ball. The intuitive answer, 10 cents, is wrong. Read the thinking steps: the model makes the same first guess as most people, checks it, sees the total would be $1.20, tries again with algebra, finds 5 cents and checks that too. Guess, check, backtrack, check again. Only then does it answer. A model that answers straight away stops at the first guess.
How do models learn to think like this? With reinforcement learning, the same idea as AlphaGo earlier on the timeline. After pre-training, the model practises on problems with a checkable answer, such as maths and code. When the final answer is right, the way of thinking that led to it is rewarded. Nobody writes the thinking steps for it: the model learns by itself to break problems down, check its work and backtrack. OpenAI's o1 (September 2024) was the first; DeepSeek's R1 followed in January 2025.
It was a paradigm shift. Until then, models got better mainly by training bigger models on more data. Now there is a second lever: let the model think longer at answer time. A clear example is ARC-AGI-1, visual puzzles that are easy for people and were very hard for AI (ARC Prize, December 2024). GPT-4o solved about 5%. o1 reached about 32%. In December 2024 OpenAI's o3 scored 75.7% on the semi-private set at the low-compute setting, and 87.5% with a lot more compute.
Honest limit: the December 2024 o3 scores came from a preview version with a very large compute budget. The o3 model that was released in April 2025 scored lower in the ARC Prize retest.
VERIFY: GPT-4o 5% and o1 32% on ARC-AGI-1 (ARC Prize leaderboard), and the retest scores for the released o3.
The price: thinking tokens are billed at the same price as output tokens and they take time. A reasoning answer can take seconds to minutes and cost many times more than a direct answer. The reasoning_effort parameter of the API sets how much the model thinks.
Use reasoning for maths and logic, code and debugging, planning, long or conflicting documents and agents choosing their next step. Skip it for lookups, classification, extraction, translation and fast high-volume tasks, where it does not help and models can overthink.
-->
