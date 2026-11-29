<script setup lang="ts">
// Stefan's "Harness and agent" schema (slide 27), as a component so the lab can reuse
// the same picture and light up the part a step adds.
// hl: parts to highlight ('entry' | 'orchestration' | 'memory' | 'tools' | 'llm' | 'harness' | 'proxy')
// hide: parts to leave out ('tools' | 'memory'); gate: show a y/n gate on the tool call
// harnessLabel / agentLabel: rename the dashed groups (e.g. 'Claude Code')
// proxy: overlay the proxy on the harness-to-LLM arrow (string = its label)
const props = withDefaults(defineProps<{
  hl?: string[]
  hide?: string[]
  gate?: boolean
  entry?: string
  orchestration?: string
  memory?: string
  tools?: string
  llm?: string
  agentFrame?: boolean
  size?: 'md' | 'lg'
  harnessLabel?: string
  agentLabel?: string
  proxy?: boolean | string
}>(), {
  hl: () => [], hide: () => [], gate: false,
  entry: 'Entrypoint', orchestration: 'Orchestration', memory: 'Memory', tools: 'Tools', llm: 'LLM', agentFrame: true, size: 'md', harnessLabel: 'Harness', agentLabel: 'Agent', proxy: false,
})
const on = (p: string) => props.hl.includes(p)
const shown = (p: string) => !props.hide.includes(p)
</script>

<template>
  <div class="hs" :class="size">
    <div class="sn" :class="{ on: on('entry') }"><span class="i-ph-chat-circle-text-bold" /><span>{{ entry }}</span></div>
    <div class="arr"><div class="lbl">question</div><svg viewBox="0 0 70 30"><line x1="3" y1="9" x2="65" y2="9" /><path d="M57 4 L66 9 L57 14" /><line x1="5" y1="21" x2="67" y2="21" /><path d="M13 16 L4 21 L13 26" /></svg><div class="lbl">answer</div></div>
    <div class="grp agent" :class="{ noframe: !agentFrame }">
      <div v-if="agentFrame" class="frame"><div class="grp-lbl">{{ agentLabel }}</div></div>
      <div class="row">
        <div class="grp harness" :class="{ on: on('harness') }">
          <div class="frame"><div class="grp-lbl">{{ harnessLabel }}</div></div>
          <div class="col">
            <template v-if="shown('tools')">
              <div class="sn" :class="{ on: on('tools') }"><span class="i-ph-wrench-bold" /><span>{{ tools }}</span></div>
              <div class="varr">
                <span class="lbl">result</span>
                <svg viewBox="0 0 30 60"><line x1="9" y1="4" x2="9" y2="56" /><path d="M4 48 L9 57 L14 48" /><line x1="21" y1="56" x2="21" y2="4" /><path d="M16 12 L21 3 L26 12" /></svg>
                <span class="lbl">call</span>
                <span v-if="gate" class="gate" :class="{ on: on('gate') }">y/n?</span>
              </div>
            </template>
            <div class="sn" :class="{ on: on('orchestration') }"><span class="i-ph-flow-arrow-bold" /><span>{{ orchestration }}</span></div>
            <template v-if="shown('memory')">
              <div class="varr">
                <span class="lbl">store</span>
                <svg viewBox="0 0 30 60"><line x1="9" y1="4" x2="9" y2="56" /><path d="M4 48 L9 57 L14 48" /><line x1="21" y1="56" x2="21" y2="4" /><path d="M16 12 L21 3 L26 12" /></svg>
                <span class="lbl">load</span>
              </div>
              <div class="sn" :class="{ on: on('memory') }"><span class="i-ph-database-bold" /><span>{{ memory }}</span></div>
            </template>
          </div>
        </div>
        <div class="arr wire"><div v-if="proxy" class="proxy" :class="{ on: on('proxy') }"><span class="i-ph-eye-bold" />{{ proxy === true ? 'Proxy' : proxy }}</div><div class="lbl" :class="{ under: proxy }">context<template v-if="shown('tools')"><br>+ tools</template></div><svg viewBox="0 0 70 30"><line x1="3" y1="9" x2="65" y2="9" /><path d="M57 4 L66 9 L57 14" /><line x1="5" y1="21" x2="67" y2="21" /><path d="M13 16 L4 21 L13 26" /></svg><div class="lbl">answer<template v-if="shown('tools')"><br>or tool call</template></div></div>
        <div class="sn llm" :class="{ on: on('llm') }"><span class="i-ph-brain-bold" /><span>{{ llm }}</span></div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.hs { display: flex; align-items: center; justify-content: center; gap: 0.35rem; }
