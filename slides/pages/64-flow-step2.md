---
tag: Build our own
outline: 65
review: new
reviewNote: "Reworked: drawn on Stefan's picture, Tools lights up"
---

# Step 2 adds: the model can ask for a tool

<div style="margin-top: 0.4rem"><HarnessSchema size="lg" :hl="['tools']" :agent-frame="false" entry="Your terminal" orchestration="A while loop" memory="A list you resend" tools="bash" llm="Any model" /></div>

<p class="dm-muted text-center" style="margin-top: 0.6rem; font-size: 1.2rem">If the model asks for a tool, J5 runs it and calls the model again, without you.</p>

<!--
Same picture, one box added: tools. The request now carries the tool descriptions. The model's answer can be a tool call instead of text; then J5 runs the tool, adds the result to the list and calls the model again, without waiting for you. Only a text answer comes back to you. That inner loop is what makes it an agent (Stefan's agentic flow). Next slide: the code, J5 v1.
-->
