---
outline: 49
tag: Build your own agent
review: new
reviewNote: "Jesus: J5 is now introduced here, as our own agent built for this course"
---

# Today you build <span class="dm-accent">the harness</span>

<div class="grid tyb" style="grid-template-columns: auto minmax(0, 1fr); gap: 1.4rem; align-items: center">
<HarnessSchema :hl="['harness']" entry="Your terminal" orchestration="A while loop" memory="A list you resend" tools="bash, files" llm="Any model" />
<div class="flex flex-col gap-3">
<div class="pt"><span class="i-ph-arrow-counter-clockwise-bold"></span><div><b>Remember this picture?</b>Same one as before the break.</div></div>
<div v-click="1" class="pt"><span class="i-ph-eye-slash-bold"></span><div><b>Claude Code</b>is this picture plus a lot you can't see.</div></div>
<div v-click="2" class="pt navy"><span class="i-ph-wrench-bold"></span><div><b>Today: J5, our own agent</b>We wrote it for this course: about 90 lines of Python, and you see every call.</div></div>
</div>
</div>

<style>
.tyb .pt { display: flex; gap: 0.7rem; align-items: flex-start; padding: 0.6rem 0.9rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 1rem; line-height: 1.35; color: var(--dm-muted); }
.tyb .pt b { display: block; font-size: 1.1rem; color: var(--dm-navy); }
.tyb .pt [class^="i-ph"] { flex: none; font-size: 1.5rem; color: var(--dm-purple); margin-top: 0.1rem; }
.tyb .pt.navy { background: var(--dm-navy); border-color: var(--dm-navy); color: #e5e6ff; }
.tyb .pt.navy b { color: #fff; }
.tyb .pt.navy [class^="i-ph"] { color: var(--dm-lavender); }
</style>

<!--
The goal first, before any story. This is Stefan's picture of an agent: an entrypoint, the harness (orchestration, tools, memory) and the LLM. Today you build the harness box yourself. In J5 the entrypoint is your terminal, the orchestration is a while loop, the memory is a Python list you resend every turn, and the tools are bash and a few file tools. Click 1: Claude Code is exactly this picture, plus a lot you can't see. Click 2: today you build J5. J5 is not a library or a product: it is our own small coding agent, written for this course. About 90 lines, and you'll see every call it makes in the proxy. Then: how I found out how much Claude Code hides, on a train.
-->
