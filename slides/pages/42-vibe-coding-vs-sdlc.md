---
tag: Agentic software delivery
outline: 43
source: '<a href="https://martinfowler.com/articles/harness-engineering.html">Birgitta Böckeler: Harness engineering for coding agent users</a> (martinfowler.com). Meme: <a href="https://programmerhumor.io/ai-memes/how-to-be-a-vibe-coder-g2lw">programmerhumor.io</a>'
concepts: ['SDLC']
---


# Vibe coding vs SDLC

<div class="grid mt-1" style="grid-template-columns: 0.9fr 1.6fr; gap: 0.6rem">
<div v-click="1" class="pn">
<div class="hd"><span class="i-ph-sunglasses-bold ico"></span> Vibe coding</div>
<img src="/img/vibe-coder-meme.png" style="margin: 0.1rem auto 0.3rem; display: block; max-height: 19rem; width: auto; border-radius: 6px" alt="Meme: how to be a vibe coder. Open the editor, prompt the AI, view the output, get a bunch of errors, ask the AI to fix them, now it is somehow worse">
</div>
<div v-click="2" class="pn">
<div class="hd"><span class="i-ph-gear-six-bold ico"></span> Full SDLC with a harness</div>
<img src="/img/sdlc-feedforward-feedback.png" class="w-full" style="margin-top: 0.3rem; border-radius: 6px; background: #fff" alt="Böckeler: examples of feedforward and feedback in the change lifecycle. Feedforward guides (LSP, architecture.md, AGENTS.md, skills) feed the coding agent; feedback sensors run in initial generation, the self-correction loop, human review and the pipeline">
</div>
</div>

<style>
.pn { padding: 0.6rem 0.8rem; background: var(--dm-card); border: 1px solid var(--dm-card-border); border-radius: 10px; font-size: 0.7rem; line-height: 1.4; }
.pn .hd { font-weight: 700; display: flex; align-items: center; gap: 0.35rem; margin-bottom: 0.25rem; font-size: 0.72rem; }
.pn .hd .ico { color: var(--dm-purple); font-size: 1rem; }
.strip { display: grid; grid-template-columns: 1fr 1rem 1fr 1rem 1fr 1rem 1fr 1rem 1fr; gap: 0.2rem; align-items: center; }
.strip img { width: 100%; }
.strip .ar { color: var(--dm-purple); font-size: 0.95rem; text-align: center; }
.cap { font-size: 0.7rem; font-weight: 700; color: var(--dm-muted); margin: 1.6rem 0 0.4rem; text-transform: uppercase; letter-spacing: 0.05em; }
</style>

<!--
Vibe coding is a term by Andrej Karpathy from February 2025: describe what you want, accept whatever the agent produces and never read the code. The meme says it with a smile: open the editor, prompt the AI, get a bunch of errors, ask the AI to fix them, and now it is somehow worse. For a prototype or a personal tool that is fine. For production code, speed without control creates technical debt faster than ever.
The right-hand picture is from Birgitta Böckeler's article on harness engineering on martinfowler.com. It shows what a full software development life cycle adds, over time. A harness is everything in an agent except the model: agent equals model plus harness. For coding agents the article looks at the controls a team builds around the agent it buys.
Guides steer the agent before it acts, which is feedforward: on the left an LSP, architecture.md, AGENTS.md, a knowledge graph through MCP, a how-to-test command and API docs. Sensors observe after it acts, which is feedback, and they run at four moments: during the initial generation, in the self-correction loop (code review, eslint, semgrep, test coverage, dependency checks), in human review and in the pipeline after integration, where mutation testing and architecture review join in. Pink marks inferential controls, teal marks computational ones. A harness needs both. With only feedback, the agent repeats the same mistakes. With only guides, we never learn whether the rules work.
The controls come in two kinds. Computational controls, such as tests, linters and type checkers, are fast and deterministic. Inferential controls, such as AI code review, are slower, more expensive and less certain. We run cheap checks early, in the self-correction loop, and expensive ones later in the pipeline, such as mutation tests and architecture review.
After integration the pipeline gives feedback again. The arrow in the picture shows the loop: humans or self-correcting agents create new commits based on the pipeline feedback.
The human steers by improving the harness. When a mistake keeps coming back, we improve a guide or a sensor so it becomes less likely. The harness does not remove the human. It directs human attention to where it matters most.
The article names three things a harness regulates: maintainability, which is the easiest to cover with computational sensors, architecture fitness, and behaviour, which is the hardest and still unresolved. Codebases with strong types and clear module boundaries are easier to harness.
This links back to the earlier slides: AGENTS.md and skills are guides, and the harness landscape slide shows how much of this each product gives out of the box.
References: Birgitta Böckeler: Harness engineering for coding agent users (https://martinfowler.com/articles/harness-engineering.html) (martinfowler.com). Meme: programmerhumor.io (https://programmerhumor.io/ai-memes/how-to-be-a-vibe-coder-g2lw)
-->
