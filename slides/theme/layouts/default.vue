<script setup lang="ts">
// Content slide: logo top-left, optional section tag top-right, optional source line, page number.
defineProps<{ tag?: string, source?: string }>()
</script>

<template>
  <div class="slidev-layout dm-default">
    <DmWaves class="dm-default-waves" />
    <header class="dm-default-header">
      <DmLogo />
      <div v-if="tag" class="dm-default-tag">{{ tag }}</div>
    </header>
    <main class="dm-default-body"><slot /></main>
    <footer class="dm-default-footer">
      <div class="dm-default-source" v-if="source" v-html="'Source: ' + source" />
      <div class="dm-default-page">{{ $slidev.nav.currentPage }}</div>
    </footer>
  </div>
</template>

<style scoped>
.dm-default { position: relative; padding: 1.6rem 3.2rem 2.4rem; overflow: hidden; }
.dm-default-waves { position: absolute; left: 0; bottom: 0; width: 10rem; height: 13rem; }
.dm-default-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.4rem; font-size: 0.95rem; }
.dm-default-tag { font-size: 0.65rem; color: var(--dm-muted); text-transform: uppercase; letter-spacing: 0.08em; }
.dm-default-body { position: relative; z-index: 1; }
.dm-default-footer {
  position: absolute; left: 3.2rem; right: 2rem; bottom: 0.9rem;
  display: flex; justify-content: space-between; align-items: flex-end;
  font-size: 0.6rem; color: var(--dm-muted);
}
.dm-default-source { max-width: 85%; }
.dm-default-page { margin-left: auto; }
</style>
