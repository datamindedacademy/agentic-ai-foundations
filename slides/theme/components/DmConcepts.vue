<script setup lang="ts">
// Key concepts callout: a lightbulb label plus one pill per concept.
// Concepts stack vertically. The default layout shows it top-right on an extra last click (concepts: [...] frontmatter).
defineProps<{ concepts: string[] }>()
</script>

<template>
  <div class="dm-concepts">
    <span class="dm-concepts-lb"><span class="i-ph-lightbulb-filament-bold"></span>Key concept{{ concepts.length > 1 ? 's' : '' }}</span>
    <span v-for="c in concepts" :key="c" class="dm-concepts-pill">{{ c }}</span>
  </div>
</template>

<style scoped>
.dm-concepts { display: inline-flex; flex-direction: column; align-items: stretch; gap: 0.25rem; padding: 0.35rem 0.45rem 0.45rem; background: #fff; border: 1px solid var(--dm-card-border); border-radius: 12px; box-shadow: 0 2px 8px rgba(40, 30, 120, 0.12); white-space: nowrap; }
.dm-concepts-lb { display: inline-flex; align-items: center; justify-content: center; gap: 0.2rem; font-size: 0.6rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.08em; color: var(--dm-purple); }
.dm-concepts-lb [class^="i-ph"] { font-size: 0.95rem; }
.dm-concepts-pill { padding: 0.1rem 0.6rem; border-radius: 999px; background: var(--dm-navy); color: #fff; font-size: 0.7rem; font-weight: 700; line-height: 1.4; text-align: center; }
</style>
