---
tag: Timeline
outline: 12
timeline: boom
---

# AlphaGo taught itself Go and beat the world champion


<div class="grid grid-cols-2 gap-8 mt-3 items-center">
<div>
<div class="rl">
<div class="nd a1" style="left: 0; top: 1.8rem"><span class="i-ph-grid-four-bold"></span><span>Board state</span></div>
<div class="nd ag" style="left: 7.4rem; top: 1.2rem"><svg viewBox="0 0 60 36" class="nn"><g style="stroke:#b9bad6;stroke-width:0.8"><line x1="8" y1="6" x2="30" y2="3"/><line x1="8" y1="6" x2="30" y2="13"/><line x1="8" y1="6" x2="30" y2="23"/><line x1="8" y1="6" x2="30" y2="33"/><line x1="8" y1="18" x2="30" y2="3"/><line x1="8" y1="18" x2="30" y2="13"/><line x1="8" y1="18" x2="30" y2="23"/><line x1="8" y1="18" x2="30" y2="33"/><line x1="8" y1="30" x2="30" y2="3"/><line x1="8" y1="30" x2="30" y2="13"/><line x1="8" y1="30" x2="30" y2="23"/><line x1="8" y1="30" x2="30" y2="33"/><line x1="30" y1="3" x2="52" y2="12"/><line x1="30" y1="3" x2="52" y2="26"/><line x1="30" y1="13" x2="52" y2="12"/><line x1="30" y1="13" x2="52" y2="26"/><line x1="30" y1="23" x2="52" y2="12"/><line x1="30" y1="23" x2="52" y2="26"/><line x1="30" y1="33" x2="52" y2="12"/><line x1="30" y1="33" x2="52" y2="26"/></g><g style="fill:#543EDC"><circle cx="8" cy="6" r="3.2"/><circle cx="8" cy="18" r="3.2"/><circle cx="8" cy="30" r="3.2"/><circle cx="30" cy="3" r="3.2"/><circle cx="30" cy="13" r="3.2"/><circle cx="30" cy="23" r="3.2"/><circle cx="30" cy="33" r="3.2"/><circle cx="52" cy="12" r="3.2"/><circle cx="52" cy="26" r="3.2"/></g></svg><span>Model</span><small>AlphaGo</small></div>
<div class="nd a1" style="left: 16.8rem; top: 1.8rem"><span class="i-ph-hand-pointing-bold"></span><span>Next move</span></div>
<svg viewBox="0 0 24 14" class="rl-svg"><g style="fill:none;stroke:#080635;stroke-width:0.09"><line x1="5.7" y1="3.5" x2="7.3" y2="3.5"/><path d="M7.0 3.25 L7.35 3.5 L7.0 3.75"/><line x1="15.1" y1="3.5" x2="16.7" y2="3.5"/><path d="M16.4 3.25 L16.75 3.5 L16.4 3.75"/></g></svg>
<div v-click="1" class="rl-loop">
<svg viewBox="0 0 24 14" class="rl-svg"><g style="fill:none;stroke:#080635;stroke-width:0.09"><path d="M19.6 5.3 L19.6 10.8 L15.3 10.8"/><path d="M15.6 10.55 L15.25 10.8 L15.6 11.05"/><path d="M7.2 10.8 L2.8 10.8 L2.8 5.4"/><path d="M2.55 5.7 L2.8 5.35 L3.05 5.7"/></g>
<g style="font-size:0.58px;font-weight:700;fill:#080635"><text x="19.9" y="8.4">move</text><text x="3.1" y="8.0">new board</text><text x="3.1" y="8.8">+ reward</text></g>
<g style="font-size:0.48px;fill:#6b6b85"><text x="19.9" y="9.1">a stone on the board</text><text x="3.1" y="9.5">win or loss</text></g></svg>
<div class="nd a1" style="left: 7.4rem; top: 9rem; width: 7.6rem"><span class="i-ph-game-controller-bold"></span><span>Environment</span><small>the Go game</small></div>
</div>
</div>
</div>
<div class="flex flex-col gap-3">
<div><img src="/img/alphago-match.png" class="w-full rounded-lg object-cover" style="height: 7.5rem" alt="AlphaGo against Lee Sedol: the Go board and Lee Sedol during the 2016 Google DeepMind Challenge Match"><div class="text-xs dm-muted text-center mt-1">AlphaGo vs Lee Sedol, March 2016 (DeepMind)</div></div>
<div v-click="2" class="flex flex-col gap-2">
<div class="mc"><b>Deep Blue (1997)</b>Search plus rules from experts. Chess.</div>
<div class="mc"><b>AlphaGo (2016)</b>Learned by playing itself. Go, 4-1 against Lee Sedol. Move 37: a move no human would play.</div>
<div class="mc"><b>LLMs (2022 and later)</b>Reinforcement learning was applied to train LLMs: human feedback for ChatGPT, checkable answers for reasoning models.</div>
</div>
</div>
</div>

<style>
.mc { padding: 0.45rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; line-height: 1.3; color: var(--dm-muted); }
.mc b { display: block; font-size: 0.82rem; color: var(--dm-navy); margin-bottom: 0.1rem; }
.rl { position: relative; width: 24rem; height: 13.4rem; margin: 0 auto; }
.rl-svg { position: absolute; inset: 0; width: 24rem; height: 13.4rem; }
.rl-loop { position: absolute; inset: 0; }
.nd { display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 0.1rem; border: 2px solid var(--dm-navy); border-radius: 12px; background: #fff; font-size: 0.68rem; font-weight: 700; color: var(--dm-navy); text-align: center; line-height: 1.15; }
.nd [class^="i-ph"] { font-size: 1.4rem; color: var(--dm-purple); }
.nd small { font-size: 0.55rem; font-weight: 400; color: var(--dm-muted); }
.nd.a1 { position: absolute; width: 5.6rem; height: 3.4rem; }
.nd.ag { position: absolute; width: 7.6rem; height: 4.6rem; border-color: var(--dm-purple); }
.nn { width: 3.6rem; height: 2.2rem; }
</style>

<!--
Deep learning needs labelled examples. Many problems have none: nobody can label the best move in Go. Reinforcement learning (RL) works without labels. An agent acts in an environment, gets a reward when it does well and learns by trial and error which actions pay off.
Go is the test case. It has more possible positions than atoms in the universe, so the search with expert rules that won chess in 1997 cannot work.
DeepMind's AlphaGo first learned from human games, then played millions of games against itself and improved from the results. In March 2016 it beat Lee Sedol, one of the best players ever, 4-1. In game 2 it played move 37, a move no human would play and that experts first took for a mistake.
Why it matters here: reinforcement learning was applied to train LLMs, and it returns twice in this story. ChatGPT is tuned with human feedback (RLHF), and reasoning models learn to think with RL on problems that have a checkable answer.
TODO: The group will share links on reinforcement learning and AlphaGo.
VERIFY: the claim about atoms in the universe (about 10^170 positions against about 10^80 atoms).
References: Silver et al., Mastering the game of Go (https://www.nature.com/articles/nature16961) (Nature, 2016); AlphaGo, the movie (https://www.youtube.com/watch?v=WXuK6gekU1Y) (DeepMind). Photo: DeepMind, via Popular Mechanics (https://www.popularmechanics.com/technology/a19844/googles-alphago-ai-wins-first-round-against-go-champion/)
-->
