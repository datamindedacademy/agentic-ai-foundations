<script setup lang="ts">
// "You are here" box on an imported slide we can't edit (slide 86 reuses Stefan's 35):
// here: { label, top, left, width, height, click } in slide pixels (980 wide), shown from that click on.
</script>

<template>
  <div v-if="$frontmatter?.here && $clicks >= ($frontmatter.here.click ?? 0)" class="here"
    :style="{ top: `${$frontmatter.here.top}px`, left: `${$frontmatter.here.left}px`, width: `${$frontmatter.here.width}px`, height: `${$frontmatter.here.height}px` }">
    <span>{{ $frontmatter.here.label }}</span>
  </div>
</template>

<style scoped>
.here { position: absolute; z-index: 90; pointer-events: none; border: 2.5px solid #fc6b51; border-radius: 8px; }
.here span { position: absolute; left: 100%; top: 50%; transform: translate(0.5rem, -50%); white-space: nowrap; padding: 0.1rem 0.55rem; border-radius: 999px; background: #fc6b51; color: #fff; font: 700 0.8rem/1.3 'DM Sans', sans-serif; }
</style>
