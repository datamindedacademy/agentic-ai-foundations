---
tag: Build our own
outline: 60
review: new
reviewNote: "Reworked: drawn on Stefan's picture, no tools"
---

# Start without tools: a chat loop

<div style="margin-top: 0.4rem"><HarnessSchema size="lg" :hl="['orchestration', 'memory']" :hide="['tools']" :agent-frame="false" entry="Your terminal" orchestration="A while loop" memory="A list you resend" llm="Any model" /></div>

<p class="dm-muted text-center" style="margin-top: 0.6rem; font-size: 1.2rem">No tools yet: you type, J5 sends the whole list, the model answers. That's step 1, J5 v0.</p>

<!--
Back to Stefan's picture, stripped down to what step 1 builds. No tools yet. The entrypoint is your terminal, the orchestration is a while loop, and the memory is just a Python list: every turn J5 appends your message, sends the whole list to the model, and appends the answer. The model itself remembers nothing. Each step after this lights up one more part of this picture.
-->
