---
tag: Wrap-up
source: 'The proxy, J5 and all labs: lab/ in <a href="https://github.com/datamindedacademy/agentic-ai-foundations">github.com/datamindedacademy/agentic-ai-foundations</a>'
outline: 76
review: keep
---

# Three answers

<div class="grid grid-cols-3 gap-5 mt-8 ans">
<Card number="1" title="Why was it slow?"><div class="a">~16k tokens before “hi”</div>A 9B laptop model reads all of it before it writes a word.</Card>
<Card number="2" title="What goes over the wire?"><div class="a">Everything, every turn</div>System prompt, tools, reminders and the whole history: 94% of a “hi” was the harness's own.</Card>
<Card number="3" title="How do you build your own?" class="navy"><div class="a">A short loop</div>Call the model, run the tools it asks for, send the results back. Everything else builds on that.</Card>
</div>

<style>
.ans .a { font-family: 'El Messiri', Arial, serif; font-size: 1.3rem; font-weight: 700; line-height: 1.2; color: var(--dm-purple); margin: 0.2rem 0 0.5rem; }
.ans .navy .a { color: var(--dm-lavender); }
</style>

<!--
Back to the train. 01: it was slow because Claude Code sends about 16k tokens before "hi", and a 9B laptop model has to read all of it first. 02: what goes over the wire is everything, every turn: system prompt, tool definitions, reminders and the whole history; 94% of a "hi" was the harness's own. 03: your own agent is a short loop; everything else (permissions, tool tables, context) builds on it. Then the closing slide; the extras are for whoever wants more.
-->
