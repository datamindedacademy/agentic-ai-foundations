---
tag: Build our own
outline: 69
---

# Start without tools: a chat loop

<div style="max-width: 57rem; margin: 0 auto"><AgentFlow :step="1" /></div>

<p class="dm-muted" style="margin-top: 0.4rem; font-size: 1.05rem">No tools yet: the model answers, you read it, you type again. That's step 1, J5 v0.</p>

<!--
Strip the flow down to what step 1 builds: you type, the harness sends the whole history plus the system prompt, the model answers, you see the answer, and the next message goes around again. No diamond, no tools. The dashed line is the loop: every turn starts from the top and resends everything. Each step after this adds one piece to this picture.
-->
