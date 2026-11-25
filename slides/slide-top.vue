<script setup lang="ts">
// Review markers for the "Build your own agent" part: a coloured corner triangle per slide.
// Set `review: cut | edit | keep | new` (and optionally `reviewNote`) in a slide's frontmatter.
// Hidden in PDF exports. Delete the review part (and the frontmatter keys) once the review round is done.
// Also: a "you are here" box on an imported slide we can't edit (slide 82 reuses Stefan's 36):
// here: { label, top, left, width, height, click } in slide pixels (980 wide), shown from that click on.
const LABELS: Record<string, string> = { cut: 'CUT', edit: 'EDIT', keep: 'KEEP', new: 'NEW' }
// Hidden in the normal PDF export; shown in the reviewer PDF (VITE_REVIEW=1, see npm run pdf:review).
const printing = typeof window !== 'undefined' && /\/(print|export)\b/.test(window.location.pathname) && import.meta.env.VITE_REVIEW !== '1'
</script>

<template>
  <div v-if="$frontmatter?.here && $clicks >= ($frontmatter.here.click ?? 0)" class="here"
    :style="{ top: `${$frontmatter.here.top}px`, left: `${$frontmatter.here.left}px`, width: `${$frontmatter.here.width}px`, height: `${$frontmatter.here.height}px` }">
    <span>{{ $frontmatter.here.label }}</span>
  </div>
  <div v-if="LABELS[$frontmatter?.review] && !printing" class="rv" :class="$frontmatter.review">
    <div class="tri"><span>{{ LABELS[$frontmatter.review] }}</span></div>
    <div v-if="$frontmatter.reviewNote" class="note">{{ $frontmatter.reviewNote }}</div>
  </div>
</template>

<style scoped>
.here { position: absolute; z-index: 90; pointer-events: none; border: 2.5px solid #fc6b51; border-radius: 8px; }
.here span { position: absolute; left: 100%; top: 50%; transform: translate(0.5rem, -50%); white-space: nowrap; padding: 0.1rem 0.55rem; border-radius: 999px; background: #fc6b51; color: #fff; font: 700 0.8rem/1.3 'DM Sans', sans-serif; }
.rv { position: absolute; top: 0; left: 0; z-index: 100; pointer-events: none; }
.tri { position: absolute; top: 0; left: 0; width: 0; height: 0; border-style: solid; border-width: 5.2rem 5.2rem 0 0; }
.tri span { position: absolute; top: -4.25rem; left: 0.15rem; transform: rotate(-45deg); font: 800 0.95rem/1 'DM Sans', sans-serif; letter-spacing: 0.06em; color: #fff; width: 3.6rem; text-align: center; }
.cut .tri { border-color: #e5383b transparent transparent transparent; }
.edit .tri { border-color: #f5b700 transparent transparent transparent; }
.edit .tri span { color: #080635; }
.keep .tri { border-color: #4caf50 transparent transparent transparent; }
.new .tri { border-color: #2f6fed transparent transparent transparent; }
.note { position: absolute; top: 0.45rem; left: 5.6rem; width: max-content; max-width: 34rem; padding: 0.15rem 0.6rem; border-radius: 6px; font: 700 0.75rem/1.3 'DM Sans', sans-serif; color: #080635; }
.cut .note { background: #fde2e2; }
.edit .note { background: #fff1c2; }
.keep .note { background: #e2f4e3; }
.new .note { background: #dde8fd; }
</style>
