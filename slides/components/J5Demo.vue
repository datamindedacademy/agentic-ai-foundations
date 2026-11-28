<script setup lang="ts">
// A scripted replay of a J5 v2 (maxi) session, with its terminal colours and spinner.
// Starts when the slide becomes active; click the terminal to replay. The output is illustrative.
import { onBeforeUnmount, ref, watch } from 'vue'
import { useIsSlideActive } from '@slidev/client'

type Line = { text: string; cls: string }
type Step =
  | { kind: 'print'; text: string; cls: string; wait?: number }
  | { kind: 'type'; prompt: string; promptCls: string; text: string; wait?: number }
  | { kind: 'spin'; ms: number }

const CMD = 'how many Python files are in agent/mini, and which is the longest?'
const SCRIPT: Step[] = [
  { kind: 'type', prompt: '$ ', promptCls: 'dim', text: 'uv run --project agent python agent/maxi/j5_02_tools.py', wait: 400 },
  { kind: 'print', text: 'Welcome to J5, the coding agent! Type your commands below.', cls: 'purple', wait: 500 },
  { kind: 'type', prompt: 's01 >> ', promptCls: 'cyan', text: CMD, wait: 300 },
  { kind: 'spin', ms: 1800 },
  { kind: 'print', text: "$ bash {'command': 'wc -l agent/mini/*.py'}", cls: 'yellow', wait: 300 },
  { kind: 'type', prompt: "Allow bash{'command': 'wc -l agent/mini/*.py'}? (y/n) ", promptCls: 'cyan', text: 'y', wait: 300 },
  { kind: 'print', text: '> bash:   18 agent/mini/j5_00_vanilla.py\n         47 agent/mini/j5_01_bash.py\n         92 agent/mini/j5_02_tools.py\n        157 total', cls: '', wait: 200 },
  { kind: 'spin', ms: 1500 },
  { kind: 'print', text: '', cls: '' },
  { kind: 'print', text: '🌪️ Three Python files. The longest is j5_02_tools.py, with 92 lines.', cls: 'purple' },
  { kind: 'print', text: '⏱ 4.31s', cls: 'dim', wait: 900 },
  { kind: 'print', text: '', cls: '' },
  { kind: 'type', prompt: 's01 >> ', promptCls: 'cyan', text: 'q', wait: 300 },
  { kind: 'print', text: 'Exiting J5. Goodbye!', cls: 'red' },
  { kind: 'print', text: 'Total input tokens: 2,914 (0.000292$)', cls: 'blue' },
  { kind: 'print', text: 'Total output tokens: 96 (0.000038$)', cls: 'blue' },
  { kind: 'print', text: 'Number of message calls: 2', cls: 'blue' },
  { kind: 'print', text: 'Estimated total cost: $0.000330', cls: 'blue' },
]
const FRAMES = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']

const lines = ref<Line[]>([])
const typing = ref<{ prompt: string; promptCls: string; text: string } | null>(null)
const spinner = ref<string | null>(null)
let run = 0
const sleep = (ms: number, id: number) => new Promise<boolean>(r => setTimeout(() => r(id === run), ms))

async function play() {
  const id = ++run
  lines.value = []; typing.value = null; spinner.value = null
  if (!(await sleep(600, id))) return
  for (const s of SCRIPT) {
    if (s.kind === 'print') {
      lines.value.push({ text: s.text, cls: s.cls })
      if (!(await sleep(s.wait ?? 120, id))) return
    }
    else if (s.kind === 'type') {
      typing.value = { prompt: s.prompt, promptCls: s.promptCls, text: '' }
      for (const ch of s.text) {
        typing.value.text += ch
        if (!(await sleep(s.text.length > 20 ? 28 : 120, id))) return
      }
      if (!(await sleep(350, id))) return
      lines.value.push({ text: `<span class="${s.promptCls}">${esc(s.prompt)}</span>${esc(s.text)}`, cls: 'html' })
      typing.value = null
      if (!(await sleep(s.wait ?? 150, id))) return
    }
    else {
      const end = Date.now() + s.ms
      let i = 0
      while (Date.now() < end) {
        spinner.value = FRAMES[i++ % FRAMES.length]
        if (!(await sleep(80, id))) return
      }
      spinner.value = null
    }
  }
}
function esc(t: string) { return t.replace(/&/g, '&amp;').replace(/</g, '&lt;') }

// In a PDF export, show the finished session instead of an empty terminal.
function showAll() {
  run++
  lines.value = SCRIPT.filter(s => s.kind !== 'spin').map(s => s.kind === 'type'
    ? { text: `<span class="${s.promptCls}">${esc(s.prompt)}</span>${esc(s.text)}`, cls: 'html' }
    : { text: s.text, cls: s.cls })
  typing.value = null; spinner.value = null
}
const printing = typeof window !== 'undefined' && /\/(print|export)\b/.test(window.location.pathname)
const active = useIsSlideActive()
if (printing) showAll()
watch(active, a => { if (printing) showAll(); else if (a) play(); else run++ }, { immediate: true })
onBeforeUnmount(() => { run++ })
</script>

<template>
  <div class="term" title="Click to replay" @click="play">
    <div class="bar"><span /><span /><span /><em>J5 · agent/maxi/j5_02_tools.py</em></div>
    <div class="body">
      <div v-for="(l, i) in lines" :key="i" class="ln">
        <span v-if="l.cls === 'html'" v-html="l.text" />
        <span v-else :class="l.cls">{{ l.text || ' ' }}</span>
      </div>
      <div v-if="typing" class="ln"><span :class="typing.promptCls">{{ typing.prompt }}</span>{{ typing.text }}<span class="cursor">▌</span></div>
      <div v-else-if="spinner" class="ln dim">{{ spinner }} J5 is thinking...</div>
      <div v-else class="ln"><span class="cursor">▌</span></div>
    </div>
  </div>
</template>

<style scoped>
.term { border-radius: 12px; overflow: hidden; background: #0d0b2e; box-shadow: 0 10px 30px rgba(8, 6, 53, 0.25); cursor: pointer; }
.bar { display: flex; align-items: center; gap: 0.4rem; padding: 0.5rem 0.8rem; background: #1c1a45; }
.bar span { width: 0.7rem; height: 0.7rem; border-radius: 50%; background: #fc6b51; }
.bar span:nth-child(2) { background: #f5b700; }
.bar span:nth-child(3) { background: #8fdb3d; }
.bar em { margin-left: 0.6rem; font-style: normal; font-size: 0.8rem; color: #a9a7d6; }
.body { height: 20rem; padding: 0.8rem 1rem; font-family: ui-monospace, 'SF Mono', Menlo, monospace; font-size: 0.95rem; line-height: 1.5; color: #e8e7f7; overflow: hidden; display: flex; flex-direction: column; justify-content: flex-end; }
.ln { white-space: pre-wrap; word-break: break-word; }
.ln :deep(.purple), .purple { color: #c58af9; }
.ln :deep(.cyan), .cyan { color: #5fd7e8; }
.ln :deep(.dim), .dim { color: #8f8db0; }
.yellow { color: #f5d063; }
.red { color: #ff6b6b; font-weight: 700; }
.blue { color: #7aa7ff; font-weight: 700; }
.cursor { color: #e8e7f7; animation: blink 1s steps(1) infinite; }
@keyframes blink { 50% { opacity: 0; } }
</style>
