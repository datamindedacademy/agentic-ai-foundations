---
tag: Wrap-up
source: 'The proxy, J5 and all labs: lab/ in <a href="https://github.com/datamindedacademy/agentic-ai-foundations">github.com/datamindedacademy/agentic-ai-foundations</a>'
outline: 85
---

# What you learned today

<div class="grid grid-cols-2 gap-5 mt-8 ans">
<Card><div class="a">The model remembers nothing</div>The harness resends everything, every turn, and you pay for it again.</Card>
<Card><div class="a">A tool call is a request, not an action</div>The model asks, your code runs it, and the ids keep the results apart.</Card>
<Card><div class="a">The harness keeps it safe</div>Stopping the loop, asking permission, the sandbox: the model won't do it for you.</Card>
<Card><div class="a">Descriptions are prompt</div>Good tool descriptions let a cheaper model do the job. Compare cost per question, not per token.</Card>
</div>

<style>
.ans .a { font-family: 'El Messiri', Arial, serif; font-size: 1.3rem; font-weight: 700; line-height: 1.2; color: var(--dm-purple); margin: 0.2rem 0 0.5rem; }
.ans .navy .a { color: var(--dm-lavender); }
</style>

<!--
What the day taught, one card per lesson. 1: the model remembers nothing; the harness resends system prompt, tools and the whole history every turn. That's the train story: Claude Code sent about 16k tokens before "hi", 94% of it the harness's own, and a 9B laptop model had to read all of it first. C02 showed the same with J5. 2: a tool call is only a request; your code decides, runs it and sends the result back with the same id (C03). 3: the harness keeps it safe: a step limit, permission, a sandbox. The model follows a poisoned tool result as easily as your question (C04). 4: tool descriptions are part of the prompt; with good ones a cheaper, faster model does the job, and cost per question is what counts (C05). Then the closing slides; the extras are for whoever wants more.
-->
