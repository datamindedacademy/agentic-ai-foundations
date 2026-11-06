<script setup lang="ts">
// Timeline strip for the top of a slide. `at` is the key of the current milestone.
// Milestones up to and including `at` are shown, later ones stay invisible but keep their place,
// so the strip grows from slide to slide and nothing moves.
import { computed } from 'vue'

const props = defineProps<{ at: string }>()

const milestones = [
  { key: 'turing', year: '1950', label: 'Turing test' },
  { key: 'perceptron', year: '1958', label: 'Perceptron' },
  { key: 'deepblue', year: '1997', label: 'Deep Blue' },
  { key: 'cnn', year: '1998', label: 'CNN' },
  { key: 'boom', year: '2012', label: 'AI boom' },
  { key: 'alphago', year: '2016', label: 'AlphaGo' },
  { key: 'transformer', year: '2017', label: 'Transformer' },
  { key: 'gpt3', year: '2020', label: 'GPT-3' },
  { key: 'specialised', year: '2021', label: 'Specialised' },
  { key: 'chatgpt', year: '2022', label: 'ChatGPT' },
  { key: 'models', year: '2023', label: 'Model choice' },
  { key: 'tools', year: '2023', label: 'Tools' },
  { key: 'reasoning', year: '2024', label: 'Reasoning' },
  { key: 'mcp', year: '2024', label: 'MCP' },
  { key: 'agents', year: '2025', label: 'Agents' },
]

const current = computed(() => Math.max(0, milestones.findIndex(m => m.key === props.at)))
const progress = computed(() => ((current.value + 0.5) / milestones.length) * 100)
</script>

<template>
  <div class="dm-tl">
    <div class="dm-tl-line"><div class="dm-tl-done" :style="{ width: progress + '%' }" /></div>
    <div class="dm-tl-row">
      <div
        v-for="(m, i) in milestones" :key="m.key"
        class="dm-tl-item"
        :class="{ hidden: i > current, now: i === current }"
      >
        <span class="dm-tl-dot" />
        <span class="dm-tl-year">{{ m.year }}</span>
        <span class="dm-tl-label">{{ m.label }}</span>
      </div>
    </div>
  </div>
</template>

<style scoped>
.dm-tl { position: relative; flex: 1; height: 2.1rem; }
.dm-tl-line { position: absolute; left: 0; right: 0; top: 0.28rem; height: 2px; background: var(--dm-card-border); border-radius: 2px; }
.dm-tl-done { height: 100%; background: var(--dm-lavender); border-radius: 2px; }
.dm-tl-row { position: relative; display: flex; }
.dm-tl-item { flex: 1; display: flex; flex-direction: column; align-items: center; text-align: center; line-height: 1.15; color: var(--dm-muted); }
.dm-tl-item.hidden { visibility: hidden; }
.dm-tl-dot { width: 0.5rem; height: 0.5rem; border-radius: 50%; background: var(--dm-lavender); margin-bottom: 0.2rem; }
.dm-tl-year { font-size: 0.5rem; font-weight: 700; }
.dm-tl-label { font-size: 0.5rem; }
.dm-tl-item.now { color: var(--dm-purple); }
.dm-tl-item.now .dm-tl-dot { background: var(--dm-purple); box-shadow: 0 0 0 3px var(--dm-card-border); }
.dm-tl-item.now .dm-tl-year, .dm-tl-item.now .dm-tl-label { font-weight: 700; }
</style>
