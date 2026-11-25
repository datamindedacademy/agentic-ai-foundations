<script setup lang="ts">
// A small badge that calls back to the perceptron slide: "this network is built from perceptrons".
// Same glyph as the perceptron slide (inputs, weights, Σ). Position it with class/style from the slide.
withDefaults(defineProps<{ label?: string }>(), { label: 'built from perceptrons (1958)' })
</script>

<template>
  <span class="ptag">
    <svg viewBox="0 0 44 28" class="ptag-glyph" aria-hidden="true">
      <g style="stroke: #543EDC; stroke-width: 1.6">
        <line x1="6" y1="5" x2="30" y2="14" /><line x1="6" y1="14" x2="30" y2="14" /><line x1="6" y1="23" x2="30" y2="14" />
      </g>
      <g style="fill: #fff; stroke: #543EDC; stroke-width: 1.6">
        <circle cx="6" cy="5" r="3.2" /><circle cx="6" cy="14" r="3.2" /><circle cx="6" cy="23" r="3.2" />
      </g>
      <circle cx="32" cy="14" r="9" style="fill: #543EDC" />
      <text x="32" y="18.5" text-anchor="middle" style="fill: #fff; font-size: 12px; font-weight: 700">Σ</text>
    </svg>
    <span>{{ label }}</span>
  </span>
</template>

<style scoped>
.ptag { display: inline-flex; align-items: center; gap: 0.35rem; padding: 0.15rem 0.6rem 0.15rem 0.35rem; border-radius: 999px; background: #fff; border: 1.5px solid var(--dm-purple); color: var(--dm-purple); font-size: 0.68rem; font-weight: 700; line-height: 1.2; white-space: nowrap; box-shadow: 0 1px 3px rgba(8, 6, 53, 0.12); }
.ptag-glyph { width: 1.9rem; height: 1.2rem; flex: none; }
</style>
