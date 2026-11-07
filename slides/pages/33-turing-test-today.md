---
tag: Timeline
outline: 33
timeline: turing2
source: 'Jones and Bergen, <a href="https://arxiv.org/abs/2503.23674">Large Language Models Pass the Turing Test</a> (2025). Diagram: Juan Alberto Sánchez Margallo (CC BY 2.5). Portrait: Elliott &amp; Fry (public domain)'
---

# 75 years later, LLMs pass the Turing test

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid gap-6 mt-2 items-start" style="grid-template-columns: 1fr 14rem">
<div>
<div class="mt-4 text-sm font-bold dm-muted">How often the interrogator picked this system as the human (5-minute chat, 3 parties)</div>

<div class="tt-chart mt-7">
<div class="tt-half"><span>50%: a coin flip</span></div>
<div class="tt-row"><div class="tt-name">GPT-4.5 <span class="dm-muted">with a human persona</span></div><div class="tt-track"><div class="tt-bar win" style="width: 73%"></div></div><div class="tt-val">73%</div></div>
<div class="tt-row"><div class="tt-name">Llama 3.1 405B <span class="dm-muted">with a human persona</span></div><div class="tt-track"><div class="tt-bar win" style="width: 56%"></div></div><div class="tt-val">56%</div></div>
<div class="tt-row"><div class="tt-name">ELIZA <span class="dm-muted">1966 chatbot</span></div><div class="tt-track"><div class="tt-bar" style="width: 23%"></div></div><div class="tt-val">23%</div></div>
<div class="tt-row"><div class="tt-name">GPT-4o <span class="dm-muted">no persona</span></div><div class="tt-track"><div class="tt-bar" style="width: 21%"></div></div><div class="tt-val">21%</div></div>
</div>

</div>
<div class="flex flex-col items-center gap-2">
<img src="/img/turing-test-diagram.png" class="w-full rounded-lg" style="border: 1px solid var(--dm-card-border)" alt="The Turing test: machine A and human B answer interrogator C in writing">
<div class="text-xs dm-muted text-center">The test, as Turing proposed it in 1950</div>
<div class="flex items-center gap-2 mt-1"><img src="/img/alan-turing.jpg" class="w-12 rounded-md" alt="Alan Turing"><div class="text-xs dm-muted">Alan Turing</div></div>
</div>
</div>

<div v-click="1" class="mt-4 p-3 rounded-xl text-center text-base font-bold" style="background: var(--dm-navy); color: #fff">The question has moved on: not "can it talk like a human?" but "can it do the work?"</div>

<style>
.tt-chart { position: relative; display: flex; flex-direction: column; gap: 0.6rem; }
.tt-row { display: grid; grid-template-columns: 12rem 1fr 3rem; align-items: center; gap: 0.8rem; font-size: 0.8rem; font-weight: 700; color: var(--dm-navy); }
.tt-track { height: 1.5rem; background: var(--dm-card); border-radius: 6px; }
.tt-bar { height: 100%; border-radius: 6px; background: var(--dm-lavender); }
.tt-bar.win { background: var(--dm-purple); }
.tt-val { text-align: right; }
.tt-half { position: absolute; top: -0.2rem; bottom: 0; left: calc(12rem + 0.8rem + (100% - 12rem - 3rem - 1.6rem) * 0.5); border-left: 2px dashed var(--dm-navy); z-index: 2; pointer-events: none; }
.tt-half span { position: absolute; top: -1rem; left: 0.3rem; font-size: 0.6rem; white-space: nowrap; color: var(--dm-navy); font-weight: 700; }
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
Back to where the timeline started. In 1950 Turing proposed the imitation game. In 2025 Cameron Jones and Benjamin Bergen (UC San Diego) ran the standard three-party version: an interrogator chats for five minutes with a human and a machine at the same time and has to say which one is the human.
GPT-4.5, prompted to behave like a humanlike persona, was picked as the human 73% of the time, more often than the real human it was compared with. Llama 3.1 405B, with the same persona prompt, scored 56%. The old baselines were far below: ELIZA, the 1966 chatbot, 23%, and GPT-4o without a persona, 21%. Without the persona prompt GPT-4.5 dropped to 36%.
So by Turing's own test, an LLM can pass as a human in a short chat. But the test measures behaviour, not understanding, and not whether the system is useful. Nobody asks a customer to chat for five minutes with the colleague that is going to do the work.
That is why the rest of the session is not about talking: it is about doing. Agents that use tools to do real work, which is where we go next.
VERIFY: figures taken from the paper's abstract and press coverage; check them against the paper (Jones and Bergen, 2025, also published in PNAS).
-->
