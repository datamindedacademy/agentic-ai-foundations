---
tag: Context
source: '<a href="https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents">anthropic.com/engineering/effective-context-engineering-for-ai-agents</a>'
outline: 18
---

# From prompt engineering to context engineering

<div class="grid mt-2" style="grid-template-columns: 34rem 1fr; gap: 1.6rem; align-items: center">
<img src="/img/prompt-vs-context-engineering.png" class="w-full" style="border-radius: 10px; border: 1px solid var(--dm-card-border)" alt="Anthropic diagram, prompt engineering vs context engineering: one context window with system prompt and user message, versus many pieces of context curated into the window, with tool calls looping back">
<div class="flex flex-col gap-4">
<div><div class="lbl">Prompt engineering</div><p class="text-sm">Write a good prompt, paste in what you have.</p></div>
<div class="callout"><div class="lbl" style="color: var(--dm-lavender)">Context engineering</div>At every step of the loop, choose what goes in: docs, tools, memory, results.</div>
</div>
</div>

<style>
.lbl { font-size: 0.62rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--dm-purple); }
</style>

<!--
Image from Anthropic, "Effective context engineering for AI agents" (Sept 2025). Left: one turn, everything in one prompt. Right: an agent loop where, at every step, a curation step chooses which docs, tools and memory go in. That curation step is the harness. Claude Code's 16k-token "hi!" is its answer to that question; our own agent (next) makes a very different, much smaller choice.
-->
