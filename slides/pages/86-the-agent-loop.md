---
tag: Build our own
outline: 86
review: keep
reviewNote: "Moved to the extras"
---

# The flow we're going to build

<div style="max-width: 57rem; margin: 0 auto"><AgentFlow :step="4" :highlight="false" /></div>

<p class="dm-muted" style="margin-top: 0.4rem; font-size: 1.05rem">The orange path is the agent part: the model keeps asking for tools until it has an answer. Without tools, it's a plain chat loop.</p>

<!--
This is the whole agent. Walk it once with an example: "how many Python files are here?" → the model answers with a tool_use block (stop_reason = tool_use) → the harness runs ls → appends a tool_result → sends everything again → the model now answers with text (stop_reason = end_turn) → done. We won't build it in one go: the next slides strip it down to the chat loop and add one piece per step.
-->
