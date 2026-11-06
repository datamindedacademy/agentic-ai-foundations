---
tag: Timeline
outline: 8
timeline: turing
source: 'Turing, <a href="https://academic.oup.com/mind/article/LIX/236/433/986238">Computing Machinery and Intelligence</a> (Mind, 1950); <a href="https://en.wikipedia.org/wiki/Turing_test">Turing test</a> (Wikipedia)'
---

# Turing asked whether a machine can pass as a human

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid grid-cols-12 gap-4 mt-4 items-center" style="height: 15rem">
<div class="col-span-2 flex flex-col items-center gap-2">
<div class="w-20 h-20 rounded-full flex items-center justify-center" style="background: var(--dm-card); border: 2px solid var(--dm-purple)"><span class="i-ph-user-bold text-4xl" style="color: var(--dm-purple)"></span></div>
<div class="text-sm font-bold">Interrogator</div>
</div>
<div class="col-span-7 h-full rounded-xl p-4 flex flex-col justify-center gap-3" style="border: 2px dashed var(--dm-lavender); background: #fbfbff">
<div class="text-xs font-bold dm-muted text-center">Written chat through a screen</div>
<div v-click="1" class="self-start max-w-[75%] p-3 rounded-xl text-sm" style="background: var(--dm-card); border: 1px solid var(--dm-card-border)"><span class="text-xs font-bold dm-accent">Interrogator</span><br>"Please write me a sonnet on the subject of the Forth Bridge."</div>
<div v-click="1" class="self-end max-w-[75%] p-3 rounded-xl text-sm" style="background: var(--dm-lavender)"><span class="text-xs font-bold dm-accent">B</span><br>"Count me out on this one. I never could write poetry."</div>
</div>
<div class="col-span-3 flex flex-col items-center gap-5">
<div class="flex items-center gap-3 w-full"><div class="w-16 h-16 rounded-xl flex items-center justify-center text-2xl font-bold" style="background: var(--dm-card); border: 2px solid var(--dm-card-border)"><span v-click.hide="1">A</span><span v-click="1" class="absolute i-ph-user-bold text-3xl" style="color: var(--dm-navy)"></span></div><div class="text-xs dm-muted"><span v-click="1">Human</span></div></div>
<div class="flex items-center gap-3 w-full"><div class="w-16 h-16 rounded-xl flex items-center justify-center text-2xl font-bold" style="background: var(--dm-card); border: 2px solid var(--dm-card-border)"><span v-click.hide="1">B</span><span v-click="1" class="absolute i-ph-robot-bold text-3xl" style="color: var(--dm-purple)"></span></div><div class="text-xs dm-muted"><span v-click="1">Machine</span></div></div>
</div>
</div>

<div v-click="2" class="mt-10 p-3 rounded-xl text-center text-base font-bold" style="background: var(--dm-navy); color: #fff">If the interrogator cannot tell which is the machine, the machine passes.</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
1950: Alan Turing publishes "Computing Machinery and Intelligence" and opens with the question "Can machines think?". Instead of arguing about what thinking is, he replaces the question with a game.
The imitation game, now called the Turing test: an interrogator chats in writing with two hidden parties, a human and a machine, and has to tell which is which. If the interrogator cannot, the machine passes.
Turing's own example question: "Please write me a sonnet on the subject of the Forth Bridge." The machine in his paper answers "Count me out on this one. I never could write poetry."
The test measures behaviour, not understanding. Keep that in mind when we get to ChatGPT. In 1956 the Dartmouth workshop gives the field its name: artificial intelligence.
TODO: The group will share resources on the Turing test.
VERIFY: the sonnet exchange against the paper.
-->
