---
tag: Build our own
outline: 29
---

# Step 2 adds: the model can ask for a tool

<div style="max-width: 57rem; margin: 0 auto"><AgentFlow :step="2" /></div>

<p class="dm-muted" style="margin-top: 0.4rem; font-size: 1.05rem">We send a tool description along. If the model asks for it, J5 runs it and goes around again, without you.</p>

<!--
Same picture, one piece added. The request now carries the tools. The model's answer can be a tool_use instead of text; then the harness runs the tool, adds the result to the history and calls the model again, without waiting for you. Only an end_turn comes back to you. That inner loop is what makes it an agent. Next slide: the code, J5 v1.
-->
