---
outline: 82
tag: Wrap-up
source: 'Week schedule: see "The week" (slide 2), still to be checked'
review: edit
reviewNote: "Jonny: day cards as in the bootcamp visual, morning and afternoon, with today's links"
---

# What's next this week

<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap">

<div class="wkc">
<div v-for="(d, i) in [
  { day: 'Mon', rot: -1.6, now: true, am: ['Agentic AI foundations', 'you built J5'], pm: ['Context engineering and RAG', 'what goes in'] },
  { day: 'Tue', rot: 1.2, am: ['Context engineering: MCP and skills', 'more tools'], pm: ['Talk to your data', 'your own data'] },
  { day: 'Wed', rot: -0.8, am: ['Agent evaluation', 'prove it works'], pm: ['Agents in production', 'run it for real'] },
  { day: 'Thu', rot: 1.5, am: ['Agentic SDLC', 'your team'], pm: ['Capstone', 'build it'], cap: 'pm' },
  { day: 'Fri', rot: -1.1, am: ['Capstone', 'ship it'], pm: ['Outlook and hot topics', 'what comes next'], cap: 'am' },
]" :key="d.day" class="card" :class="{ now: d.now }" :style="{ transform: `rotate(${d.rot}deg)` }">
<div class="day">{{ d.day }}</div>
<div v-for="slot in ['am', 'pm']" :key="slot" class="slot" :class="{ cap: d.cap === slot }">
<div class="when">{{ slot === 'am' ? 'Morning' : 'Afternoon' }}</div>
<div class="what">{{ d[slot][0] }}</div>
<div class="hand">{{ d[slot][1] }}</div>
</div>
</div>
</div>

<style>
.wkc { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 1.1rem; margin-top: 0.5rem; padding: 0 0.4rem; }
.wkc .card { display: flex; flex-direction: column; gap: 0.3rem; height: 20rem; padding: 0.8rem 0.8rem; background: #fff; border-radius: 18px; box-shadow: 0 8px 24px rgba(8, 6, 53, 0.12); }
.wkc .day { font-size: 1.6rem; font-weight: 700; line-height: 1; color: var(--dm-navy); margin-bottom: 0.2rem; }
.wkc .slot { flex: 1; display: flex; flex-direction: column; gap: 0.2rem; padding: 0.4rem 0.5rem; border-radius: 12px; }
.wkc .slot + .slot { border-top: 1px dashed var(--dm-card-border); border-top-left-radius: 0; border-top-right-radius: 0; }
.wkc .when { font-size: 0.8rem; font-weight: 700; color: var(--dm-muted); }
.wkc .what { font-size: 0.95rem; font-weight: 700; line-height: 1.2; color: var(--dm-navy); }
.wkc .hand { margin-top: auto; font-family: 'Caveat', cursive; font-size: 1.2rem; font-weight: 700; line-height: 1.05; color: var(--dm-purple); }
.wkc .slot.cap { background: var(--dm-purple); border-radius: 12px; border-top: none; }
.wkc .slot.cap .when { color: #e5e6ff; }
.wkc .slot.cap .what, .wkc .slot.cap .hand { color: #fff; }
.wkc .card.now { background: var(--dm-navy); }
.wkc .card.now .day, .wkc .card.now .what { color: #fff; }
.wkc .card.now .when { color: #cacdf9; }
.wkc .card.now .hand { color: var(--dm-lavender); }
.wkc .card.now .slot + .slot { border-top-color: rgba(255, 255, 255, 0.25); }
</style>

<!--
One card per day, morning on top, afternoon below; today is the navy card, the capstone is purple. The handwritten line is the one-line promise of each slot. Where today comes back during the week. Context engineering (Monday afternoon and Tuesday morning): what goes into those 65,741 characters, and how you choose what the model sees. Talk to your data (Tuesday afternoon): a tool over your own data, like extra E02. Agent evaluation (Wednesday morning): C05's mini eval, done properly. Agents in production (Wednesday afternoon): the proxy view at scale, with tracing, cost and guardrails. Agentic SDLC (Thursday morning): coding agents like Claude Code in a real team. And the capstone (Thursday afternoon and Friday morning): you build your own agent for real, this time starting from a framework.

VERIFY: the slots follow Stefan's week slide (slide 2), which is still marked "to be checked".
-->
