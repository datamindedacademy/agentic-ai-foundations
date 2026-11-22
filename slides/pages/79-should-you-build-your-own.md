---
outline: 79
tag: Wrap-up
review: new
reviewNote: Closing message from the review - "don't, except to learn"
---

# Should you build <span class="dm-accent">your own</span>?

<div class="grid grid-cols-3 gap-4 mt-6 syb">
<div class="c"><div class="hd"><span class="i-ph-x-circle-bold"></span>Usually not</div>A coding agent, a chat assistant, an agent on your docs: a product or framework already does it, and keeps up.</div>
<div v-click="1" class="c"><div class="hd"><span class="i-ph-graduation-cap-bold"></span>To learn: yes</div>After today you know what every product does for you, and what it hides.</div>
<div v-click="2" class="c navy"><div class="hd"><span class="i-ph-question-bold"></span>When would you?</div>A narrow task, your own tools, tight control over what goes to the model. Then start from a framework.</div>
</div>

<p v-click="2" class="mt-6 text-center more">More on frameworks later this week.</p>

<style>
.syb .c { padding: 0.9rem 1rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 12px; font-size: 1.05rem; line-height: 1.4; color: var(--dm-muted); }
.syb .hd { display: flex; align-items: center; gap: 0.5rem; font-size: 1.25rem; font-weight: 700; color: var(--dm-navy); margin-bottom: 0.4rem; }
.syb .hd [class^="i-ph"] { font-size: 1.6rem; color: var(--dm-purple); }
.syb .navy { background: var(--dm-navy); border-color: var(--dm-navy); color: #e5e6ff; }
.syb .navy .hd { color: #fff; }
.syb .navy .hd [class^="i-ph"] { color: var(--dm-lavender); }
.more { font-size: 1.1rem; font-weight: 700; color: var(--dm-purple); }
</style>

<!--
The message the reviewers asked for at the end. Should you build your own agent? Usually not: for a coding agent, a chat assistant or an agent over your documents, a product or a framework already does it and keeps up with the models. To learn: yes, and that's what today was for. Now you know what every product does for you and what it hides. Ask the room first: when would you actually build one? Answers to steer towards: a narrow, specialised task; your own tools; tight control over what goes to the model (cost, privacy, a small local model). Even then, start from a framework rather than from zero: that's the frameworks session later this week.

TODO: Name the exact frameworks session and day from the week schedule.
-->
