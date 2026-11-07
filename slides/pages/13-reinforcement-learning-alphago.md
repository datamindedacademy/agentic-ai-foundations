---
tag: Timeline
outline: 13
timeline: boom
source: 'Silver et al., <a href="https://www.nature.com/articles/nature16961">Mastering the game of Go</a> (Nature, 2016); <a href="https://www.youtube.com/watch?v=WXuK6gekU1Y">AlphaGo, the movie</a> (DeepMind). Photo: DeepMind, via <a href="https://www.popularmechanics.com/technology/a19844/googles-alphago-ai-wins-first-round-against-go-champion/">Popular Mechanics</a>'
---

# AlphaGo taught itself Go and beat the world champion

<div class="tbc"><span class="i-ph-warning-bold"></span> To be checked</div>

<div class="grid grid-cols-2 gap-8 mt-3 items-center">
<div v-click="1">
<svg viewBox="0 0 420 270" class="w-full h-72">
  <defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" style="fill: #543EDC"/></marker></defs>
  <rect x="20" y="20" width="150" height="70" rx="14" style="fill: #543EDC"/>
  <text x="95" y="52" text-anchor="middle" style="fill: #fff; font-size: 18px; font-weight: 700">Agent</text>
  <text x="95" y="74" text-anchor="middle" style="fill: #cacdf9; font-size: 12px">AlphaGo</text>
  <rect x="250" y="20" width="150" height="70" rx="14" style="fill: #080635"/>
  <text x="325" y="52" text-anchor="middle" style="fill: #fff; font-size: 18px; font-weight: 700">Environment</text>
  <text x="325" y="74" text-anchor="middle" style="fill: #cacdf9; font-size: 12px">The Go game</text>
  <path d="M 170 40 L 245 40" style="fill: none; stroke: #543EDC; stroke-width: 3" marker-end="url(#ah)"/>
  <text x="208" y="28" text-anchor="middle" style="fill: #080635; font-size: 13px; font-weight: 700">action</text>
  <path d="M 325 90 C 325 190, 95 190, 95 95" style="fill: none; stroke: #543EDC; stroke-width: 3" marker-end="url(#ah)"/>
  <text x="210" y="178" text-anchor="middle" style="fill: #080635; font-size: 13px; font-weight: 700">state + reward</text>
  <text x="208" y="62" text-anchor="middle" style="fill: #4a4868; font-size: 12px">a move</text>
  <text x="210" y="205" text-anchor="middle" style="fill: #4a4868; font-size: 12px">the board, and a win or a loss</text>
</svg>
</div>
<div class="flex flex-col gap-3">
<div v-click="2"><img src="/img/alphago-match.png" class="w-full rounded-lg object-cover" style="height: 7.5rem" alt="AlphaGo against Lee Sedol: the Go board and Lee Sedol during the 2016 Google DeepMind Challenge Match"><div class="text-xs dm-muted text-center mt-1">AlphaGo vs Lee Sedol, March 2016 (DeepMind)</div></div>
<div v-click="3" class="flex flex-col gap-3">
<Card title="Deep Blue (1997)" class="!h-auto">Search plus rules from experts. Chess.</Card>
<Card title="AlphaGo (2016)" class="!h-auto">Learned by playing itself. Go, 4-1 against Lee Sedol.</Card>
<div class="text-xs dm-muted text-center">Move 37: a move no human would play</div>
</div>
</div>
</div>

<style>
.tbc { position: absolute; top: -1.3rem; right: 3.5rem; display: inline-flex; align-items: center; gap: 0.3rem; padding: 0.1rem 0.7rem; border-radius: 999px; border: 1.5px dashed var(--dm-purple); color: var(--dm-purple); font-size: 0.62rem; font-weight: 700; background: #fff; }
</style>

<!--
Deep learning needs labelled examples. Many problems have none: nobody can label the best move in Go. Reinforcement learning (RL) works without labels. An agent acts in an environment, gets a reward when it does well and learns by trial and error which actions pay off.
Go is the test case. It has more possible positions than atoms in the universe, so the search with expert rules that won chess in 1997 cannot work.
DeepMind's AlphaGo first learned from human games, then played millions of games against itself and improved from the results. In March 2016 it beat Lee Sedol, one of the best players ever, 4-1. In game 2 it played move 37, a move no human would play and that experts first took for a mistake.
Why it matters here: reinforcement learning returns twice in this story. ChatGPT is tuned with human feedback (RLHF), and reasoning models learn to think with RL on problems that have a checkable answer.
TODO: The group will share links on reinforcement learning and AlphaGo.
VERIFY: the claim about atoms in the universe (about 10^170 positions against about 10^80 atoms).
-->
