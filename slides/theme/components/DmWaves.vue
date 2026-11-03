<script setup lang="ts">
// Thin line-art waves used as corner decoration, as in the Dataminded template.
const props = withDefaults(defineProps<{ light?: boolean, lines?: number }>(), { lines: 28 })
const paths = Array.from({ length: props.lines }, (_, i) => {
  const t = i / props.lines
  const x0 = -20 + t * 60
  return `M ${x0} 320 C ${40 + t * 90} ${210 - t * 40}, ${10 + t * 40} ${120 - t * 30}, ${110 + t * 110} ${20 + t * 10}`
})
</script>

<template>
  <svg class="dm-waves" viewBox="0 0 240 320" preserveAspectRatio="none" aria-hidden="true">
    <path
      v-for="(d, i) in paths"
      :key="i"
      :d="d"
      :style="{ fill: 'none', stroke: light ? 'rgba(202, 205, 249, 0.45)' : 'rgba(169, 156, 240, 0.6)', strokeWidth: '0.9px' }"
    />
  </svg>
</template>

<style scoped>
.dm-waves { pointer-events: none; }
</style>
