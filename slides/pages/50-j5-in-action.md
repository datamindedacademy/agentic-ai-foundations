---
outline: 50
tag: Build your own agent
source: 'lab/agent/maxi/j5_02_tools.py · replay of a session, output illustrative'
review: new
reviewNote: "New: where we end up, J5 v2 running (click the terminal to replay)"
---

# Where we end up: <span class="dm-accent">J5</span>, our own agent

<div class="grid" style="grid-template-columns: minmax(0, 1fr) 14rem; gap: 1.2rem; align-items: center; margin-top: 0.4rem">
<J5Demo />
<div class="flex flex-col gap-3 j5w">
<div><span class="i-ph-chat-circle-text-bold"></span>You ask</div>
<div><span class="i-ph-spinner-gap-bold"></span>J5 thinks</div>
<div><span class="i-ph-terminal-bold"></span>It asks to run a tool</div>
<div><span class="i-ph-hand-palm-bold"></span>You say y or n</div>
<div><span class="i-ph-chat-centered-text-bold"></span>It answers, with the cost</div>
</div>
</div>

<style>
.j5w > div { display: flex; align-items: center; gap: 0.6rem; font-size: 1.1rem; font-weight: 700; color: var(--dm-navy); }
.j5w [class^="i-ph"] { font-size: 1.5rem; color: var(--dm-purple); flex: none; }
</style>

<!--
Before the story, the destination. This is J5 v2, the maxi version, running in a terminal: the version you'll have by the end of today (the mini one is the same loop without the colours and the cost). Watch it: I ask how many Python files there are; J5 thinks, asks to run a bash command, I say y, it reads the result and answers. When I quit, it prints the tokens and the cost: a third of a cent. Click the terminal to replay. The replay is scripted; the live version is the same, just slower on a laptop model. Now: how I got here, on a train.
-->
