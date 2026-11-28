<script setup lang="ts">
// The week as one card per day: morning on top, afternoon below. Today (Monday) is navy, the capstone purple.
// Used on "The week" (slide 3) and "What's next this week" (intermezzo and wrap-up).
// `today` is the handwritten line under Monday morning: "you are here" at the start, "you built J5" later.
const props = withDefaults(defineProps<{ today?: string }>(), { today: 'you are here' })

const days = [
  { day: 'Mon', rot: -1.6, now: true, am: ['Agentic AI foundations', props.today], pm: ['Context engineering and RAG', 'what goes in'] },
  { day: 'Tue', rot: 1.2, am: ['Context engineering: MCP and skills', 'more tools'], pm: ['Talk to your data', 'your own data'] },
  { day: 'Wed', rot: -0.8, am: ['Agent evaluation', 'prove it works'], pm: ['Agents in production', 'run it for real'] },
  { day: 'Thu', rot: 1.5, am: ['Agentic SDLC', 'your team'], pm: ['Capstone', 'build it'], cap: 'pm' },
  { day: 'Fri', rot: -1.1, am: ['Capstone', 'ship it'], pm: ['Outlook and hot topics', 'what comes next'], cap: 'am' },
] as const
</script>

<template>
  <div class="wkc">
    <div v-for="d in days" :key="d.day" class="card" :class="{ now: 'now' in d }" :style="{ transform: `rotate(${d.rot}deg)` }">
      <div class="day">{{ d.day }}</div>
      <div v-for="slot in (['am', 'pm'] as const)" :key="slot" class="slot" :class="{ cap: 'cap' in d && d.cap === slot }">
        <div class="when">{{ slot === 'am' ? 'Morning' : 'Afternoon' }}</div>
        <div class="what">{{ d[slot][0] }}</div>
        <div class="hand">{{ d[slot][1] }}</div>
      </div>
    </div>
  </div>
</template>

<style scoped>
@import url('https://fonts.googleapis.com/css2?family=Caveat:wght@600;700&display=swap');
.wkc { display: grid; grid-template-columns: repeat(5, minmax(0, 1fr)); gap: 1.1rem; margin-top: 0.5rem; padding: 0 0.4rem; }
.card { display: flex; flex-direction: column; gap: 0.3rem; height: 20rem; padding: 0.8rem 0.8rem; background: #fff; border-radius: 18px; box-shadow: 0 8px 24px rgba(8, 6, 53, 0.12); }
.day { font-size: 1.6rem; font-weight: 700; line-height: 1; color: var(--dm-navy); margin-bottom: 0.2rem; }
.slot { flex: 1; display: flex; flex-direction: column; gap: 0.2rem; padding: 0.4rem 0.5rem; border-radius: 12px; }
.slot + .slot { border-top: 1px dashed var(--dm-card-border); border-top-left-radius: 0; border-top-right-radius: 0; }
.when { font-size: 0.8rem; font-weight: 700; color: var(--dm-muted); }
.what { font-size: 0.95rem; font-weight: 700; line-height: 1.2; color: var(--dm-navy); }
.hand { margin-top: auto; font-family: 'Caveat', cursive; font-size: 1.2rem; font-weight: 700; line-height: 1.05; color: var(--dm-purple); }
.slot.cap { background: var(--dm-purple); border-radius: 12px; border-top: none; }
.slot.cap .when { color: #e5e6ff; }
.slot.cap .what, .slot.cap .hand { color: #fff; }
.card.now { background: var(--dm-navy); }
.card.now .day, .card.now .what { color: #fff; }
.card.now .when { color: #cacdf9; }
.card.now .hand { color: var(--dm-lavender); }
.card.now .slot + .slot { border-top-color: rgba(255, 255, 255, 0.25); }
</style>