.row { display: flex; align-items: center; gap: 0.5rem; }
.col { display: flex; flex-direction: column; align-items: center; }
.sn { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.15rem; min-width: 7.5rem; height: 4.4rem; padding: 0 0.7rem; border: 1.5px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.95rem; font-weight: 700; color: var(--dm-navy); text-align: center; line-height: 1.15; }
.sn [class^="i-ph"] { font-size: 1.8rem; color: var(--dm-purple); }
.sn.llm { border-color: var(--dm-purple); }
.sn.on { border: 3px solid #fc6b51; background: #fff1ed; }
.arr { display: flex; flex-direction: column; align-items: center; }
.arr svg { width: 4rem; height: 1.6rem; }
.arr.wire { position: relative; }
.proxy { display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.3rem; padding: 0.3rem 0.7rem; border-radius: 10px; background: var(--dm-navy); color: #fff; font-size: 0.9rem; font-weight: 700; white-space: nowrap; }
.proxy [class^="i-ph"] { font-size: 1.3rem; color: var(--dm-lavender); }
.proxy.on { background: #fc6b51; }
.proxy.on [class^="i-ph"] { color: #fff; }
.hs.lg .proxy { font-size: 1.1rem; padding: 0.45rem 0.9rem; }
.varr { position: relative; display: flex; align-items: center; gap: 0.3rem; }
.varr svg { width: 1.4rem; height: 2.1rem; }
svg line, svg path { fill: none; stroke: #080635; stroke-width: 1.5; }
.lbl { white-space: nowrap; font-size: 0.8rem; color: var(--dm-muted); text-align: center; line-height: 1.2; }
.gate { position: absolute; left: calc(100% + 0.4rem); padding: 0.1rem 0.5rem; border-radius: 999px; border: 1.5px solid var(--dm-navy); background: #fff; font-size: 0.8rem; font-weight: 700; color: var(--dm-navy); white-space: nowrap; }
.gate.on { border: 2px solid #fc6b51; background: #fff1ed; }
.grp { position: relative; padding: 1.7rem 0.8rem 1rem; }
.grp.noframe { padding: 0; }
.grp > .frame { position: absolute; inset: 0; border: 2px dashed var(--dm-purple); border-radius: 14px; pointer-events: none; }
.grp.harness > .frame { border-color: var(--dm-navy); }
.grp.harness.on > .frame { border: 3px solid #fc6b51; background: rgba(252, 107, 81, 0.06); }
/* lg: the picture on its own slide, filling the width */
.hs.lg { gap: 0.6rem; }
.hs.lg .row { gap: 0.8rem; }
.hs.lg .sn { min-width: 11.5rem; height: 4.3rem; font-size: 1.25rem; gap: 0.25rem; border-width: 2px; }
.hs.lg .sn [class^="i-ph"] { font-size: 1.9rem; }
.hs.lg .sn.on { border-width: 3.5px; }
.hs.lg .lbl { font-size: 1rem; }
.hs.lg .arr svg { width: 6.5rem; height: 2rem; }
.hs.lg .varr svg { width: 1.5rem; height: 1.9rem; }
.hs.lg .gate { font-size: 1rem; padding: 0.15rem 0.6rem; }
.hs.lg .grp { padding: 1.8rem 1rem 0.6rem; }
.hs.lg .grp-lbl { font-size: 1.1rem; }
.grp-lbl { position: absolute; top: 0.3rem; left: 0.7rem; font-size: 0.9rem; font-weight: 700; color: var(--dm-purple); white-space: nowrap; }
.grp.harness .grp-lbl { color: var(--dm-navy); }
.grp.harness.on .grp-lbl { color: #fc6b51; }
</style>
