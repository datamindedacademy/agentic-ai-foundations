<script setup lang="ts">
// Approximation of the Dataminded wordmark. Replace with the official SVG when available.
defineProps<{ light?: boolean }>()
</script>

<template>
  <div class="dm-logo" :class="{ light }">
    <svg viewBox="0 0 24 24" width="1.15em" height="1.15em" aria-hidden="true">
      <path d="M11 2 L1 12 L11 22 L14.2 18.8 L7.4 12 L14.2 5.2 Z" :fill="light ? '#ffffff' : '#543edc'" />
      <path d="M16.5 7 L21.5 12 L16.5 17 L11.5 12 Z" :fill="light ? '#cacdf9' : '#080635'" />
    </svg>
    <span>dataminded</span>
  </div>
</template>

<style scoped>
.dm-logo {
  display: inline-flex;
  align-items: center;
  gap: 0.35em;
  font-family: 'DM Sans', Arial, sans-serif;
  font-weight: 500;
  letter-spacing: -0.01em;
  color: #080635;
}
.dm-logo.light { color: #fff; }
</style>
