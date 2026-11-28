<script setup lang="ts">
// Content slide as in the Dataminded template: optional section tag and Atlas pill (atlas: true) top-right, or a timeline strip (timeline: <milestone key>, see DmTimeline) instead of the tag, optional source line, page number and brandmark bottom-right.
// concepts: [..] shows the key concepts introduced on the slide as a callout top-right (DmConcepts), on an extra click after the slide's own clicks.
// A slide with a fixed `clicks:` count in its frontmatter must count that extra click too.
import { computed, onMounted, onUnmounted, ref } from 'vue'
import { useSlideContext } from '@slidev/client'
const props = defineProps<{ tag?: string, source?: string, timeline?: string, atlas?: boolean, agent?: 'refund' | 'analyst' | 'coding', concepts?: string[] }>()
const { $clicksContext } = useSlideContext()
const CONCEPTS_KEY = 'dm-concepts-callout'
const conceptsAt = ref<number | null>(null)
// The slide's v-clicks register while the slot mounts, before this hook runs; the callout takes the click after the last one.
onMounted(() => {
  if (!props.concepts?.length) return
  const at = Math.max(0, ...$clicksContext.maxMap.values()) + 1
  const info = $clicksContext.calculateSince(at)
  if (!info) return
  $clicksContext.register(CONCEPTS_KEY, info)
  conceptsAt.value = at
})
onUnmounted(() => $clicksContext.unregister(CONCEPTS_KEY))
const conceptsShown = computed(() => conceptsAt.value != null && $clicksContext.current >= conceptsAt.value)
const agentLabel = { refund: 'EXAMPLE · REFUND AGENT', analyst: 'EXAMPLE · ANALYST AGENT', coding: 'DATAMINDED · CODING BENCHMARK' }
</script>

<template>
  <div class="slidev-layout dm-default">
    <header class="dm-default-header" :class="{ 'has-timeline': timeline }">
      <DmTimeline v-if="timeline" :at="timeline" />
      <div v-if="atlas" class="dm-atlas-tag">IN PRACTICE · ATLAS</div>
      <div v-else-if="agent" class="dm-agent-tag">{{ agentLabel[agent] }}</div>
      <div v-if="tag && !timeline" class="dm-default-tag">{{ tag }}</div>
      <DmConcepts v-if="concepts?.length" :concepts="concepts" class="dm-default-concepts" :class="{ shown: conceptsShown, 'below-tag': !timeline && (tag || atlas || agent) }" />
    </header>
    <main class="dm-default-body"><slot /></main>
    <footer class="dm-default-footer">
      <div class="dm-default-source" v-if="source" v-html="'Source: ' + source" />
    </footer>
    <DmFooter page />
  </div>
</template>

<style scoped>
.dm-default { position: relative; padding: 1.6rem 3.2rem 2.4rem; overflow: hidden; }
.dm-default-header { position: relative; display: flex; justify-content: flex-end; align-items: center; gap: 0.8rem; min-height: 1.4rem; margin-bottom: 1.4rem; font-size: 0.95rem; }
/* The strip always leaves room on the right for the key concepts callout, so it has the same width on every slide. */
.dm-default-header.has-timeline { margin-bottom: 0.8rem; padding-right: 9rem; }
.dm-default-tag { font-size: 0.65rem; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.08em; }
.dm-default-body { position: relative; z-index: 1; }
.dm-default-footer {
  position: absolute; left: 3.2rem; right: 7rem; bottom: 0.9rem;
  display: flex; justify-content: flex-start; align-items: center; gap: 1.2rem;
  font-size: 0.6rem; color: var(--dm-muted);
}
.dm-default-source { max-width: 85%; }
/* Callout sits on top of the header, partly in the right margin, so the timeline strip keeps its width; hidden until its click. */
.dm-default-concepts { position: absolute; right: -1.6rem; top: -0.6rem; z-index: 2; opacity: 0; visibility: hidden; transition: opacity 0.3s ease, visibility 0.3s; }
.dm-default-concepts.shown { opacity: 1; visibility: visible; }
.dm-default-concepts.below-tag { top: 1.4rem; }
</style>
