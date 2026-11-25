<script setup lang="ts">
// Content slide as in the Dataminded template: optional section tag and Atlas pill (atlas: true) top-right, or a timeline strip (timeline: <milestone key>, see DmTimeline) instead of the tag, optional source line, page number and brandmark bottom-right.
// concepts: [..] shows the key concepts introduced on the slide as pills at the bottom left, before the source line.
defineProps<{ tag?: string, source?: string, timeline?: string, atlas?: boolean, agent?: 'refund' | 'analyst' | 'coding', concepts?: string[] }>()
const agentLabel = { refund: 'EXAMPLE · REFUND AGENT', analyst: 'EXAMPLE · ANALYST AGENT', coding: 'DATAMINDED · CODING BENCHMARK' }
</script>

<template>
  <div class="slidev-layout dm-default">
    <header class="dm-default-header" :class="{ 'has-timeline': timeline }">
      <DmTimeline v-if="timeline" :at="timeline" />
      <div v-if="atlas" class="dm-atlas-tag">IN PRACTICE · ATLAS</div>
      <div v-else-if="agent" class="dm-agent-tag">{{ agentLabel[agent] }}</div>
      <div v-if="tag && !timeline" class="dm-default-tag">{{ tag }}</div>
    </header>
    <main class="dm-default-body"><slot /></main>
    <footer class="dm-default-footer">
      <div v-if="concepts?.length" class="dm-concepts">
        <span class="dm-concepts-lb"><span class="i-ph-lightbulb-filament-bold"></span>Key concept{{ concepts.length > 1 ? 's' : '' }}</span>
        <span v-for="c in concepts" :key="c" class="dm-concepts-pill">{{ c }}</span>
      </div>
      <div class="dm-default-source" v-if="source" v-html="'Source: ' + source" />
    </footer>
    <DmFooter page />
  </div>
</template>

<style scoped>
.dm-default { position: relative; padding: 1.6rem 3.2rem 2.4rem; overflow: hidden; }
.dm-default-header { display: flex; justify-content: flex-end; align-items: center; gap: 0.8rem; min-height: 1.4rem; margin-bottom: 1.4rem; font-size: 0.95rem; }
.dm-default-header.has-timeline { margin-bottom: 0.8rem; }
.dm-default-tag { font-size: 0.65rem; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.08em; }
.dm-default-body { position: relative; z-index: 1; }
.dm-default-footer {
  position: absolute; left: 3.2rem; right: 7rem; bottom: 0.9rem;
  display: flex; justify-content: flex-start; align-items: center; gap: 1.2rem;
  font-size: 0.6rem; color: var(--dm-muted);
}
.dm-default-source { max-width: 85%; }
.dm-concepts { display: flex; align-items: center; gap: 0.35rem; flex: none; }
.dm-concepts-lb { display: inline-flex; align-items: center; gap: 0.2rem; font-size: 0.6rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: var(--dm-purple); }
.dm-concepts-lb [class^="i-ph"] { font-size: 0.95rem; }
.dm-concepts-pill { padding: 0.1rem 0.6rem; border-radius: 999px; background: var(--dm-navy); color: #fff; font-size: 0.7rem; font-weight: 700; white-space: nowrap; }
</style>
