<script setup lang="ts">
// The agent flow, built up step by step.
// step 1: chat loop (J5 v0) · 2: + a tool call (v1) · 3: + ask y/n (v1) · 4: + a tool table (v2)
// The part a step adds is drawn in coral with a "new" tag, unless highlight is false.
const props = withDefaults(defineProps<{ step?: number; highlight?: boolean }>(), { step: 4, highlight: true })
const isNew = (s: number) => props.highlight && props.step === s && s > 1
</script>

<template>
  <svg viewBox="0 0 900 380" class="agent-flow w-full">
    <defs>
      <marker id="af-n" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#080635" /></marker>
      <marker id="af-c" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#fc6b51" /></marker>
      <marker id="af-p" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#543edc" /></marker>
      <marker id="af-g" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#8a88a8" /></marker>
    </defs>

    <!-- the chat loop: always there -->
    <rect x="10" y="166" width="150" height="68" rx="34" fill="#080635" />
    <text x="85" y="195" class="b w" text-anchor="middle"><tspan x="85">You type</tspan><tspan x="85" dy="19">a message</tspan></text>
    <path d="M160,200 L195,200" class="ln" marker-end="url(#af-n)" />

    <rect x="198" y="156" width="212" height="88" rx="12" class="box" />
    <text x="304" y="192" class="b" text-anchor="middle">Send the whole history</text>
    <text x="304" y="216" class="s" text-anchor="middle">+ system prompt<tspan v-if="step >= 2" :class="{ nw: isNew(2) }"> + tools</tspan></text>
    <path d="M410,200 L443,200" class="ln" marker-end="url(#af-n)" />

    <rect x="446" y="166" width="150" height="68" rx="12" class="box" stroke="#543edc" />
    <text x="521" y="206" class="b" text-anchor="middle">Model answers</text>

    <rect x="624" y="308" width="180" height="58" rx="29" fill="#543edc" />
    <text x="714" y="332" class="b w" text-anchor="middle"><tspan x="714">Show the answer,</tspan><tspan x="714" dy="19">wait for you</tspan></text>
    <path d="M624,337 L85,337 L85,240" class="back" marker-end="url(#af-g)" />
    <text x="360" y="362" class="s g" text-anchor="middle">next message: back to the top</text>

    <!-- step 1: the model's answer goes straight to you -->
    <path v-if="step === 1" d="M596,200 L714,200 L714,304" class="ln p" marker-end="url(#af-p)" />

    <!-- step 2: the model can ask for a tool -->
    <g v-if="step >= 2" :class="{ new: isNew(2) }">
      <path d="M596,200 L631,200" class="ln" marker-end="url(#af-n)" />
      <polygon points="634,200 714,136 794,200 714,264" fill="#080635" class="hl" />
      <text x="714" y="196" class="b w" text-anchor="middle"><tspan x="714">Asks for</tspan><tspan x="714" dy="19">a tool?</tspan></text>
      <path d="M714,264 L714,304" class="ln p" marker-end="url(#af-p)" />
      <text x="726" y="288" class="b pc">no</text>
      <text x="754" y="288" class="s pc mono">end_turn</text>
      <path :d="step >= 3 ? 'M714,136 L714,62 L696,62' : 'M714,136 L714,62 L544,62'" class="ln c" marker-end="url(#af-c)" />
      <text x="726" y="102" class="b cc">yes</text>
      <text x="726" y="122" class="s cc mono">tool_use</text>
      <path d="M330,62 L304,62 L304,152" class="ln c" marker-end="url(#af-c)" />
    </g>
    <g v-if="step >= 2" :class="{ new: isNew(2) || isNew(4) }">
      <rect x="330" y="28" width="212" height="68" rx="12" class="box hl" stroke="#fc6b51" />
      <template v-if="step < 4 || !highlight">
        <text x="436" y="57" class="b" text-anchor="middle">Run the tool</text>
        <text x="436" y="80" class="s" text-anchor="middle">add the result to the history</text>
      </template>
      <template v-else>
        <text x="436" y="57" class="b" text-anchor="middle">Look it up, run it</text>
        <text x="436" y="80" class="s mono" text-anchor="middle">TOOL_HANDLERS[name]</text>
      </template>
    </g>

    <!-- step 3: ask before you run -->
    <g v-if="step >= 3" :class="{ new: isNew(3) }">
      <rect x="562" y="28" width="132" height="68" rx="12" class="box hl" stroke="#fc6b51" />
      <text x="628" y="57" class="b" text-anchor="middle">Ask y/n</text>
      <text x="628" y="80" class="s" text-anchor="middle">no = "Denied"</text>
      <path d="M562,62 L545,62" class="ln c" marker-end="url(#af-c)" />
    </g>

    <!-- "new" tag on the part this step adds -->
    <g v-if="isNew(2)"><rect x="806" y="150" width="62" height="28" rx="14" fill="#fc6b51" /><text x="837" y="169" class="tag" text-anchor="middle">new</text></g>
    <g v-if="isNew(3)"><rect x="597" y="0" width="62" height="26" rx="13" fill="#fc6b51" /><text x="628" y="18" class="tag" text-anchor="middle">new</text></g>
    <g v-if="isNew(4)"><rect x="405" y="0" width="62" height="26" rx="13" fill="#fc6b51" /><text x="436" y="18" class="tag" text-anchor="middle">new</text></g>
  </svg>
</template>

<style scoped>
.agent-flow text { font-family: 'DM Sans', sans-serif; fill: #080635; }
.agent-flow .b { font-size: 17px; font-weight: 700; }
.agent-flow .s { font-size: 15px; fill: #4a4868; }
.agent-flow .w { fill: #fff; }
.agent-flow .g { fill: #8a88a8; }
.agent-flow .cc { fill: #fc6b51; }
.agent-flow .pc { fill: #543edc; }
.agent-flow .mono { font-family: ui-monospace, monospace; }
.agent-flow .tag { font-size: 15px; font-weight: 700; fill: #fff; }
.agent-flow .box { fill: #fff; stroke: #080635; stroke-width: 1.5; }
.agent-flow .ln { fill: none; stroke: #080635; stroke-width: 1.8; }
.agent-flow .ln.c { stroke: #fc6b51; stroke-width: 2; }
.agent-flow .ln.p { stroke: #543edc; stroke-width: 2; }
.agent-flow .back { fill: none; stroke: #8a88a8; stroke-width: 1.6; stroke-dasharray: 6 5; }
.agent-flow .nw { fill: #fc6b51; font-weight: 700; }
.agent-flow .new .box.hl { fill: #fff1ed; stroke-width: 3; }
.agent-flow .new polygon.hl { stroke: #fc6b51; stroke-width: 4; }
</style>
